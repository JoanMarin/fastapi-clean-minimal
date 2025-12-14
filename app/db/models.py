from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base
from datetime import datetime


class CustomerORM(Base):
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(String, nullable=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, index=True)

    orders = relationship(
        "OrderORM", back_populates="customer", cascade="all, delete-orphan"
    )


class OrderORM(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    external_id = Column(String, index=True, unique=False)
    date = Column(DateTime, nullable=False)
    arrival_date = Column(DateTime, nullable=False)
    total = Column(Float, nullable=False)
    is_vip = Column(Boolean, default=False)

    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    customer = relationship("CustomerORM", back_populates="orders")

    items = relationship(
        "OrderItemORM", back_populates="order", cascade="all, delete-orphan"
    )


class OrderItemORM(Base):
    __tablename__ = "order_items"
    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    price_unit = Column(Float, nullable=False)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)

    order = relationship("OrderORM", back_populates="items")
