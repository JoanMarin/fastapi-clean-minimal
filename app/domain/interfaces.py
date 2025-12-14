from typing import Protocol, List
from app.domain.models import Order


class OrderRepositoryProtocol(Protocol):
    def create_order(self, order: Order) -> Order: ...
    def list_orders(self) -> List[Order]: ...
