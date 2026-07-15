"""Fenetre de gestion des medecins."""

import tkinter as tk
from tkinter import messagebox, ttk

from database.db_manager import DatabaseManager
from factory.utilisateur_factory import UtilisateurFactory
from models.medecin import Medecin


class MedecinWindow:
    """Interface CRUD des medecins."""

    def __init__(self, root):
        self.root = root
        self.root.title("Gestion des medecins")
        self.root.geometry("1180x720")
        self.root.minsize(980, 580)
        self.root.resizable(True, True)
        self.__db = DatabaseManager()
        self.__selected_id = None
        self.__nom_var = tk.StringVar()
        self.__age_var = tk.StringVar()
        self.__telephone_var = tk.StringVar()
        self.__matricule_var = tk.StringVar()
        self.__salaire_var = tk.StringVar()
        self.__specialite_var = tk.StringVar()
        self.__build_ui()
        self.load_medecins()

    def __build_ui(self):
        form = tk.LabelFrame(self.root, text="Informations medecin", padx=12, pady=12)
        form.pack(fill="x", padx=12, pady=10)

        fields = [
            ("Nom", self.__nom_var, 22),
            ("Age", self.__age_var, 10),
            ("Telephone", self.__telephone_var, 18),
            ("Matricule", self.__matricule_var, 14),
            ("Salaire", self.__salaire_var, 12),
            ("Specialite", self.__specialite_var, 20),
        ]
        for index, (label, variable, width) in enumerate(fields):
            form.columnconfigure(index, weight=1)
            tk.Label(form, text=label).grid(row=0, column=index, sticky="w")
            tk.Entry(form, textvariable=variable, width=width).grid(
                row=1,
                column=index,
                padx=4,
                pady=5,
                sticky="ew",
            )

        actions = tk.Frame(self.root)
        actions.pack(fill="x", padx=12)

        tk.Button(actions, text="Ajouter medecin", command=self.add_medecin).pack(
            side="left",
            padx=4,
        )
        tk.Button(actions, text="Modifier medecin", command=self.update_medecin).pack(
            side="left",
            padx=4,
        )
        tk.Button(actions, text="Supprimer medecin", command=self.delete_medecin).pack(
            side="left",
            padx=4,
        )
        tk.Button(actions, text="Afficher liste medecins", command=self.load_medecins).pack(
            side="left",
            padx=4,
        )
        tk.Button(actions, text="Nouveau", command=self.clear_form).pack(
            side="left",
            padx=4,
        )

        columns = (
            "id",
            "nom",
            "age",
            "telephone",
            "matricule",
            "salaire",
            "specialite",
        )
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings")
        for column in columns:
            self.tree.heading(column, text=column.capitalize())
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("age", width=60, anchor="center")
        self.tree.column("salaire", width=90, anchor="e")
        self.tree.pack(expand=True, fill="both", padx=12, pady=12)
        self.tree.bind("<<TreeviewSelect>>", self.__on_select)

    def add_medecin(self):
        """Ajoute un medecin."""
        try:
            medecin = UtilisateurFactory.creer_utilisateur(
                "medecin",
                nom=self.__nom_var.get(),
                age=self.__age_var.get(),
                telephone=self.__telephone_var.get(),
                matricule=self.__matricule_var.get(),
                salaire=self.__salaire_var.get(),
                specialite=self.__specialite_var.get(),
            )
            medecin.sauvegarder()
        except Exception as exc:
            messagebox.showerror("Erreur", str(exc))
        else:
            messagebox.showinfo("Succes", "Medecin ajoute avec succes.")
            self.clear_form()
            self.load_medecins()
        finally:
            self.root.focus_set()

    def update_medecin(self):
        """Modifie le medecin selectionne."""
        if self.__selected_id is None:
            messagebox.showwarning("Selection", "Veuillez selectionner un medecin.")
            return

        try:
            medecin = Medecin(
                nom=self.__nom_var.get(),
                age=self.__age_var.get(),
                telephone=self.__telephone_var.get(),
                matricule=self.__matricule_var.get(),
                salaire=self.__salaire_var.get(),
                specialite=self.__specialite_var.get(),
                medecin_id=self.__selected_id,
            )
            medecin.sauvegarder()
        except Exception as exc:
            messagebox.showerror("Erreur", str(exc))
        else:
            messagebox.showinfo("Succes", "Medecin modifie avec succes.")
            self.clear_form()
            self.load_medecins()
        finally:
            self.root.focus_set()

    def delete_medecin(self):
        """Supprime le medecin selectionne."""
        if self.__selected_id is None:
            messagebox.showwarning("Selection", "Veuillez selectionner un medecin.")
            return

        if not messagebox.askyesno("Confirmation", "Supprimer ce medecin ?"):
            return

        try:
            self.__db.delete_medecin(self.__selected_id)
        except Exception as exc:
            messagebox.showerror("Erreur", str(exc))
        else:
            messagebox.showinfo("Succes", "Medecin supprime avec succes.")
            self.clear_form()
            self.load_medecins()
        finally:
            self.root.focus_set()

    def load_medecins(self):
        """Charge les medecins dans le Treeview."""
        for item in self.tree.get_children():
            self.tree.delete(item)

        rows = self.__db.fetch_all(
            """
            SELECT id, nom, age, telephone, matricule, salaire, specialite
            FROM medecins
            ORDER BY id DESC
            """
        )
        for row in rows:
            self.tree.insert(
                "",
                "end",
                values=(
                    row["id"],
                    row["nom"],
                    row["age"],
                    row["telephone"],
                    row["matricule"],
                    f"{row['salaire']:.2f}",
                    row["specialite"],
                ),
            )
        self.__db.close_cursor()

    def clear_form(self):
        """Vide le formulaire medecin."""
        self.__selected_id = None
        for variable in (
            self.__nom_var,
            self.__age_var,
            self.__telephone_var,
            self.__matricule_var,
            self.__salaire_var,
            self.__specialite_var,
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
        self.__matricule_var.set(values[4])
        self.__salaire_var.set(values[5])
        self.__specialite_var.set(values[6])
