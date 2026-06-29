import os
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(
    title="Payments Service",
    description="Mikroserwis płatności zabezpieczony sekretem wewnętrznym. Przygotowany do uruchomienia lokalnie oraz w Azure App Service.",
    version="1.0.0"
)


class PaymentRequest(BaseModel):
    order_id: int
    amount: float
    currency: str = "PLN"


@app.get("/")
def root():
    return {
        "service": "payments-service",
        "status": "running",
        "environment": "local-or-azure",
        "security": "requires x-internal-secret header"
    }


@app.post("/payments")
def create_payment(
    payment: PaymentRequest,
    x_internal_secret: str | None = Header(default=None)
):
    expected_secret = os.getenv("PAYMENTS_SECRET", "local-dev-secret")

    if x_internal_secret != expected_secret:
        raise HTTPException(
            status_code=403,
            detail="Invalid internal service secret"
        )

    return {
        "payment_id": 501,
        "order_id": payment.order_id,
        "amount": payment.amount,
        "currency": payment.currency,
        "status": "accepted",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "payments-service"
    }