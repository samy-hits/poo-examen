"""Module contenant la classe abstraite Utilisateur."""

from abc import ABC, abstractmethod


class Utilisateur(ABC):
    """Classe abstraite racine pour tous les utilisateurs.

    Cette classe impose aux classes filles de definir l'affichage du profil
    et la sauvegarde en base de donnees.
    """

    @abstractmethod
    def afficher_profil(self):
        """Retourne une representation textuelle du profil."""

    @abstractmethod
    def sauvegarder(self):
        """Sauvegarde l'objet courant dans la base de donnees."""

