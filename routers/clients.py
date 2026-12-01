import crud
import schemas
from database import get_db
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

# prefix : toutes les routes commencent par /clients
# tags : regroupe ces routes sous "Clients" dans /docs
router = APIRouter(prefix="/clients", tags=["Clients"])
DB_DEPENDENCY = Depends(get_db)


@router.post(
    "",
    response_model=schemas.ClientResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Créer un client",
    responses={422: {"description": "Données invalides"}},
)
def create_client(data: schemas.ClientCreate, db: Session = DB_DEPENDENCY):
    """Crée un nouveau client à partir de son nom."""
    return crud.create_client(db, data)


@router.get(
    "",
    response_model=list[schemas.ClientResponse],
    summary="Lister tous les clients",
)
def list_clients(db: Session = DB_DEPENDENCY):
    """Renvoie la liste de tous les clients."""
    return crud.list_clients(db)


@router.get(
    "/{client_id}",
    response_model=schemas.ClientResponse,
    summary="Consulter un client par son identifiant",
    responses={404: {"description": "Client introuvable"}},
)
def get_client(client_id: int, db: Session = DB_DEPENDENCY):
    """Renvoie un client à partir de son identifiant."""
    return crud.get_client_or_404(db, client_id)


@router.put(
    "/{client_id}",
    response_model=schemas.ClientResponse,
    summary="Modifier un client",
    responses={
        404: {"description": "Client introuvable"},
        422: {"description": "Données invalides"},
    },
)
def update_client(
    client_id: int, data: schemas.ClientCreate, db: Session = DB_DEPENDENCY
):
    """Modifie le nom d'un client existant."""
    return crud.update_client(db, client_id, data)


# 204 : succès sans contenu à renvoyer
@router.delete(
    "/{client_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Supprimer un client",
    responses={
        404: {"description": "Client introuvable"},
        409: {"description": "Le client a encore des commandes"},
    },
)
def delete_client(client_id: int, db: Session = DB_DEPENDENCY):
    """Supprime un client. Refusé s'il a encore des commandes."""
    crud.delete_client(db, client_id)


@router.get(
    "/{client_id}/commandes",
    response_model=list[schemas.CommandeResponse],
    summary="Lister les commandes d'un client",
    responses={404: {"description": "Client introuvable"}},
)
def list_client_commandes(client_id: int, db: Session = DB_DEPENDENCY):
    """Renvoie toutes les commandes d'un client."""
    return crud.list_commandes_by_client(db, client_id)
