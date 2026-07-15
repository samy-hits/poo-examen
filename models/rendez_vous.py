"""Module contenant la classe RendezVous."""

from datetime import datetime

from database.db_manager import DatabaseManager
from exceptions.custom_exceptions import RendezVousError

DATE_FORMAT = "%Y-%m-%d %H:%M"


class RendezVous:
    """Represente un rendez-vous medical."""

    def __init__(self, patient_id, medecin_id, date_heure, motif, rendez_vous_id=None):
        self.__id = rendez_vous_id
        self.__patient_id = None
        self.__medecin_id = None
        self.__date_heure = None
        self.__motif = None
        self.patient_id = patient_id
        self.medecin_id = medecin_id
        self.date_heure = date_heure
        self.motif = motif

    @property
    def id(self):
        """int | None: Identifiant en base de donnees."""
        return self.__id

    @property
    def patient_id(self):
        """int: Identifiant du patient."""
        return self.__patient_id

    @patient_id.setter
    def patient_id(self, valeur):
        self.__patient_id = self.__validate_positive_id(valeur, "patient")

    @property
    def medecin_id(self):
        """int: Identifiant du medecin."""
        return self.__medecin_id

    @medecin_id.setter
    def medecin_id(self, valeur):
        self.__medecin_id = self.__validate_positive_id(valeur, "medecin")

    @property
    def date_heure(self):
        """str: Date au format AAAA-MM-JJ HH:MM."""
        return self.__date_heure

    @date_heure.setter
    def date_heure(self, valeur):
        valeur = str(valeur).strip()
        try:
            datetime.strptime(valeur, DATE_FORMAT)
        except ValueError as exc:
            raise RendezVousError(
                "La date doit respecter le format AAAA-MM-JJ HH:MM."
            ) from exc
        self.__date_heure = valeur

    @property
    def motif(self):
        """str: Motif du rendez-vous."""
        return self.__motif

    @motif.setter
    def motif(self, valeur):
        valeur = str(valeur).strip()
        if len(valeur) < 3:
            raise RendezVousError("Le motif doit contenir au moins 3 caracteres.")
        self.__motif = valeur

    @staticmethod
    def __validate_positive_id(valeur, label):
        try:
            valeur = int(valeur)
        except (TypeError, ValueError) as exc:
            raise RendezVousError(f"L'identifiant {label} doit etre entier.") from exc
        if valeur <= 0:
            raise RendezVousError(f"L'identifiant {label} doit etre positif.")
        return valeur

    def afficher_profil(self):
        """Retourne une description du rendez-vous."""
        return (
            f"Rendez-vous: patient #{self.patient_id}, medecin #{self.medecin_id}, "
            f"{self.date_heure}, motif: {self.motif}"
        )

    def sauvegarder(self):
        """Insere ou met a jour le rendez-vous dans SQLite."""
        db = DatabaseManager()
        try:
            if self.id is None:
                cursor = db.execute(
                    """
                    INSERT INTO rendez_vous
                    (patient_id, medecin_id, date_heure, motif)
                    VALUES (?, ?, ?, ?)
                    """,
                    (self.patient_id, self.medecin_id, self.date_heure, self.motif),
                )
                self.__id = cursor.lastrowid
            else:
                db.execute(
                    """
                    UPDATE rendez_vous
                    SET patient_id = ?, medecin_id = ?, date_heure = ?, motif = ?
                    WHERE id = ?
                    """,
                    (
                        self.patient_id,
                        self.medecin_id,
                        self.date_heure,
                        self.motif,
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

