from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from db.session import get_db
from models.customer import Customer
from schemas.order import OrderResponse, OrderDetailResponse
from services.auth_service import get_current_customer
from services.order_service import checkout, get_orders, get_order_detail
import uuid

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/checkout", response_model=OrderResponse)
async def create_order(
    current_customer: Customer = Depends(get_current_customer),
    db: AsyncSession = Depends(get_db)
):
    order = await checkout(db, current_customer.id)
    await db.commit()
    return order

@router.get("", response_model=list[OrderResponse])
async def list_orders(
    current_customer: Customer = Depends(get_current_customer),
    db: AsyncSession = Depends(get_db)
):
    orders = await get_orders(db, current_customer.id)
    return orders

@router.get("/{order_id}", response_model=OrderDetailResponse)
async def get_order(
    order_id: uuid.UUID,
    current_customer: Customer = Depends(get_current_customer),
    db: AsyncSession = Depends(get_db)
):
    order = await get_order_detail(db, order_id, current_customer.id)
    return order
