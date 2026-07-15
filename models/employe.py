"""Module contenant la classe Employe."""

from models.personne import Personne


class Employe(Personne):
    """Represente un employe de la clinique.

    Args:
        nom (str): Nom complet.
        age (int): Age.
        telephone (str): Telephone.
        matricule (str): Identifiant professionnel.
        salaire (float): Salaire de l'employe.
    """

    def __init__(self, nom, age, telephone, matricule, salaire):
        super().__init__(nom, age, telephone)
        self.__matricule = None
        self.__salaire = None
        self.matricule = matricule
        self.salaire = salaire

    @property
    def matricule(self):
        """str: Matricule de l'employe."""
        return self.__matricule

    @matricule.setter
    def matricule(self, valeur):
        valeur = str(valeur).strip()
        if not valeur:
            raise ValueError("Le matricule est obligatoire.")
        self.__matricule = valeur

    @property
    def salaire(self):
        """float: Salaire positif ou nul."""
        return self.__salaire

    @salaire.setter
    def salaire(self, valeur):
        try:
            valeur = float(valeur)
        except (TypeError, ValueError) as exc:
            raise ValueError("Le salaire doit etre numerique.") from exc
        if valeur < 0:
            raise ValueError("Le salaire ne peut pas etre negatif.")
        self.__salaire = valeur

    def afficher_profil(self):
        """Retourne le profil specialise d'un employe."""
        return (
            f"Employe: {self.nom}, matricule {self.matricule}, "
            f"salaire {self.salaire:.2f}"
        )

    def sauvegarder(self):
        """Methode a redefinir par un employe concret."""
        raise NotImplementedError("Employe doit etre specialise avant sauvegarde.")

