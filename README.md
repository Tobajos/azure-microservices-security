# Azure Microservices Security Project

Projekt zaliczeniowy z przedmiotu Bezpieczeństwo danych w systemach rozproszonych.

## Opis

Projekt przedstawia prosty system mikroserwisowy przygotowany w technologii FastAPI. System składa się z kilku niezależnych usług komunikujących się przez API Gateway.

## Mikroserwisy

- `users_service` — mikroserwis użytkowników
- `orders_service` — mikroserwis zamówień
- `payments_service` — mikroserwis płatności
- `api_gateway` — brama API pośrednicząca w komunikacji z mikroserwisami

## Technologie

- Python
- FastAPI
- Uvicorn
- HTTPX
- Swagger UI
- Microsoft Azure App Service
- Azure API Management
- Azure Key Vault
- Application Insights

## Uruchomienie lokalne

### 1. Utworzenie i aktywacja środowiska

```powershell
python -m venv venv
venv\Scripts\activate