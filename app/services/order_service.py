from datetime import timedelta
from typing import Iterable
from app.domain.models import Order, Customer, OrderItem
from app.domain.interfaces import OrderRepositoryProtocol


class DomainError(Exception):
    pass


class InfrastructureError(Exception):
    pass


VIP_THRESHOLD = 300.0


class OrderService:
    def __init__(self, repo: OrderRepositoryProtocol):
        self.repo = repo

    def _validate_items(self, items: Iterable[OrderItem]) -> None:
        for i in items:
            if i.quantity <= 0:
                raise DomainError(f"quantity must be > 0 for sku={i.sku}")
            if i.price_unit < 0:
                raise DomainError(f"price_unit must be >= 0 for sku={i.sku}")

    def _compute_total(self, items: Iterable[OrderItem]) -> float:
        return sum(i.line_total for i in items)

    def _compute_is_vip(self, total: float) -> bool:
        return total > VIP_THRESHOLD

    def _compute_arrival_date(self, date, is_vip: bool):
        days = 3 if is_vip else 5
        return date + timedelta(days=days)

    def create_order_from_data(self, external_id: str, customer_data, items_data, date):
        customer = Customer(
            email=customer_data.email,
            name=customer_data.name,
            client_id=customer_data.client_id,
        )
        items = [
            OrderItem(sku=i.sku, quantity=i.quantity, price_unit=i.price_unit)
            for i in items_data
        ]
        self._validate_items(items)
        total = self._compute_total(items)
        is_vip = self._compute_is_vip(total)
        arrival_date = self._compute_arrival_date(date, is_vip)
        order = Order(
            external_id=external_id,
            customer=customer,
            items=items,
            date=date,
            arrival_date=arrival_date,
            total=total,
            is_vip=is_vip,
        )

        try:
            created = self.repo.create_order(order)
        except Exception as e:
            raise InfrastructureError(str(e))

        return created

    def build_report(self):
        orders = self.repo.list_orders()
        report = {}

        for o in orders:
            key = o.customer.email
            if key not in report:
                report[key] = {
                    "customer_email": key,
                    "total_orders": 0,
                    "total_amount_spent": 0.0,
                    "arrival_dates": [],
                }

            report[key]["total_orders"] += 1
            report[key]["total_amount_spent"] += o.total
            report[key]["arrival_dates"].append(o.arrival_date)

        out = []

        for r in report.values():
            is_vip = r["total_amount_spent"] > VIP_THRESHOLD
            arrival_date = min(r["arrival_dates"])
            out.append(
                {
                    "customer_email": r["customer_email"],
                    "total_orders": r["total_orders"],
                    "total_amount_spent": round(r["total_amount_spent"], 2),
                    "is_vip": is_vip,
                    "arrival_date": arrival_date,
                }
            )

        return out
