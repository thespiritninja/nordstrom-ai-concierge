from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from models.cart import Cart, CartItem, CartStatus
from models.product import ProductVariant
from services.inventory_service import get_available_quantity
from fastapi import HTTPException
import uuid

async def get_or_create_active_cart(db: AsyncSession, customer_id: uuid.UUID) -> Cart:
    stmt = select(Cart).where(Cart.customer_id == customer_id, Cart.status == CartStatus.ACTIVE)
    result = await db.execute(stmt)
    cart = result.scalar_one_or_none()
    
    if not cart:
        cart = Cart(customer_id=customer_id)
        db.add(cart)
        await db.flush()
        
    return cart

async def get_cart_with_items(db: AsyncSession, customer_id: uuid.UUID) -> Cart:
    cart = await get_or_create_active_cart(db, customer_id)
    stmt = (
        select(Cart)
        .where(Cart.id == cart.id)
        .options(selectinload(Cart.items).selectinload(CartItem.variant).selectinload(ProductVariant.product))
        .execution_options(populate_existing=True)
    )
    result = await db.execute(stmt)
    return result.scalar_one()

async def add_item(db: AsyncSession, cart_id: uuid.UUID, variant_id: uuid.UUID, quantity: int) -> CartItem:
    available = await get_available_quantity(db, variant_id)
    
    stmt = select(CartItem).where(CartItem.cart_id == cart_id, CartItem.variant_id == variant_id)
    result = await db.execute(stmt)
    item = result.scalar_one_or_none()
    
    current_qty = item.quantity if item else 0
    if available < (current_qty + quantity):
        raise HTTPException(status_code=400, detail="Not enough inventory")
        
    if item:
        item.quantity += quantity
    else:
        item = CartItem(cart_id=cart_id, variant_id=variant_id, quantity=quantity)
        db.add(item)
        
    await db.flush()
    return item

async def update_item_quantity(db: AsyncSession, cart_id: uuid.UUID, item_id: uuid.UUID, quantity: int) -> CartItem:
    stmt = select(CartItem).where(CartItem.id == item_id, CartItem.cart_id == cart_id)
    result = await db.execute(stmt)
    item = result.scalar_one_or_none()
    
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
        
    if quantity <= 0:
        await remove_item(db, cart_id, item_id)
        return None
        
    available = await get_available_quantity(db, item.variant_id)
    if available < quantity:
        raise HTTPException(status_code=400, detail="Not enough inventory")
        
    item.quantity = quantity
    await db.flush()
    return item

async def remove_item(db: AsyncSession, cart_id: uuid.UUID, item_id: uuid.UUID):
    stmt = select(CartItem).where(CartItem.id == item_id, CartItem.cart_id == cart_id)
    result = await db.execute(stmt)
    item = result.scalar_one_or_none()
    
    if item:
        await db.delete(item)
        await db.flush()
