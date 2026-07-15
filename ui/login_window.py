"""Fenetre de connexion de l'application."""

import tkinter as tk
from tkinter import messagebox

from ui.dashboard_window import DashboardWindow

DEFAULT_USERNAME = "admin"
DEFAULT_PASSWORD = "admin"


class LoginWindow:
    """Interface de connexion simple."""

    def __init__(self, root):
        self.root = root
        self.root.title("Connexion - Clinique Medicale")
        self.root.geometry("620x420")
        self.root.minsize(520, 340)
        self.root.resizable(True, True)
        self.__username_var = tk.StringVar()
        self.__password_var = tk.StringVar()
        self.__build_ui()

    def __build_ui(self):
        frame = tk.Frame(self.root, padx=30, pady=25)
        frame.pack(expand=True, fill="both")

        tk.Label(
            frame,
            text="Systeme de Gestion de Clinique Medicale",
            font=("Arial", 14, "bold"),
        ).pack(pady=(0, 20))

        tk.Label(frame, text="Nom d'utilisateur").pack(anchor="w")
        tk.Entry(frame, textvariable=self.__username_var).pack(fill="x", pady=5)

        tk.Label(frame, text="Mot de passe").pack(anchor="w", pady=(10, 0))
        tk.Entry(
            frame,
            textvariable=self.__password_var,
            show="*",
        ).pack(fill="x", pady=5)

        tk.Button(
            frame,
            text="Connexion",
            command=self.__login,
            width=18,
        ).pack(pady=20)

    def __login(self):
        username = self.__username_var.get().strip()
        password = self.__password_var.get().strip()

        try:
            if username != DEFAULT_USERNAME or password != DEFAULT_PASSWORD:
                raise PermissionError("Identifiants incorrects.")
        except PermissionError as exc:
            messagebox.showerror("Erreur de connexion", str(exc))
        else:
            self.root.destroy()
            dashboard_root = tk.Tk()
            DashboardWindow(dashboard_root)
            dashboard_root.mainloop()
        finally:
            self.__password_var.set("")
