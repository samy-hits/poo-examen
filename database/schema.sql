-- Script SQL du systeme de gestion de clinique medicale.
-- La base clinique.db est creee automatiquement par DatabaseManager.

PRAGMA foreign_keys = ON;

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
    FOREIGN KEY (patient_id) REFERENCES patients (id) ON DELETE CASCADE,
    FOREIGN KEY (medecin_id) REFERENCES medecins (id) ON DELETE CASCADE
);

-- INSERT
INSERT INTO patients (nom, age, telephone, adresse)
VALUES ('Jean Kabeya', 30, '+243820000000', 'Kinshasa');

INSERT INTO medecins (nom, age, telephone, matricule, salaire, specialite)
VALUES ('Aline Tshibola', 41, '+243830000000', 'MED999', 2200, 'Neurologie');

INSERT INTO rendez_vous (patient_id, medecin_id, date_heure, motif)
VALUES (1, 1, '2026-07-15 09:30', 'Consultation generale');

-- SELECT
SELECT id, nom, age, telephone, adresse FROM patients;
SELECT id, nom, age, telephone, matricule, salaire, specialite FROM medecins;
SELECT rv.id, p.nom AS patient, m.nom AS medecin, rv.date_heure, rv.motif
FROM rendez_vous rv
INNER JOIN patients p ON p.id = rv.patient_id
INNER JOIN medecins m ON m.id = rv.medecin_id;

-- UPDATE
UPDATE patients
SET nom = 'Jean Kabeya Mbuyi', age = 31, telephone = '+243820000001',
    adresse = 'Gombe'
WHERE id = 1;

UPDATE medecins
SET specialite = 'Neurochirurgie', salaire = 2600
WHERE id = 1;

UPDATE rendez_vous
SET date_heure = '2026-07-15 10:00', motif = 'Controle medical'
WHERE id = 1;

-- DELETE
DELETE FROM rendez_vous WHERE id = 1;
DELETE FROM patients WHERE id = 1;
DELETE FROM medecins WHERE id = 1;

