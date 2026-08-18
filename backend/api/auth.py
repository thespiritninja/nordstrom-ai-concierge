from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from db.session import get_db
from schemas.auth import RegisterRequest, LoginRequest, RefreshRequest, TokenResponse
from services.auth_service import verify_password, create_access_token, create_refresh_token, decode_token
from services.customer_service import create_customer, get_customer_by_email

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=TokenResponse)
async def register(data: RegisterRequest, db: AsyncSession = Depends(get_db)):
    existing = await get_customer_by_email(db, data.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
        
    customer = await create_customer(db, data)
    await db.commit()
    
    access_token = create_access_token(data={"sub": str(customer.id)})
    refresh_token = create_refresh_token(data={"sub": str(customer.id)})
    
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)

@router.post("/login", response_model=TokenResponse)
async def login(data: LoginRequest, db: AsyncSession = Depends(get_db)):
    customer = await get_customer_by_email(db, data.email)
    if not customer or not verify_password(data.password, customer.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
        
    access_token = create_access_token(data={"sub": str(customer.id)})
    refresh_token = create_refresh_token(data={"sub": str(customer.id)})
    
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)

@router.post("/refresh", response_model=TokenResponse)
async def refresh(data: RefreshRequest):
    payload = decode_token(data.refresh_token)
    customer_id = payload.get("sub")
    if not customer_id:
        raise HTTPException(status_code=401, detail="Invalid token")
        
    access_token = create_access_token(data={"sub": customer_id})
    refresh_token = create_refresh_token(data={"sub": customer_id})
    
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)
