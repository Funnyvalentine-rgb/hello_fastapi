import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Lit le fichier .env : DATABASE_URL devient disponible
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# L'engine gère lq connexion à PostgreSQL
engine = create_engine(DATABASE_URL)

# SessionLocal est une classe qui crée des sessions de base de données. Chaque fois que vous avez besoin d'interagir avec la base de données, vous pouvez créer une instance de SessionLocal pour gérer les transactions.
SessionLocal = sessionmaker(bind=engine, autoflush=False)

# Toutes les classes de tables héritent de Base
# (équivalent de @Entity dans Spring Boot : SQLAlchemy sait ainsi quelles tables créer)


class Base(DeclarativeBase):
    pass


# Fournit une session à chaque requête FastAPI. La session est fermée automatiquement après la requête.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
