# Shop API

Orders, customers and shipping quotes for the shop. It runs on FastAPI with PostgreSQL, and Alembic keeps the
database schema.

```sh
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app
```
