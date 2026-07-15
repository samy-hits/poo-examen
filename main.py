"""Point d'entree du systeme de gestion de clinique medicale."""

import tkinter as tk

from database.db_manager import DatabaseManager
from factory.utilisateur_factory import UtilisateurFactory
from ui.login_window import LoginWindow


def exemple_polymorphisme():
    """Demontre le polymorphisme avec afficher_profil()."""
    utilisateurs = [
        UtilisateurFactory.creer_utilisateur(
            "patient",
            nom="Jean Kabeya",
            age=30,
            telephone="+243820000000",
            adresse="Kinshasa",
        ),
        UtilisateurFactory.creer_utilisateur(
            "medecin",
            nom="Aline Tshibola",
            age=41,
            telephone="+243830000000",
            matricule="DEMO001",
            salaire=2200,
            specialite="Neurologie",
        ),
    ]

    profils = []
    for utilisateur in utilisateurs:
        profils.append(utilisateur.afficher_profil())
    return profils


def main():
    """Lance l'application desktop."""
    # Force la creation de la base avant l'ouverture de l'interface.
    DatabaseManager()

    # Exemple explicite de polymorphisme demande dans l'enonce.
    for profil in exemple_polymorphisme():
        print(profil)

    root = tk.Tk()
    LoginWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
