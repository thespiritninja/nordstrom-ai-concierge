from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from db.session import get_db
from models.product import Inventory
from schemas.product import InventoryResponse
import uuid

router = APIRouter(prefix="/inventory", tags=["inventory"])

@router.get("/{variant_id}", response_model=InventoryResponse)
async def get_inventory(variant_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    stmt = select(Inventory).where(Inventory.variant_id == variant_id)
    result = await db.execute(stmt)
    inv = result.scalar_one_or_none()
    
    if not inv:
        raise HTTPException(status_code=404, detail="Inventory not found")
        
    return InventoryResponse.model_validate(inv)
