from pydantic import BaseModel, ConfigDict, computed_field, model_validator
from typing import Optional, Any
from uuid import UUID
from datetime import datetime

class AddItemRequest(BaseModel):
    variant_id: UUID
    quantity: int

class UpdateItemRequest(BaseModel):
    quantity: int

class CartItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    cart_id: UUID
    variant_id: UUID
    quantity: int
    created_at: datetime
    updated_at: datetime

    # Flattened from variant + variant.product
    product_name: str = ""
    brand: str = ""
    color: str = ""
    size: str = ""
    price: float = 0.0

    @model_validator(mode="before")
    @classmethod
    def flatten_variant(cls, data: Any) -> Any:
        if hasattr(data, "variant") and data.variant is not None:
            v = data.variant
            data.__dict__["color"] = v.color
            data.__dict__["size"] = v.size
            data.__dict__["price"] = float(v.price)
            if hasattr(v, "product") and v.product is not None:
                data.__dict__["product_name"] = v.product.name
                data.__dict__["brand"] = v.product.brand
        return data

class CartResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    customer_id: UUID
    status: str
    created_at: datetime
    updated_at: datetime
    items: list[CartItemResponse]

    @computed_field
    @property
    def subtotal(self) -> float:
        return round(sum(item.price * item.quantity for item in self.items), 2)
