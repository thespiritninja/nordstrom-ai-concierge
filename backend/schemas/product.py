from pydantic import BaseModel, ConfigDict, computed_field, model_validator
from typing import Optional, Any
from uuid import UUID
from datetime import datetime

class InventoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    variant_id: UUID
    location_id: str
    quantity: int
    reserved_quantity: int
    updated_at: datetime

    @computed_field
    @property
    def quantity_available(self) -> int:
        return max(0, self.quantity - self.reserved_quantity)

class ProductVariantResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    product_id: UUID
    sku: str
    color: str
    size: str
    price: float
    created_at: datetime
    inventory: Optional[InventoryResponse] = None

class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    name: str
    description: str
    brand: str
    category: str
    subcategory: str
    gender: str
    material: str
    base_price: float
    rating: float
    created_at: datetime
    updated_at: datetime

class ProductDetailResponse(ProductResponse):
    variants: list[ProductVariantResponse]

class ProductSearchParams(BaseModel):
    category: Optional[str] = None
    subcategory: Optional[str] = None
    brand: Optional[str] = None
    color: Optional[str] = None
    size: Optional[str] = None
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    q: Optional[str] = None
    page: int = 1
    page_size: int = 24
    sort_by: Optional[str] = None

class ProductSummaryResponse(BaseModel):
    """Lightweight product representation for search/listing pages."""
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    name: str
    brand: str
    category: str
    subcategory: str
    rating: float
    price: float = 0.0
    colors: list[str] = []

    @model_validator(mode='before')
    @classmethod
    def populate_computed(cls, data: Any) -> Any:
        if hasattr(data, 'base_price'):
            data.__dict__['price'] = float(data.base_price)
            try:
                if data.variants:
                    seen: list[str] = []
                    for v in data.variants:
                        if v.color and v.color not in seen:
                            seen.append(v.color)
                    data.__dict__['colors'] = seen
            except AttributeError:
                pass
        return data

class PaginatedProductResponse(BaseModel):
    items: list[ProductSummaryResponse]
    total: int
    page: int
    page_size: int
    total_pages: int
