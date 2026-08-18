import uuid
from datetime import datetime
from sqlalchemy import String, DateTime, ARRAY, Numeric, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from db.base import Base

class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String)
    first_name: Mapped[str] = mapped_column(String)
    last_name: Mapped[str] = mapped_column(String)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    preferences: Mapped["CustomerPreference"] = relationship(back_populates="customer", uselist=False)

class CustomerPreference(Base):
    __tablename__ = "customer_preferences"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    customer_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("customers.id"))
    preferred_colors: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)
    preferred_styles: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)
    preferred_categories: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)
    preferred_brands: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)
    preferred_sizes: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)
    budget_min: Mapped[float] = mapped_column(Numeric(10, 2), nullable=True)
    budget_max: Mapped[float] = mapped_column(Numeric(10, 2), nullable=True)
    disliked_colors: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)
    disliked_styles: Mapped[list[str]] = mapped_column(ARRAY(String), default=list)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    customer: Mapped["Customer"] = relationship(back_populates="preferences")
