from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, or_
from sqlalchemy.orm import selectinload
from models.product import Product, ProductVariant, Inventory
from schemas.product import ProductSearchParams
import uuid

async def search_products(db: AsyncSession, filters: ProductSearchParams) -> tuple[list[Product], int]:
    stmt = select(Product)
    
    # We may need to join with ProductVariant if we filter by color, size, or price bounds
    needs_variant_join = any([filters.color, filters.size, filters.min_price is not None, filters.max_price is not None])
    
    if needs_variant_join:
        stmt = stmt.join(Product.variants)
        
    if filters.category:
        stmt = stmt.where(Product.category == filters.category)
    if filters.subcategory:
        stmt = stmt.where(Product.subcategory == filters.subcategory)
    if filters.brand:
        stmt = stmt.where(Product.brand == filters.brand)
    if filters.q:
        search_term = f"%{filters.q}%"
        stmt = stmt.where(or_(
            Product.name.ilike(search_term),
            Product.description.ilike(search_term)
        ))
        
    if filters.color:
        stmt = stmt.where(ProductVariant.color == filters.color)
    if filters.size:
        stmt = stmt.where(ProductVariant.size == filters.size)
    if filters.min_price is not None:
        stmt = stmt.where(ProductVariant.price >= filters.min_price)
    if filters.max_price is not None:
        stmt = stmt.where(ProductVariant.price <= filters.max_price)
        
    # Get total count before pagination
    count_stmt = select(func.count(Product.id.distinct()))
    if needs_variant_join:
        count_stmt = count_stmt.join(Product.variants)
    
    # Apply same filters to count_stmt
    if filters.category:
        count_stmt = count_stmt.where(Product.category == filters.category)
    if filters.subcategory:
        count_stmt = count_stmt.where(Product.subcategory == filters.subcategory)
    if filters.brand:
        count_stmt = count_stmt.where(Product.brand == filters.brand)
    if filters.q:
        search_term = f"%{filters.q}%"
        count_stmt = count_stmt.where(or_(
            Product.name.ilike(search_term),
            Product.description.ilike(search_term)
        ))
    if filters.color:
        count_stmt = count_stmt.where(ProductVariant.color == filters.color)
    if filters.size:
        count_stmt = count_stmt.where(ProductVariant.size == filters.size)
    if filters.min_price is not None:
        count_stmt = count_stmt.where(ProductVariant.price >= filters.min_price)
    if filters.max_price is not None:
        count_stmt = count_stmt.where(ProductVariant.price <= filters.max_price)

    total = await db.scalar(count_stmt) or 0
    
    # Sort
    if filters.sort_by == "price_asc":
        stmt = stmt.order_by(Product.base_price.asc())
    elif filters.sort_by == "price_desc":
        stmt = stmt.order_by(Product.base_price.desc())
    elif filters.sort_by == "rating":
        stmt = stmt.order_by(Product.rating.desc())
    elif filters.sort_by == "newest":
        stmt = stmt.order_by(Product.created_at.desc())
    else:
        stmt = stmt.order_by(Product.rating.desc())
        
    # Pagination
    offset = (filters.page - 1) * filters.page_size
    stmt = stmt.distinct().offset(offset).limit(filters.page_size).options(selectinload(Product.variants).selectinload(ProductVariant.inventory))
    
    result = await db.execute(stmt)
    products = result.scalars().all()
    
    return list(products), total

async def get_product_by_id(db: AsyncSession, id: uuid.UUID) -> Product | None:
    stmt = select(Product).where(Product.id == id).options(selectinload(Product.variants).selectinload(ProductVariant.inventory))
    result = await db.execute(stmt)
    return result.scalar_one_or_none()
