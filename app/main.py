from fastapi import FastAPI

from app.routes import customers, orders, shipping

app = FastAPI()
app.include_router(orders.router)
app.include_router(customers.router)
app.include_router(shipping.router)
