from typing import Annotated

import crud
import schemas
from database import get_db
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

router = APIRouter(prefix="/commandes", tags=["Commandes"])


@router.post(
    "",
    response_model=schemas.CommandeResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Créer une commande pour un client",
    responses={
        404: {"description": "Client introuvable"},
        422: {"description": "Données invalides"},
    },
)
def create_commande(data: schemas.CommandeCreate, db: Session = Depends(get_db)):  # noqa: B008
    """Crée une commande rattachée à un client existant."""
    return crud.create_commande(db, data)


@router.get(
    "",
    response_model=list[schemas.CommandeResponse],
    summary="Lister toutes les commandes",
)
def list_commandes(db: Annotated[Session, Depends(get_db)]):
    """Renvoie la liste de toutes les commandes."""
    return crud.list_commandes(db)


@router.get(
    "/{commande_id}",
    response_model=schemas.CommandeResponse,
    summary="Consulter une commande par son identifiant",
    responses={404: {"description": "Commande introuvable"}},
)
def get_commande(commande_id: int, db: Session = Depends(get_db)):  # noqa: B008
    """Renvoie une commande à partir de son identifiant."""
    return crud.get_commande(db, commande_id)


@router.put(
    "/{commande_id}",
    response_model=schemas.CommandeResponse,
    summary="Modifier une commande",
    responses={
        404: {"description": "Commande ou client introuvable"},
        422: {"description": "Données invalides"},
    },
)
def update_commande(
    commande_id: int,
    data: schemas.CommandeCreate,
    db: Session = Depends(get_db),  # noqa: B008
):
    """Modifie la date et le client d'une commande."""
    return crud.update_commande(db, commande_id, data)


@router.delete(
    "/{commande_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Supprimer une commande",
    responses={404: {"description": "Commande introuvable"}},
)
def delete_commande(commande_id: int, db: Session = Depends(get_db)):  # noqa: B008
    """Supprime une commande."""
    crud.delete_commande(db, commande_id)
