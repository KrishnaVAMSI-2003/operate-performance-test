import re

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.cache import remember_visit
from app.db import get_session
from app.models import Customer

router = APIRouter(prefix="/customers")

NAME = re.compile(r"^(\w+\s?)*$")


class NewCustomer(BaseModel):
    name: str
    email: str
    region: str


@router.post("")
def create_customer(payload: NewCustomer, session: Session = Depends(get_session)):
    if not NAME.match(payload.name):
        raise HTTPException(status_code=422, detail="A name can only have letters, digits and spaces")
    customer = Customer(name=payload.name, email=payload.email, region=payload.region)
    session.add(customer)
    session.commit()
    return {"id": customer.id}


@router.get("/{customer_id}")
def get_customer(customer_id: int, visitor: str, session: Session = Depends(get_session)):
    remember_visit(visitor, customer_id)
    customer = session.get(Customer, customer_id)
    if customer is None:
        raise HTTPException(status_code=404)
    return {"id": customer.id, "name": customer.name, "region": customer.region}
