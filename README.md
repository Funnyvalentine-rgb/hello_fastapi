# API Clients et Commandes (FastAPI)

CRUD des clients et de leurs commandes avec FastAPI, SQLAlchemy, PostgreSQL et documentation OpenAPI.

## Prérequis

- Python 3.12
- PostgreSQL, avec une base nommée `fastapi_db`

## Installation (PowerShell)

    python -m venv env
    .\env\Scripts\activate
    pip install -r requirements.txt

## Configuration

Copie `.env.example` en `.env`, puis remplace le mot de passe dans `DATABASE_URL`
(caractères spéciaux à encoder : `@` devient `%40`, `#` devient `%23`).

## Lancement

    uvicorn main:app --reload

## Documentation

- Swagger UI : http://127.0.0.1:8000/docs
- Spécification OpenAPI : http://127.0.0.1:8000/openapi.json
