# Shopping Items API (FastAPI + PyMongo)


## Setup rápido


1. Copie `.env.example` para `.env` se quiser personalizar.
2. Build e execute com Docker Compose:


```bash
docker compose up --build

API disponível em http://localhost:8000

Docs automáticos:

OpenAPI/Swagger: http://localhost:8000/docs

ReDoc: http://localhost:8000/redoc

POST /items/ — cria item

GET /items/ — lista todos

GET /items/{id} — pega um item

PUT /items/{id} — atualiza um item

DELETE /items/{id} — deleta um item