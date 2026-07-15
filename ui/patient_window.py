"""Fenetre de gestion des patients."""

import tkinter as tk
from tkinter import messagebox, ttk

from database.db_manager import DatabaseManager
from factory.utilisateur_factory import UtilisateurFactory
from models.patient import Patient


class PatientWindow:
    """Interface CRUD des patients."""

    def __init__(self, root):
        self.root = root
        self.root.title("Gestion des patients")
        self.root.geometry("1100x700")
        self.root.minsize(900, 560)
        self.root.resizable(True, True)
        self.__db = DatabaseManager()
        self.__selected_id = None
        self.__nom_var = tk.StringVar()
        self.__age_var = tk.StringVar()
        self.__telephone_var = tk.StringVar()
        self.__adresse_var = tk.StringVar()
        self.__build_ui()
        self.load_patients()

    def __build_ui(self):
        form = tk.LabelFrame(self.root, text="Informations patient", padx=12, pady=12)
        form.pack(fill="x", padx=12, pady=10)

        labels = ["Nom", "Age", "Telephone", "Adresse"]
        variables = [
            self.__nom_var,
            self.__age_var,
            self.__telephone_var,
            self.__adresse_var,
        ]

        for index, (label, variable) in enumerate(zip(labels, variables)):
            form.columnconfigure(index, weight=1)
            tk.Label(form, text=label).grid(row=0, column=index, sticky="w")
            tk.Entry(form, textvariable=variable, width=24).grid(
                row=1,
                column=index,
                padx=5,
                pady=5,
                sticky="ew",
            )

        actions = tk.Frame(self.root)
        actions.pack(fill="x", padx=12)

        tk.Button(actions, text="Ajouter patient", command=self.add_patient).pack(
            side="left",
            padx=4,
        )
        tk.Button(actions, text="Modifier patient", command=self.update_patient).pack(
            side="left",
            padx=4,
        )
        tk.Button(actions, text="Supprimer patient", command=self.delete_patient).pack(
            side="left",
            padx=4,
        )
        tk.Button(actions, text="Afficher liste patients", command=self.load_patients).pack(
            side="left",
            padx=4,
        )
        tk.Button(actions, text="Nouveau", command=self.clear_form).pack(
            side="left",
            padx=4,
        )

        columns = ("id", "nom", "age", "telephone", "adresse")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("nom", text="Nom")
        self.tree.heading("age", text="Age")
        self.tree.heading("telephone", text="Telephone")
        self.tree.heading("adresse", text="Adresse")
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("age", width=70, anchor="center")
        self.tree.pack(expand=True, fill="both", padx=12, pady=12)
        self.tree.bind("<<TreeviewSelect>>", self.__on_select)

    def add_patient(self):
        """Ajoute un patient en base de donnees."""
        try:
            patient = UtilisateurFactory.creer_utilisateur(
                "patient",
                nom=self.__nom_var.get(),
                age=self.__age_var.get(),
                telephone=self.__telephone_var.get(),
                adresse=self.__adresse_var.get(),
            )
            patient.sauvegarder()
        except Exception as exc:
            messagebox.showerror("Erreur", str(exc))
        else:
            messagebox.showinfo("Succes", "Patient ajoute avec succes.")
            self.clear_form()
            self.load_patients()
        finally:
            self.root.focus_set()

    def update_patient(self):
        """Modifie le patient selectionne."""
        if self.__selected_id is None:
            messagebox.showwarning("Selection", "Veuillez selectionner un patient.")
            return

        try:
            patient = Patient(
                nom=self.__nom_var.get(),
                age=self.__age_var.get(),
                telephone=self.__telephone_var.get(),
                adresse=self.__adresse_var.get(),
                patient_id=self.__selected_id,
            )
            patient.sauvegarder()
        except Exception as exc:
            messagebox.showerror("Erreur", str(exc))
        else:
            messagebox.showinfo("Succes", "Patient modifie avec succes.")
            self.clear_form()
            self.load_patients()
        finally:
            self.root.focus_set()

    def delete_patient(self):
        """Supprime le patient selectionne."""
        if self.__selected_id is None:
            messagebox.showwarning("Selection", "Veuillez selectionner un patient.")
            return

        if not messagebox.askyesno("Confirmation", "Supprimer ce patient ?"):
            return

        try:
            self.__db.delete_patient(self.__selected_id)
        except Exception as exc:
            messagebox.showerror("Erreur", str(exc))
        else:
            messagebox.showinfo("Succes", "Patient supprime avec succes.")
            self.clear_form()
            self.load_patients()
        finally:
            self.root.focus_set()

    def load_patients(self):
        """Charge les patients dans le Treeview."""
        for item in self.tree.get_children():
            self.tree.delete(item)

        rows = self.__db.fetch_all(
            "SELECT id, nom, age, telephone, adresse FROM patients ORDER BY id DESC"
        )
        for row in rows:
            self.tree.insert(
                "",
                "end",
                values=(row["id"], row["nom"], row["age"], row["telephone"], row["adresse"]),
            )
        self.__db.close_cursor()

    def clear_form(self):
        """Vide le formulaire."""
        self.__selected_id = None
        for variable in (
            self.__nom_var,
            self.__age_var,
            self.__telephone_var,
            self.__adresse_var,
        ):
            variable.set("")

    def __on_select(self, _event):
        selected = self.tree.selection()
        if not selected:
            return

        values = self.tree.item(selected[0], "values")
        self.__selected_id = int(values[0])
        self.__nom_var.set(values[1])
        self.__age_var.set(values[2])
        self.__telephone_var.set(values[3])
        self.__adresse_var.set(values[4])
