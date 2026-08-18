from pydantic import BaseModel, ConfigDict
from typing import Optional
from uuid import UUID
from datetime import datetime

class CustomerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    email: str
    first_name: str
    last_name: str
    created_at: datetime
    updated_at: datetime

class PreferenceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    customer_id: UUID
    preferred_colors: list[str]
    preferred_styles: list[str]
    preferred_categories: list[str]
    preferred_brands: list[str]
    preferred_sizes: list[str]
    budget_min: Optional[float]
    budget_max: Optional[float]
    disliked_colors: list[str]
    disliked_styles: list[str]

class PreferenceUpdateRequest(BaseModel):
    preferred_colors: Optional[list[str]] = None
    preferred_styles: Optional[list[str]] = None
    preferred_categories: Optional[list[str]] = None
    preferred_brands: Optional[list[str]] = None
    preferred_sizes: Optional[list[str]] = None
    budget_min: Optional[float] = None
    budget_max: Optional[float] = None
    disliked_colors: Optional[list[str]] = None
    disliked_styles: Optional[list[str]] = None

class CustomerUpdateRequest(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
