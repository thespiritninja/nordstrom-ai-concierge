from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from models.order import Order, OrderItem, OrderStatus
from models.cart import CartStatus
from services.cart_service import get_cart_with_items
from services.inventory_service import reserve_stock
from fastapi import HTTPException
import uuid

async def checkout(db: AsyncSession, customer_id: uuid.UUID) -> Order:
    cart = await get_cart_with_items(db, customer_id)
    if not cart.items:
        raise HTTPException(status_code=400, detail="Cart is empty")
        
    total_amount = 0.0
    
    # Try to reserve stock for all items
    for item in cart.items:
        if not await reserve_stock(db, item.variant_id, item.quantity):
            raise HTTPException(status_code=400, detail=f"Not enough stock for variant {item.variant_id}")
        total_amount += float(item.variant.price) * item.quantity
        
    order = Order(
        customer_id=customer_id,
        status=OrderStatus.CONFIRMED,
        total_amount=total_amount
    )
    db.add(order)
    await db.flush()
    
    for item in cart.items:
        order_item = OrderItem(
            order_id=order.id,
            variant_id=item.variant_id,
            quantity=item.quantity,
            unit_price=item.variant.price
        )
        db.add(order_item)
        
    cart.status = CartStatus.CHECKED_OUT
    await db.flush()
    
    # Reload order with items
    stmt = select(Order).where(Order.id == order.id).options(
        selectinload(Order.items).selectinload(OrderItem.variant)
    )
    result = await db.execute(stmt)
    return result.scalar_one()

async def get_orders(db: AsyncSession, customer_id: uuid.UUID) -> list[Order]:
    stmt = select(Order).where(Order.customer_id == customer_id).order_by(Order.created_at.desc()).options(
        selectinload(Order.items).selectinload(OrderItem.variant)
    )
    result = await db.execute(stmt)
    return list(result.scalars().all())

async def get_order_detail(db: AsyncSession, order_id: uuid.UUID, customer_id: uuid.UUID) -> Order:
    stmt = select(Order).where(Order.id == order_id, Order.customer_id == customer_id).options(
        selectinload(Order.items).selectinload(OrderItem.variant)
    )
    result = await db.execute(stmt)
    order = result.scalar_one_or_none()
    
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
        
    return order
