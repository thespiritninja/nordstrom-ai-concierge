from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from db.session import get_db
from schemas.product import PaginatedProductResponse, ProductDetailResponse, ProductSearchParams
from services.product_service import search_products, get_product_by_id
import uuid
import math

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/search", response_model=PaginatedProductResponse)
async def search(
    category: Optional[str] = None,
    subcategory: Optional[str] = None,
    brand: Optional[str] = None,
    color: Optional[str] = None,
    size: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    q: Optional[str] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(24, ge=1, le=100),
    sort_by: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    filters = ProductSearchParams(
        category=category,
        subcategory=subcategory,
        brand=brand,
        color=color,
        size=size,
        min_price=min_price,
        max_price=max_price,
        q=q,
        page=page,
        page_size=page_size,
        sort_by=sort_by
    )
    
    items, total = await search_products(db, filters)
    total_pages = math.ceil(total / page_size) if total > 0 else 0
    
    return PaginatedProductResponse(
        items=items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

@router.get("/{product_id}", response_model=ProductDetailResponse)
async def get_product(product_id: uuid.UUID, db: AsyncSession = Depends(get_db)):
    product = await get_product_by_id(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
