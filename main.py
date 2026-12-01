import models  # noqa: F401  (enregistre les tables auprès de Base)
from database import Base, engine
from fastapi import FastAPI
from routers import clients, commandes
from sqlalchemy import text

# Crée les tables manquantes dans PostgreSQL au démarrage
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Clients et Commandes",
    description="CRUD des clients et de leurs commandes (FastAPI, PostgreSQL)",
    version="1.0.0",
)

# include_router : ajoute les routes de chaque fichier à l'application
app.include_router(clients.router)
app.include_router(commandes.router)


@app.get("/hello", tags=["Divers"], summary="Hello World")
def hello():
    return {"message": "Hello World de FastAPI !"}


@app.get("/db-check", tags=["Divers"], summary="Vérifier la connexion PostgreSQL")
def db_check():
    with engine.connect() as connection:
        version = connection.execute(text("SELECT version()")).scalar()
        # current_database() : nom de la base à laquelle ce serveur est réellement connecté
        base = connection.execute(text("SELECT current_database()")).scalar()
    return {"postgresql": "OK", "base": base, "version": version}
