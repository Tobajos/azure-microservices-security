# Azure Microservices Security Project

Projekt zaliczeniowy z przedmiotu **Bezpieczeństwo danych w systemach rozproszonych**.

## Opis projektu

Projekt przedstawia prosty system mikroserwisowy przygotowany w technologii **FastAPI**. Celem projektu jest pokazanie sposobu projektowania, zabezpieczania i testowania komunikacji pomiędzy usługami w systemie rozproszonym.

System składa się z kilku niezależnych mikroserwisów komunikujących się przez bramę API. W wersji lokalnej rolę bramy pełni własny mikroserwis `api_gateway`. Kod został przygotowany również do uruchomienia w środowisku **Microsoft Azure**, z wykorzystaniem usług takich jak **Azure App Service**, **Azure API Management**, **Azure Key Vault** oraz **Application Insights**.

## Mikroserwisy

Projekt składa się z następujących usług:

- `users_service` — mikroserwis użytkowników,
- `orders_service` — mikroserwis zamówień,
- `payments_service` — mikroserwis płatności,
- `api_gateway` — brama API pośrednicząca w komunikacji z mikroserwisami.

## Technologie

W projekcie wykorzystano:

- Python,
- FastAPI,
- Uvicorn,
- HTTPX,
- Swagger UI,
- Microsoft Azure App Service,
- Azure API Management,
- Azure Key Vault,
- Application Insights,
- Log Analytics Workspace.

## Struktura projektu

```text
azure-microservices-security/
│
├── api_gateway/
│   ├── main.py
│   ├── requirements.txt
│   └── startup.txt
│
├── users_service/
│   ├── main.py
│   ├── requirements.txt
│   └── startup.txt
│
├── orders_service/
│   ├── main.py
│   ├── requirements.txt
│   └── startup.txt
│
├── payments_service/
│   ├── main.py
│   ├── requirements.txt
│   └── startup.txt
│
├── .gitignore
└── README.md
```

## Opis usług

### Users Service

Mikroserwis `users_service` odpowiada za udostępnianie przykładowych danych użytkownika.

Najważniejsze endpointy:

```http
GET /users/me
GET /health
```

Przykładowa odpowiedź endpointu `/users/me`:

```json
{
  "id": 1,
  "name": "Jan Kowalski",
  "email": "jan.kowalski@example.com",
  "role": "student",
  "source_ip": "127.0.0.1",
  "timestamp": "2026-06-23T07:25:00.684055"
}
```

### Orders Service

Mikroserwis `orders_service` odpowiada za udostępnianie przykładowych zamówień.

Najważniejsze endpointy:

```http
GET /orders
GET /orders/{order_id}
GET /health
```

Endpoint `/orders` zwraca listę przykładowych zamówień użytkownika.

### Payments Service

Mikroserwis `payments_service` odpowiada za obsługę przykładowej płatności.

Najważniejsze endpointy:

```http
POST /payments
GET /health
```

Endpoint `/payments` wymaga dodatkowego nagłówka bezpieczeństwa:

```http
x-internal-secret: local-dev-secret
```

Przykładowe body żądania:

```json
{
  "order_id": 101,
  "amount": 4500,
  "currency": "PLN"
}
```

### API Gateway

`api_gateway` pełni rolę bramy API. Przyjmuje żądania od klienta, sprawdza poprawność klucza API i przekazuje żądania do odpowiednich mikroserwisów.

Najważniejsze endpointy:

```http
GET /gateway/users/me
GET /gateway/orders
POST /gateway/payments
GET /health
```

Każde żądanie do API Gateway wymaga nagłówka:

```http
x-api-key: student-api-key
```

Jeżeli klucz nie zostanie podany albo będzie nieprawidłowy, API Gateway zwraca:

```http
401 Unauthorized
```

## Mechanizmy bezpieczeństwa

W projekcie zastosowano dwa podstawowe mechanizmy bezpieczeństwa.

### Klucz API dla API Gateway

Dostęp do endpointów bramy API wymaga przekazania poprawnego klucza:

```http
x-api-key: student-api-key
```

Mechanizm ten symuluje działanie kluczy subskrypcji w **Azure API Management**.

### Sekret wewnętrzny dla Payments Service

Mikroserwis płatności wymaga dodatkowego sekretu:

```http
x-internal-secret: local-dev-secret
```

Sekret ten nie jest podawany bezpośrednio przez użytkownika końcowego. Dodaje go API Gateway podczas przekazywania żądania do mikroserwisu płatności.

Jeżeli sekret nie zostanie podany albo jest nieprawidłowy, `payments_service` zwraca:

