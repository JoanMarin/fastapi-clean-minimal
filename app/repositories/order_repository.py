from sqlalchemy.orm import Session, selectinload
from typing import List
from app.domain.models import Order, Customer, OrderItem
from app.domain.interfaces import OrderRepositoryProtocol
from app.db import models as orm_models


class SqlAlchemyOrderRepository(OrderRepositoryProtocol):
    def __init__(self, db: Session):
        self.db = db

    def _get_or_create_customer(self, cust: Customer) -> orm_models.CustomerORM:
        customer = (
            self.db.query(orm_models.CustomerORM)
            .filter(orm_models.CustomerORM.email == cust.email)
            .first()
        )

        if not customer:
            customer = orm_models.CustomerORM(
                email=cust.email, name=cust.name, client_id=cust.client_id
            )
            self.db.add(customer)
            self.db.flush()

        return customer

    def create_order(self, order: Order) -> Order:
        try:
            customer_orm = self._get_or_create_customer(order.customer)
            order_orm = orm_models.OrderORM(
                external_id=order.external_id,
                date=order.date,
                arrival_date=order.arrival_date,
                total=order.total,
                is_vip=order.is_vip,
                customer=customer_orm,
            )
            self.db.add(order_orm)
            self.db.flush()

            for item in order.items:
                item_orm = orm_models.OrderItemORM(
                    sku=item.sku,
                    quantity=item.quantity,
                    price_unit=item.price_unit,
                    order=order_orm,
                )
                self.db.add(item_orm)

            self.db.commit()

            return order
        except Exception:
            self.db.rollback()
            raise

    def list_orders(self) -> List[Order]:
        results = []
        orders = (
            self.db.query(orm_models.OrderORM)
            .options(
                selectinload(orm_models.OrderORM.customer),
                selectinload(orm_models.OrderORM.items),
            )
            .all()
        )

        return [
            Order(
                external_id=o.external_id,
                customer=Customer(
                    email=o.customer.email,
                    name=o.customer.name,
                    client_id=o.customer.client_id,
                ),
                items=[
                    OrderItem(
                        sku=i.sku,
                        quantity=i.quantity,
                        price_unit=i.price_unit,
                    )
                    for i in o.items
                ],
                date=o.date,
                arrival_date=o.arrival_date,
                total=o.total,
                is_vip=o.is_vip,
            )
            for o in orders
        ]
