"""One-off: set the region of the customers created before regions existed."""

from app.db import SessionLocal
from app.models import Customer, Order


def main():
    session = SessionLocal()
    for customer in session.query(Customer).filter(Customer.region == "").all():
        last_order = (
            session.query(Order).filter(Order.customer_id == customer.id).order_by(Order.created_at.desc()).first()
        )
        customer.region = "us" if last_order is not None and last_order.total > 100 else "eu"
    session.commit()


if __name__ == "__main__":
    main()
