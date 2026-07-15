"""Module contenant la classe Medecin."""

from database.db_manager import DatabaseManager
from models.employe import Employe


class Medecin(Employe):
    """Represente un medecin de la clinique."""

    def __init__(
        self,
        nom,
        age,
        telephone,
        matricule,
        salaire,
        specialite,
        medecin_id=None,
    ):
        super().__init__(nom, age, telephone, matricule, salaire)
        self.__id = medecin_id
        self.__specialite = None
        self.specialite = specialite

    @property
    def id(self):
        """int | None: Identifiant en base de donnees."""
        return self.__id

    @property
    def specialite(self):
        """str: Specialite medicale."""
        return self.__specialite

    @specialite.setter
    def specialite(self, valeur):
        valeur = str(valeur).strip()
        if len(valeur) < 2:
            raise ValueError("La specialite doit contenir au moins 2 caracteres.")
        self.__specialite = valeur

    def afficher_profil(self):
        """Retourne le profil specialise d'un medecin."""
        return (
            f"Medecin: Dr {self.nom}, {self.specialite}, "
            f"matricule {self.matricule}"
        )

    def sauvegarder(self):
        """Insere ou met a jour le medecin dans SQLite."""
        db = DatabaseManager()
        try:
            if self.id is None:
                cursor = db.execute(
                    """
                    INSERT INTO medecins
                    (nom, age, telephone, matricule, salaire, specialite)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (
                        self.nom,
                        self.age,
                        self.telephone,
                        self.matricule,
                        self.salaire,
                        self.specialite,
                    ),
                )
                self.__id = cursor.lastrowid
            else:
                db.execute(
                    """
                    UPDATE medecins
                    SET nom = ?, age = ?, telephone = ?, matricule = ?,
                        salaire = ?, specialite = ?
                    WHERE id = ?
                    """,
                    (
                        self.nom,
                        self.age,
                        self.telephone,
                        self.matricule,
                        self.salaire,
                        self.specialite,
                        self.id,
                    ),
                )
        except Exception:
            db.rollback()
            raise
        else:
            db.commit()
        finally:
            db.close_cursor()

