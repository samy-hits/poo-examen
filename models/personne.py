"""Module contenant la classe Personne."""

from exceptions.custom_exceptions import AgeInvalideError, NomInvalideError
from models.utilisateur import Utilisateur


class Personne(Utilisateur):
    """Represente une personne dans la clinique.

    Args:
        nom (str): Nom complet de la personne.
        age (int): Age de la personne.
        telephone (str): Numero de telephone.

    Attributes:
        __nom (str): Nom encapsule.
        __age (int): Age encapsule.
        __telephone (str): Telephone encapsule.
    """

    def __init__(self, nom, age, telephone):
        self.__nom = None
        self.__age = None
        self.__telephone = None
        self.nom = nom
        self.age = age
        self.telephone = telephone

    @property
    def nom(self):
        """str: Nom complet valide."""
        return self.__nom

    @nom.setter
    def nom(self, valeur):
        if not isinstance(valeur, str) or len(valeur.strip()) < 2:
            raise NomInvalideError("Le nom doit contenir au moins 2 caracteres.")
        self.__nom = valeur.strip()

    @property
    def age(self):
        """int: Age compris entre 0 et 130."""
        return self.__age

    @age.setter
    def age(self, valeur):
        try:
            valeur = int(valeur)
        except (TypeError, ValueError) as exc:
            raise AgeInvalideError("L'age doit etre un entier.") from exc

        if valeur < 0 or valeur > 130:
            raise AgeInvalideError("L'age doit etre compris entre 0 et 130.")
        self.__age = valeur

    @property
    def telephone(self):
        """str: Numero de telephone."""
        return self.__telephone

    @telephone.setter
    def telephone(self, valeur):
        valeur = str(valeur).strip()
        if len(valeur) < 6:
            raise ValueError("Le telephone doit contenir au moins 6 caracteres.")
        self.__telephone = valeur

    def afficher_profil(self):
        """Retourne le profil de base de la personne."""
        return f"Personne: {self.nom}, {self.age} ans, tel: {self.telephone}"

    def sauvegarder(self):
        """Methode a redefinir dans les classes concretes."""
        raise NotImplementedError("Personne ne peut pas etre sauvegardee seule.")

