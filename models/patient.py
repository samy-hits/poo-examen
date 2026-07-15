"""Module contenant la classe Patient."""

from database.db_manager import DatabaseManager
from models.personne import Personne


class Patient(Personne):
    """Represente un patient de la clinique."""

    def __init__(self, nom, age, telephone, adresse, patient_id=None):
        super().__init__(nom, age, telephone)
        self.__id = patient_id
        self.__adresse = None
        self.adresse = adresse

    @property
    def id(self):
        """int | None: Identifiant en base de donnees."""
        return self.__id

    @property
    def adresse(self):
        """str: Adresse du patient."""
        return self.__adresse

    @adresse.setter
    def adresse(self, valeur):
        valeur = str(valeur).strip()
        if len(valeur) < 3:
            raise ValueError("L'adresse doit contenir au moins 3 caracteres.")
        self.__adresse = valeur

    def afficher_profil(self):
        """Retourne le profil specialise d'un patient."""
        return (
            f"Patient: {self.nom}, {self.age} ans, "
            f"telephone {self.telephone}, adresse {self.adresse}"
        )

    def sauvegarder(self):
        """Insere ou met a jour le patient dans SQLite."""
        db = DatabaseManager()
        try:
            if self.id is None:
                cursor = db.execute(
                    """
                    INSERT INTO patients (nom, age, telephone, adresse)
                    VALUES (?, ?, ?, ?)
                    """,
                    (self.nom, self.age, self.telephone, self.adresse),
                )
                self.__id = cursor.lastrowid
            else:
                db.execute(
                    """
                    UPDATE patients
                    SET nom = ?, age = ?, telephone = ?, adresse = ?
                    WHERE id = ?
                    """,
                    (self.nom, self.age, self.telephone, self.adresse, self.id),
                )
        except Exception:
            db.rollback()
            raise
        else:
            db.commit()
        finally:
            db.close_cursor()

