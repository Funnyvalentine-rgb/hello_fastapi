from datetime import date

from database import Base
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship


class Client(Base):
    # Nom de la table dans PostgreSQL (équivalent de @Entity(name = "clients"))
    __tablename__ = "clients"

    # primary_key=True : clé primaire, auto-incrémentée par PostgreSQL (équivalent de @Id + IDENTITY)
    id: Mapped[int] = mapped_column(primary_key=True)

    # String(100) : taille max de 100 caractères. Colonne obligatoire par défaut,
    # car le type est "str" et non "str | None" (équivalent de nullable = false)
    nom: Mapped[str] = mapped_column(String(100))

    # Relation "un client a plusieurs commandes" (équivalent de @OneToMany(mappedBy = "client"))
    commandes: Mapped[list["Commande"]] = relationship(back_populates="client")


class Commande(Base):
    __tablename__ = "commandes"

    id: Mapped[int] = mapped_column(primary_key=True)

    # Le type "date" crée une colonne DATE, obligatoire (équivalent de LocalDate)
    date_commande: Mapped[date]

    # Clé étrangère vers clients.id (équivalent de @JoinColumn(name = "client_id"))
    client_id: Mapped[int] = mapped_column(ForeignKey("clients.id"))

    # Relation "une commande appartient à un client" (équivalent de @ManyToOne)
    client: Mapped["Client"] = relationship(back_populates="commandes")
