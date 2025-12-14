from dataclasses import dataclass
from datetime import datetime
from typing import List


@dataclass
class OrderItem:
    sku: str
    quantity: int
    price_unit: float

    @property
    def line_total(self) -> float:
        return self.quantity * self.price_unit


@dataclass
class Customer:
    email: str
    name: str
    client_id: str | None = None


@dataclass
class Order:
    external_id: str
    customer: Customer
    items: List[OrderItem]
    date: datetime
    arrival_date: datetime
    total: float
    is_vip: bool
