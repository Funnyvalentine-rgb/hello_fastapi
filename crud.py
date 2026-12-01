import models
import schemas
from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

# "db: Session"

# CLIENTS


# Retrouve un client ou lève une erreur 404
def get_client_or_404(db: Session, client_id: int) -> models.Client:
    client = db.get(models.Client, client_id)
    if client is None:
        raise HTTPException(status_code=404, detail=f"Client introuvable : {client_id}")
    return client


# CREATE
def create_client(db: Session, data: schemas.ClientCreate) -> models.Client:
    client = models.Client(nom=data.nom)
    db.add(client)  # prépare l'insertion
    db.commit()  # valide : l'INSERT est envoyé à PostgreSQL
    db.refresh(client)  # recharge l'objet pour récupérer l'id généré
    return client


# READ (tous)
def list_clients(db: Session) -> list[models.Client]:
    return list(db.scalars(select(models.Client)).all())


# UPDATE : on retrouve le client, on change ses champs, on valide
def update_client(
    db: Session, client_id: int, data: schemas.ClientCreate
) -> models.Client:
    client = get_client_or_404(db, client_id)
    client.nom = data.nom
    db.commit()
    db.refresh(client)
    return client


# DELETE : refusé (409) si le client a encore des commandes
def delete_client(db: Session, client_id: int) -> None:
    client = get_client_or_404(db, client_id)
    a_des_commandes = db.scalar(
        select(models.Commande.id)
        .where(models.Commande.client_id == client_id)
        .limit(1)
    )
    if a_des_commandes is not None:
        raise HTTPException(
            status_code=409,
            detail=f"Impossible de supprimer le client {client_id} : il a encore des commandes",
        )
    db.delete(client)
    db.commit()


# COMMANDES


def get_commande_or_404(db: Session, commande_id: int) -> models.Commande:
    commande = db.get(models.Commande, commande_id)
    if commande is None:
        raise HTTPException(
            status_code=404, detail=f"Commande introuvable : {commande_id}"
        )
    return commande


# Conversion objet SQLAlchemy
def to_commande_response(commande: models.Commande) -> schemas.CommandeResponse:
    return schemas.CommandeResponse(
        id=commande.id,
        date_commande=commande.date_commande,
        client_id=commande.client_id,
        client_nom=commande.client.nom,
    )


# CREATE : on vérifie d'abord que le client existe (404 sinon)
def create_commande(
    db: Session, data: schemas.CommandeCreate
) -> schemas.CommandeResponse:
    client = get_client_or_404(db, data.client_id)
    commande = models.Commande(date_commande=data.date_commande, client=client)
    db.add(commande)
    db.commit()
    db.refresh(commande)
    return to_commande_response(commande)


# READ (toutes)
def list_commandes(db: Session) -> list[schemas.CommandeResponse]:
    commandes = db.scalars(select(models.Commande)).all()
    return [to_commande_response(c) for c in commandes]


# READ (une seule)
def get_commande(db: Session, commande_id: int) -> schemas.CommandeResponse:
    return to_commande_response(get_commande_or_404(db, commande_id))


# READ
def list_commandes_by_client(
    db: Session, client_id: int
) -> list[schemas.CommandeResponse]:
    get_client_or_404(db, client_id)  # 404 si le client n'existe pas
    commandes = db.scalars(
        select(models.Commande).where(models.Commande.client_id == client_id)
    ).all()
    return [to_commande_response(c) for c in commandes]


# UPDATE
def update_commande(
    db: Session, commande_id: int, data: schemas.CommandeCreate
) -> schemas.CommandeResponse:
    commande = get_commande_or_404(db, commande_id)
    commande.date_commande = data.date_commande
    commande.client = get_client_or_404(db, data.client_id)
    db.commit()
    db.refresh(commande)
    return to_commande_response(commande)


# DELETE
def delete_commande(db: Session, commande_id: int) -> None:
    db.delete(get_commande_or_404(db, commande_id))
    db.commit()
