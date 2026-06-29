from fastapi import FastAPI, Request
from datetime import datetime

app = FastAPI(
    title="Users Service",
    description="Mikroserwis użytkowników przygotowany do uruchomienia lokalnie oraz w Azure App Service.",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "service": "users-service",
        "status": "running",
        "environment": "local-or-azure"
    }


@app.get("/users/me")
def get_current_user(request: Request):
    return {
        "id": 1,
        "name": "Jan Kowalski",
        "email": "jan.kowalski@example.com",
        "role": "student",
        "source_ip": request.client.host,
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "users-service"
    }