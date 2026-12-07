from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_session
from app.models import Customer, Order

router = APIRouter(prefix="/orders")

REGIONS = ("eu", "us", "apac")


@router.get("")
def list_orders(account_id: int, session: Session = Depends(get_session)):
    orders = session.query(Order).filter(Order.account_id == account_id).order_by(Order.created_at.desc()).all()
    result = []
    for order in orders:
        customer = session.query(Customer).filter(Customer.id == order.customer_id).one()
        result.append({"id": order.id, "total": str(order.total), "status": order.status, "customer": customer.name})
    return result


@router.get("/export")
def export_orders(session: Session = Depends(get_session)):
    orders = session.query(Order).order_by(Order.created_at).all()
    return [
        {"id": order.id, "account_id": order.account_id, "total": str(order.total), "status": order.status}
        for order in orders
    ]


@router.get("/summary")
def regional_summary(session: Session = Depends(get_session)):
    totals = {}
    for region in REGIONS:
        totals[region] = session.query(Order).join(Customer).filter(Customer.region == region).count()
    return totals
