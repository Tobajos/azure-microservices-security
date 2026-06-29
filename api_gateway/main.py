import os
from fastapi import FastAPI, Header, HTTPException
import httpx

app = FastAPI(
    title="API Gateway",
    description="Brama API dla systemu mikroserwisowego. Lokalnie symuluje działanie Azure API Management.",
    version="1.0.0"
)

USERS_SERVICE_URL = os.getenv("USERS_SERVICE_URL", "http://localhost:8001")
ORDERS_SERVICE_URL = os.getenv("ORDERS_SERVICE_URL", "http://localhost:8002")
PAYMENTS_SERVICE_URL = os.getenv("PAYMENTS_SERVICE_URL", "http://localhost:8003")

VALID_API_KEY = os.getenv("API_KEY", "student-api-key")
INTERNAL_SECRET = os.getenv("PAYMENTS_SECRET", "local-dev-secret")


def validate_api_key(x_api_key: str | None):
    if x_api_key != VALID_API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key"
        )


async def safe_get(url: str):
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url)
            response.raise_for_status()
            return response.json()
    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail=f"Service unavailable: {url}"
        )
    except httpx.HTTPStatusError as error:
        raise HTTPException(
            status_code=error.response.status_code,
            detail=error.response.text
        )


async def safe_post(url: str, json_data: dict, headers: dict):
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(
                url,
                json=json_data,
                headers=headers
            )
            response.raise_for_status()
            return response.json()
    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail=f"Service unavailable: {url}"
        )
    except httpx.HTTPStatusError as error:
        raise HTTPException(
            status_code=error.response.status_code,
            detail=error.response.text
        )


@app.get("/")
def root():
    return {
        "service": "api-gateway",
        "status": "running",
        "environment": "local-or-azure",
        "description": "API Gateway przygotowany do działania lokalnie oraz w Azure App Service.",
        "users_service_url": USERS_SERVICE_URL,
        "orders_service_url": ORDERS_SERVICE_URL,
        "payments_service_url": PAYMENTS_SERVICE_URL
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "api-gateway"
    }


@app.get("/gateway/users/me")
async def get_user(x_api_key: str | None = Header(default=None)):
    validate_api_key(x_api_key)

    return await safe_get(f"{USERS_SERVICE_URL}/users/me")


@app.get("/gateway/orders")
async def get_orders(x_api_key: str | None = Header(default=None)):
    validate_api_key(x_api_key)

    return await safe_get(f"{ORDERS_SERVICE_URL}/orders")


@app.post("/gateway/payments")
async def create_payment(
    payment_data: dict,
    x_api_key: str | None = Header(default=None)
):
    validate_api_key(x_api_key)

    return await safe_post(
        f"{PAYMENTS_SERVICE_URL}/payments",
        json_data=payment_data,
        headers={
            "x-internal-secret": INTERNAL_SECRET
        }
    )