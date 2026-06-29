from fastapi import FastAPI, Request
from datetime import datetime

app = FastAPI(
    title="Orders Service",
    description="Mikroserwis zamówień przygotowany do uruchomienia lokalnie oraz w Azure App Service.",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "service": "orders-service",
        "status": "running",
        "environment": "local-or-azure"
    }


@app.get("/orders")
def get_orders(request: Request):
    return {
        "user_id": 1,
        "orders": [
            {
                "id": 101,
                "product": "Laptop",
                "price": 4500,
                "status": "paid"
            },
            {
                "id": 102,
                "product": "Mouse",
                "price": 120,
                "status": "new"
            }
        ],
        "source_ip": request.client.host,
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    return {
        "id": order_id,
        "product": "Laptop",
        "price": 4500,
        "status": "paid"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "orders-service"
    }