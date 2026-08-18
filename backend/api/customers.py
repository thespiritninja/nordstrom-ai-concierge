from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from db.session import get_db
from models.customer import Customer
from schemas.customer import CustomerResponse, CustomerUpdateRequest, PreferenceResponse, PreferenceUpdateRequest
from services.auth_service import get_current_customer
from services.customer_service import update_customer, get_or_create_preferences, update_preferences

router = APIRouter(prefix="/customers", tags=["customers"])

@router.get("/me", response_model=CustomerResponse)
async def get_me(current_customer: Customer = Depends(get_current_customer)):
    return current_customer

@router.put("/me", response_model=CustomerResponse)
async def update_me(
    data: CustomerUpdateRequest,
    current_customer: Customer = Depends(get_current_customer),
    db: AsyncSession = Depends(get_db)
):
    customer = await update_customer(db, current_customer, data)
    await db.commit()
    return customer

@router.get("/me/preferences", response_model=PreferenceResponse)
async def get_my_preferences(
    current_customer: Customer = Depends(get_current_customer),
    db: AsyncSession = Depends(get_db)
):
    pref = await get_or_create_preferences(db, current_customer.id)
    await db.commit()
    return pref

@router.put("/me/preferences", response_model=PreferenceResponse)
async def update_my_preferences(
    data: PreferenceUpdateRequest,
    current_customer: Customer = Depends(get_current_customer),
    db: AsyncSession = Depends(get_db)
):
    pref = await update_preferences(db, current_customer.id, data)
    await db.commit()
    return pref
