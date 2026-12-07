import requests
from fastapi import APIRouter

router = APIRouter(prefix="/shipping")

RATES_URL = "https://rates.example.com/v1/quote"


@router.get("/quote")
async def shipping_quote(postcode: str, weight_kg: float):
    response = requests.get(RATES_URL, params={"postcode": postcode, "weight": weight_kg}, timeout=10)
    response.raise_for_status()
    return response.json()
