"""Gestion centralisee de la base SQLite avec le pattern Singleton."""

import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATABASE_NAME = BASE_DIR / "clinique.db"


class DatabaseManager:
    """Singleton responsable de la connexion SQLite.

    Une seule instance et une seule connexion sont partagees pendant
    l'execution de l'application.
    """

    __instance = None
    __connection = None
    __cursor = None

    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super(DatabaseManager, cls).__new__(cls)
            cls.__connection = sqlite3.connect(DATABASE_NAME)
            cls.__connection.row_factory = sqlite3.Row
            cls.__instance.create_tables()
            cls.__instance.seed_default_medecins()
        return cls.__instance

    @property
    def connection(self):
        """sqlite3.Connection: Connexion SQLite partagee."""
        return self.__connection

    def execute(self, query, params=()):
        """Execute une requete SQL parametree.

        Args:
            query (str): Requete SQL.
            params (tuple): Parametres de la requete.

        Returns:
            sqlite3.Cursor: Curseur utilise.
        """
        self.__cursor = self.connection.cursor()
        self.__cursor.execute(query, params)
        return self.__cursor

    def fetch_all(self, query, params=()):
        """Retourne toutes les lignes d'une requete SELECT."""
        cursor = self.execute(query, params)
        return cursor.fetchall()

    def fetch_one(self, query, params=()):
        """Retourne une seule ligne d'une requete SELECT."""
        cursor = self.execute(query, params)
        return cursor.fetchone()

    def commit(self):
        """Valide la transaction courante."""
        self.connection.commit()

    def rollback(self):
        """Annule la transaction courante."""
        self.connection.rollback()

    def close_cursor(self):
        """Ferme le dernier curseur utilise si necessaire."""
        if self.__cursor is not None:
            self.__cursor.close()
            self.__cursor = None

    def close_connection(self):
        """Ferme la connexion SQLite partagee."""
        if self.__connection is not None:
            self.__connection.close()
            DatabaseManager.__connection = None
            DatabaseManager.__instance = None

    def create_tables(self):
        """Cree automatiquement les tables de l'application."""
        script = """
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            age INTEGER NOT NULL,
            telephone TEXT NOT NULL,
            adresse TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS medecins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            age INTEGER NOT NULL,
            telephone TEXT NOT NULL,
            matricule TEXT NOT NULL UNIQUE,
            salaire REAL NOT NULL,
            specialite TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS rendez_vous (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER NOT NULL,
            medecin_id INTEGER NOT NULL,
            date_heure TEXT NOT NULL,
            motif TEXT NOT NULL,
            FOREIGN KEY (patient_id) REFERENCES patients (id)
                ON DELETE CASCADE,
            FOREIGN KEY (medecin_id) REFERENCES medecins (id)
                ON DELETE CASCADE
        );
        """
        self.connection.executescript(script)
        self.commit()

    def seed_default_medecins(self):
        """Ajoute quelques medecins de demonstration si la table est vide."""
        total = self.fetch_one("SELECT COUNT(*) AS total FROM medecins")["total"]
        if total > 0:
            return

        medecins = [
            ("Grace Mbala", 45, "+243810000001", "MED001", 2500, "Cardiologie"),
            ("Patrick Ilunga", 39, "+243810000002", "MED002", 2300, "Pediatrie"),
            ("Sarah Kanku", 42, "+243810000003", "MED003", 2400, "Dermatologie"),
        ]
        for medecin in medecins:
            self.execute(
                """
                INSERT INTO medecins
                (nom, age, telephone, matricule, salaire, specialite)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                medecin,
            )
        self.commit()
        self.close_cursor()

    def delete_patient(self, patient_id):
        """Supprime un patient par son identifiant."""
        self.execute("DELETE FROM patients WHERE id = ?", (patient_id,))
        self.commit()
        self.close_cursor()

    def delete_medecin(self, medecin_id):
        """Supprime un medecin par son identifiant."""
        self.execute("DELETE FROM medecins WHERE id = ?", (medecin_id,))
        self.commit()
        self.close_cursor()

    def delete_rendez_vous(self, rendez_vous_id):
        """Supprime un rendez-vous par son identifiant."""
        self.execute("DELETE FROM rendez_vous WHERE id = ?", (rendez_vous_id,))
        self.commit()
        self.close_cursor()
