from fastapi import APIRouter, Depends, HTTPException
from app.schemas.order import OrderCreate, OrderReportItem
from app.api.deps import get_order_repository
from app.services.order_service import OrderService, DomainError, InfrastructureError
from app.domain.interfaces import OrderRepositoryProtocol
from typing import List

router = APIRouter()


@router.post("/orders", status_code=201)
def create_order(
    payload: OrderCreate, repo: OrderRepositoryProtocol = Depends(get_order_repository)
):
    service = OrderService(repo)

    try:
        order = service.create_order_from_data(
            external_id=payload.external_id,
            customer_data=payload.customer,
            items_data=payload.items,
            date=payload.date,
        )

        return {"status": "created", "external_id": payload.external_id}
    except DomainError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except InfrastructureError as e:
        raise HTTPException(
            status_code=500, detail="internal error while persisting order"
        )


@router.get("/orders/report", response_model=List[OrderReportItem])
def get_report(repo: OrderRepositoryProtocol = Depends(get_order_repository)):
    service = OrderService(repo)

    try:
        report = service.build_report()

        return report
    except Exception as e:
        raise HTTPException(status_code=500, detail="unable to build report")
