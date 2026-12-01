from datetime import date
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints

# Type réutilisable : texte sans espaces autour, de 1 à 100 caractères
NomClient = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)
]


# Client


# Données REÇUES pour créer ou modifier un client
class ClientCreate(BaseModel):
    # Field(...)
    nom: NomClient = Field(description="Nom du client", examples=["Kossi Amavi"])


# Données RENVOYÉES pour un client
class ClientResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nom: str


# Commande


# Données REÇUES pour créer ou modifier une commande :
class CommandeCreate(BaseModel):
    date_commande: date = Field(
        description="Date de la commande (AAAA-MM-JJ)", examples=["2026-11-29"]
    )
    client_id: int = Field(description="Identifiant du client", examples=[1])


# Données RENVOYÉES pour une commande
class CommandeResponse(BaseModel):
    id: int
    date_commande: date
    client_id: int
    client_nom: str
