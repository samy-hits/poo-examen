"""Fenetre du tableau de bord."""

import tkinter as tk

from ui.patient_window import PatientWindow
from ui.medecin_window import MedecinWindow
from ui.rendezvous_window import RendezVousWindow


class DashboardWindow:
    """Tableau de bord principal de l'application."""

    def __init__(self, root):
        self.root = root
        self.root.title("Tableau de bord - Clinique Medicale")
        self.root.geometry("720x520")
        self.root.minsize(560, 420)
        self.root.resizable(True, True)
        self.__build_ui()

    def __build_ui(self):
        frame = tk.Frame(self.root, padx=35, pady=30)
        frame.pack(expand=True, fill="both")

        tk.Label(
            frame,
            text="Tableau de bord",
            font=("Arial", 18, "bold"),
        ).pack(pady=(0, 25))

        tk.Button(
            frame,
            text="Gestion patients",
            command=self.__open_patients,
            height=2,
            width=28,
        ).pack(pady=8)

        tk.Button(
            frame,
            text="Gestion medecins",
            command=self.__open_medecins,
            height=2,
            width=28,
        ).pack(pady=8)

        tk.Button(
            frame,
            text="Gestion rendez-vous",
            command=self.__open_rendez_vous,
            height=2,
            width=28,
        ).pack(pady=8)

        tk.Button(
            frame,
            text="Quitter",
            command=self.root.destroy,
            height=2,
            width=28,
        ).pack(pady=8)

    def __open_patients(self):
        window = tk.Toplevel(self.root)
        PatientWindow(window)

    def __open_medecins(self):
        window = tk.Toplevel(self.root)
        MedecinWindow(window)

    def __open_rendez_vous(self):
        window = tk.Toplevel(self.root)
        RendezVousWindow(window)
