from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from db.session import get_db
from models.customer import Customer
from schemas.cart import CartResponse, AddItemRequest, UpdateItemRequest
from services.auth_service import get_current_customer
from services.cart_service import get_cart_with_items, add_item, update_item_quantity, remove_item
import uuid

router = APIRouter(prefix="/cart", tags=["cart"])

@router.get("", response_model=CartResponse)
async def get_cart(
    current_customer: Customer = Depends(get_current_customer),
    db: AsyncSession = Depends(get_db)
):
    cart = await get_cart_with_items(db, current_customer.id)
    await db.commit() # ensure we commit in case we created it
    return cart

@router.post("/items", response_model=CartResponse)
async def add_to_cart(
    data: AddItemRequest,
    current_customer: Customer = Depends(get_current_customer),
    db: AsyncSession = Depends(get_db)
):
    cart = await get_cart_with_items(db, current_customer.id)
    await add_item(db, cart.id, data.variant_id, data.quantity)
    await db.commit()
    
    # re-fetch cart
    cart = await get_cart_with_items(db, current_customer.id)
    return cart

@router.patch("/items/{item_id}", response_model=CartResponse)
async def update_cart_item(
    item_id: uuid.UUID,
    data: UpdateItemRequest,
    current_customer: Customer = Depends(get_current_customer),
    db: AsyncSession = Depends(get_db)
):
    cart = await get_cart_with_items(db, current_customer.id)
    await update_item_quantity(db, cart.id, item_id, data.quantity)
    await db.commit()
    
    # re-fetch cart
    cart = await get_cart_with_items(db, current_customer.id)
    return cart

@router.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_cart_item(
    item_id: uuid.UUID,
    current_customer: Customer = Depends(get_current_customer),
    db: AsyncSession = Depends(get_db)
):
    cart = await get_cart_with_items(db, current_customer.id)
    await remove_item(db, cart.id, item_id)
    await db.commit()
