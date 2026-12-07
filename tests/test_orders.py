from app.models import Customer, Order


def test_every_order_has_a_customer(session):
    for order in session.query(Order).all():
        assert session.query(Customer).filter(Customer.id == order.customer_id).one()
