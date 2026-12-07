from datetime import datetime, timezone

_VISITS = {}


def remember_visit(visitor, customer_id):
    _VISITS[(visitor, customer_id)] = datetime.now(timezone.utc)


def last_visit(visitor, customer_id):
    return _VISITS.get((visitor, customer_id))
