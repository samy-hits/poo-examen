"""Fenetre de gestion des rendez-vous."""

import tkinter as tk
from tkinter import messagebox, ttk

from database.db_manager import DatabaseManager
from models.rendez_vous import RendezVous


class RendezVousWindow:
    """Interface de gestion des rendez-vous."""

    def __init__(self, root):
        self.root = root
        self.root.title("Gestion des rendez-vous")
        self.root.geometry("1180x720")
        self.root.minsize(980, 580)
        self.root.resizable(True, True)
        self.__db = DatabaseManager()
        self.__patient_id_var = tk.StringVar()
        self.__medecin_id_var = tk.StringVar()
        self.__date_var = tk.StringVar()
        self.__motif_var = tk.StringVar()
        self.__build_ui()
        self.load_references()
        self.load_rendez_vous()

    def __build_ui(self):
        form = tk.LabelFrame(self.root, text="Nouveau rendez-vous", padx=12, pady=12)
        form.pack(fill="x", padx=12, pady=10)
        for index in range(4):
            form.columnconfigure(index, weight=1)

        tk.Label(form, text="Patient").grid(row=0, column=0, sticky="w")
        self.patient_combo = ttk.Combobox(
            form,
            textvariable=self.__patient_id_var,
            state="readonly",
            width=28,
        )
        self.patient_combo.grid(row=1, column=0, padx=5, pady=5)
        self.patient_combo.grid_configure(sticky="ew")

        tk.Label(form, text="Medecin").grid(row=0, column=1, sticky="w")
        self.medecin_combo = ttk.Combobox(
            form,
            textvariable=self.__medecin_id_var,
            state="readonly",
            width=28,
        )
        self.medecin_combo.grid(row=1, column=1, padx=5, pady=5)
        self.medecin_combo.grid_configure(sticky="ew")

        tk.Label(form, text="Date heure (AAAA-MM-JJ HH:MM)").grid(
            row=0,
            column=2,
            sticky="w",
        )
        tk.Entry(form, textvariable=self.__date_var, width=26).grid(
            row=1,
            column=2,
            padx=5,
            pady=5,
            sticky="ew",
        )

        tk.Label(form, text="Motif").grid(row=0, column=3, sticky="w")
        tk.Entry(form, textvariable=self.__motif_var, width=28).grid(
            row=1,
            column=3,
            padx=5,
            pady=5,
            sticky="ew",
        )

        actions = tk.Frame(self.root)
        actions.pack(fill="x", padx=12)
        tk.Button(actions, text="Ajouter rendez-vous", command=self.add_rendez_vous).pack(
            side="left",
            padx=4,
        )
        tk.Button(actions, text="Afficher rendez-vous", command=self.load_rendez_vous).pack(
            side="left",
            padx=4,
        )
        tk.Button(actions, text="Supprimer rendez-vous", command=self.delete_rendez_vous).pack(
            side="left",
            padx=4,
        )

        columns = ("id", "patient", "medecin", "date_heure", "motif")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("patient", text="Patient")
        self.tree.heading("medecin", text="Medecin")
        self.tree.heading("date_heure", text="Date et heure")
        self.tree.heading("motif", text="Motif")
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("date_heure", width=160)
        self.tree.pack(expand=True, fill="both", padx=12, pady=12)

    def load_references(self):
        """Charge les patients et medecins dans les listes deroulantes."""
        patients = self.__db.fetch_all("SELECT id, nom FROM patients ORDER BY nom")
        medecins = self.__db.fetch_all(
            "SELECT id, nom, specialite FROM medecins ORDER BY nom"
        )
        self.patient_combo["values"] = [
            f"{row['id']} - {row['nom']}" for row in patients
        ]
        self.medecin_combo["values"] = [
            f"{row['id']} - Dr {row['nom']} ({row['specialite']})"
            for row in medecins
        ]
        self.__db.close_cursor()

    def add_rendez_vous(self):
        """Ajoute un rendez-vous."""
        try:
            rendez_vous = RendezVous(
                patient_id=self.__extract_id(self.__patient_id_var.get(), "patient"),
                medecin_id=self.__extract_id(self.__medecin_id_var.get(), "medecin"),
                date_heure=self.__date_var.get(),
                motif=self.__motif_var.get(),
            )
            rendez_vous.sauvegarder()
        except Exception as exc:
            messagebox.showerror("Erreur", str(exc))
        else:
            messagebox.showinfo("Succes", "Rendez-vous ajoute avec succes.")
            self.__date_var.set("")
            self.__motif_var.set("")
            self.load_rendez_vous()
        finally:
            self.root.focus_set()

    def load_rendez_vous(self):
        """Affiche les rendez-vous enregistres."""
        self.load_references()
        for item in self.tree.get_children():
            self.tree.delete(item)

        rows = self.__db.fetch_all(
            """
            SELECT rv.id, p.nom AS patient, m.nom AS medecin,
                   rv.date_heure, rv.motif
            FROM rendez_vous rv
            INNER JOIN patients p ON p.id = rv.patient_id
            INNER JOIN medecins m ON m.id = rv.medecin_id
            ORDER BY rv.date_heure DESC
            """
        )
        for row in rows:
            self.tree.insert(
                "",
                "end",
                values=(
                    row["id"],
                    row["patient"],
                    f"Dr {row['medecin']}",
                    row["date_heure"],
                    row["motif"],
                ),
            )
        self.__db.close_cursor()

    def delete_rendez_vous(self):
        """Supprime le rendez-vous selectionne."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection", "Veuillez selectionner un rendez-vous.")
            return

        rendez_vous_id = int(self.tree.item(selected[0], "values")[0])
        if not messagebox.askyesno("Confirmation", "Supprimer ce rendez-vous ?"):
            return

        try:
            self.__db.delete_rendez_vous(rendez_vous_id)
        except Exception as exc:
            messagebox.showerror("Erreur", str(exc))
        else:
            messagebox.showinfo("Succes", "Rendez-vous supprime avec succes.")
            self.load_rendez_vous()
        finally:
            self.root.focus_set()

    @staticmethod
    def __extract_id(value, label):
        if not value:
            raise ValueError(f"Veuillez choisir un {label}.")
        return int(value.split(" - ")[0])
