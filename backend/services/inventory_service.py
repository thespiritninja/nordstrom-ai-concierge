from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models.product import Inventory
import uuid

async def get_available_quantity(db: AsyncSession, variant_id: uuid.UUID) -> int:
    stmt = select(Inventory).where(Inventory.variant_id == variant_id)
    result = await db.execute(stmt)
    inv = result.scalar_one_or_none()
    if not inv:
        return 0
    return max(0, inv.quantity - inv.reserved_quantity)

async def reserve_stock(db: AsyncSession, variant_id: uuid.UUID, qty: int) -> bool:
    stmt = select(Inventory).where(Inventory.variant_id == variant_id)
    result = await db.execute(stmt)
    inv = result.scalar_one_or_none()
    
    if not inv:
        return False
        
    available = inv.quantity - inv.reserved_quantity
    if available >= qty:
        inv.reserved_quantity += qty
        await db.flush()
        return True
    return False

async def release_stock(db: AsyncSession, variant_id: uuid.UUID, qty: int):
    stmt = select(Inventory).where(Inventory.variant_id == variant_id)
    result = await db.execute(stmt)
    inv = result.scalar_one_or_none()
    
    if inv:
        inv.reserved_quantity = max(0, inv.reserved_quantity - qty)
        await db.flush()
