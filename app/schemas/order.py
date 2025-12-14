from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional
from typing_extensions import Annotated
from datetime import datetime


class OrderItemCreate(BaseModel):
    sku: str
    quantity: Annotated[int, Field(gt=0)]
    price_unit: Annotated[float, Field(ge=0)]


class CustomerCreate(BaseModel):
    email: EmailStr
    name: str
    client_id: Optional[str] = None


class OrderCreate(BaseModel):
    external_id: str
    customer: CustomerCreate
    items: List[OrderItemCreate]
    date: datetime


class OrderReportItem(BaseModel):
    customer_email: str
    total_orders: int
    total_amount_spent: float
    is_vip: bool
    arrival_date: datetime
