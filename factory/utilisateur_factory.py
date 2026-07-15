"""Factory de creation des utilisateurs."""

from models.medecin import Medecin
from models.patient import Patient


class UtilisateurFactory:
    """Cree des objets utilisateur selon le type demande."""

    @staticmethod
    def creer_utilisateur(type_utilisateur, **kwargs):
        """Cree un Patient ou un Medecin.

        Args:
            type_utilisateur (str): Type souhaite: ``patient`` ou ``medecin``.
            **kwargs: Donnees necessaires au constructeur.

        Returns:
            Patient | Medecin: Instance creee.

        Raises:
            ValueError: Si le type est inconnu.
        """
        type_utilisateur = type_utilisateur.lower().strip()
        if type_utilisateur == "patient":
            return Patient(**kwargs)
        if type_utilisateur == "medecin":
            return Medecin(**kwargs)
        raise ValueError(f"Type utilisateur inconnu: {type_utilisateur}")