```http
403 Forbidden
```

## Przygotowanie pod Azure

Kod został przygotowany do uruchomienia w środowisku **Azure App Service**.

Każdy mikroserwis posiada:

- `requirements.txt` — lista zależności,
- `startup.txt` — komenda startowa dla Azure App Service.

Zawartość pliku `startup.txt`:

```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

W środowisku Azure każdy mikroserwis może działać jako osobna aplikacja **Azure App Service**.

API Gateway może korzystać ze zmiennych środowiskowych:

```text
USERS_SERVICE_URL
ORDERS_SERVICE_URL
PAYMENTS_SERVICE_URL
API_KEY
PAYMENTS_SECRET
```

Przykładowa konfiguracja dla środowiska Azure:

```text
USERS_SERVICE_URL=https://users-app.azurewebsites.net
ORDERS_SERVICE_URL=https://orders-app.azurewebsites.net
PAYMENTS_SERVICE_URL=https://payments-app.azurewebsites.net
API_KEY=student-api-key
PAYMENTS_SECRET=local-dev-secret
```

Dzięki temu adresy mikroserwisów oraz sekrety nie muszą być zapisane bezpośrednio w kodzie źródłowym.

## Uruchomienie lokalne

### 1. Klonowanie repozytorium

```powershell
git clone https://github.com/Tobajos/azure-microservices-security.git
cd azure-microservices-security
```

### 2. Utworzenie środowiska wirtualnego

```powershell
python -m venv venv
```

### 3. Aktywacja środowiska

```powershell
venv\Scripts\activate
```

### 4. Instalacja zależności

Można zainstalować zależności dla wszystkich usług jedną komendą:

```powershell
pip install fastapi uvicorn pydantic httpx
```

albo osobno dla każdej usługi:

```powershell
pip install -r users_service/requirements.txt
pip install -r orders_service/requirements.txt
pip install -r payments_service/requirements.txt
pip install -r api_gateway/requirements.txt
```

## Uruchomienie mikroserwisów

Każdy mikroserwis należy uruchomić w osobnym terminalu.

### Users Service

```powershell
python -m uvicorn users_service.main:app --host 0.0.0.0 --port 8001 --reload
```

Dokumentacja Swagger UI:

```text
http://localhost:8001/docs
```

### Orders Service

```powershell
python -m uvicorn orders_service.main:app --host 0.0.0.0 --port 8002 --reload
```

Dokumentacja Swagger UI:

```text
http://localhost:8002/docs
```

### Payments Service

```powershell
$env:PAYMENTS_SECRET="local-dev-secret"
python -m uvicorn payments_service.main:app --host 0.0.0.0 --port 8003 --reload
```

Dokumentacja Swagger UI:

```text
http://localhost:8003/docs
```

### API Gateway

```powershell
python -m uvicorn api_gateway.main:app --host 0.0.0.0 --port 8000 --reload
```

Dokumentacja Swagger UI:

```text
http://localhost:8000/docs
```

## Testy lokalne

Przykładowe testy wykonane w projekcie:

| Nr | Scenariusz | Oczekiwany wynik |
|---:|---|---|
| 1 | Poprawne wywołanie `/gateway/users/me` z kluczem API | 200 OK |
| 2 | Poprawne wywołanie `/gateway/orders` z kluczem API | 200 OK |
| 3 | Poprawne wywołanie `/gateway/payments` z kluczem API | 200 OK |
| 4 | Wywołanie API Gateway bez klucza API | 401 Unauthorized |
| 5 | Wywołanie API Gateway z błędnym kluczem API | 401 Unauthorized |
| 6 | Bezpośrednie wywołanie `payments_service` bez sekretu | 403 Forbidden |
| 7 | Bezpośrednie wywołanie `payments_service` z błędnym sekretem | 403 Forbidden |

### Przykład wywołania API Gateway

Endpoint:

```http
GET http://localhost:8000/gateway/users/me
```

Nagłówek:

```http
x-api-key: student-api-key
```

Oczekiwany wynik:

```http
200 OK
```

### Przykład błędnego wywołania API Gateway

Endpoint:

```http
GET http://localhost:8000/gateway/users/me
```

Brak nagłówka `x-api-key` lub błędny klucz.

Oczekiwany wynik:

```http
401 Unauthorized
```

### Przykład wywołania Payments Service z błędnym sekretem

Endpoint:

```http
POST http://localhost:8003/payments
```

Nagłówek:

```http
x-internal-secret: zly-sekret
```

Oczekiwany wynik:

```http
403 Forbidden
```


Logi i metryki:
Azure App Service + Application Insights + Log Analytics Workspace
```

