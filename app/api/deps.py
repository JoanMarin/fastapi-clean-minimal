from fastapi import Depends
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.repositories.order_repository import SqlAlchemyOrderRepository


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


def get_order_repository(db: Session = Depends(get_db)):
    return SqlAlchemyOrderRepository(db)
