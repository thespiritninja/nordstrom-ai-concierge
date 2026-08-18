from pydantic import BaseModel, ConfigDict
from typing import Optional
from uuid import UUID
from datetime import datetime
from .product import ProductVariantResponse

class OrderItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    order_id: UUID
    variant_id: UUID
    quantity: int
    unit_price: float
    variant: Optional[ProductVariantResponse] = None

class OrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    customer_id: UUID
    status: str
    total_amount: float
    created_at: datetime
    updated_at: datetime

class OrderDetailResponse(OrderResponse):
    items: list[OrderItemResponse]
