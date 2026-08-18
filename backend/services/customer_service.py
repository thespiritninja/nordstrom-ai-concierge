from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models.customer import Customer, CustomerPreference
from schemas.auth import RegisterRequest
from schemas.customer import CustomerUpdateRequest, PreferenceUpdateRequest
from services.auth_service import hash_password
import uuid

async def create_customer(db: AsyncSession, data: RegisterRequest) -> Customer:
    customer = Customer(
        email=data.email,
        hashed_password=hash_password(data.password),
        first_name=data.first_name,
        last_name=data.last_name
    )
    db.add(customer)
    await db.flush()
    return customer

async def get_customer_by_email(db: AsyncSession, email: str) -> Customer | None:
    stmt = select(Customer).where(Customer.email == email)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()

async def get_customer_by_id(db: AsyncSession, id: uuid.UUID) -> Customer | None:
    stmt = select(Customer).where(Customer.id == id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()

async def update_customer(db: AsyncSession, customer: Customer, data: CustomerUpdateRequest) -> Customer:
    if data.first_name is not None:
        customer.first_name = data.first_name
    if data.last_name is not None:
        customer.last_name = data.last_name
    await db.flush()
    return customer

async def get_or_create_preferences(db: AsyncSession, customer_id: uuid.UUID) -> CustomerPreference:
    stmt = select(CustomerPreference).where(CustomerPreference.customer_id == customer_id)
    result = await db.execute(stmt)
    pref = result.scalar_one_or_none()
    
    if not pref:
        pref = CustomerPreference(customer_id=customer_id)
        db.add(pref)
        await db.flush()
    return pref

async def update_preferences(db: AsyncSession, customer_id: uuid.UUID, data: PreferenceUpdateRequest) -> CustomerPreference:
    pref = await get_or_create_preferences(db, customer_id)
    
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(pref, key, value)
        
    await db.flush()
    return pref
