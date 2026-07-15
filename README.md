# Systeme de Gestion de Clinique Medicale

Application desktop Python/Tkinter permettant de gerer les patients, les medecins et les rendez-vous d'une clinique medicale. Les donnees sont sauvegardees dans une base SQLite locale nommee `clinique.db`.

## Fonctionnalites

- Connexion avec nom d'utilisateur et mot de passe.
- Tableau de bord principal.
- Gestion des patients: ajouter, modifier, supprimer, afficher.
- Gestion des medecins: ajouter, modifier, supprimer, afficher.
- Gestion des rendez-vous: ajouter, supprimer, afficher.
- Sauvegarde automatique dans SQLite.
- Creation automatique des tables au lancement.

## Identifiants de connexion

- Nom d'utilisateur: `admin`
- Mot de passe: `admin`

## Technologies

- Python 3
- Tkinter
- SQLite
- Programmation orientee objet

## Installation et execution

Aucune dependance externe n'est necessaire, car Tkinter et SQLite sont inclus dans la plupart des installations Python.

```bash
cd project
python main.py
```

Sous Windows, si `python` n'est pas reconnu:

```bash
cd project
py main.py
```

## Architecture

```text
project/
    models/
        utilisateur.py
        personne.py
        employe.py
        medecin.py
        patient.py
        rendez_vous.py
    database/
        db_manager.py
        schema.sql
    factory/
        utilisateur_factory.py
    exceptions/
        custom_exceptions.py
    ui/
        login_window.py
        dashboard_window.py
        patient_window.py
        medecin_window.py
        rendezvous_window.py
    main.py
    README.md
```

## Schema UML textuel

```text
<<abstract>> Utilisateur
    + afficher_profil()
    + sauvegarder()

Utilisateur <|-- Personne
Personne
    - __nom: str
    - __age: int
    - __telephone: str
    + nom
    + age
    + telephone
    + afficher_profil()
    + sauvegarder()

Personne <|-- Employe
Employe
    - __matricule: str
    - __salaire: float
    + matricule
    + salaire
    + afficher_profil()
    + sauvegarder()

Employe <|-- Medecin
Medecin
    - __id: int
    - __specialite: str
    + specialite
    + afficher_profil()
    + sauvegarder()

Personne <|-- Patient
Patient
    - __id: int
    - __adresse: str
    + adresse
    + afficher_profil()
    + sauvegarder()

RendezVous
    - __id: int
    - __patient_id: int
    - __medecin_id: int
    - __date_heure: str
    - __motif: str
    + afficher_profil()
    + sauvegarder()

DatabaseManager
    - __instance
    - __connection
    + execute()
    + fetch_all()
    + fetch_one()
    + create_tables()

UtilisateurFactory
    + creer_utilisateur(type_utilisateur, **kwargs)

Patient "1" -- "0..*" RendezVous
Medecin "1" -- "0..*" RendezVous
```

## Concepts POO utilises

### Encapsulation

Les attributs sensibles sont prives avec le double underscore, par exemple `__nom`, `__age`, `__specialite`, `__adresse`. Les modifications passent par des getters et setters avec validation. Une valeur invalide leve une exception, par exemple `AgeInvalideError` ou `NomInvalideError`.

### Heritage

Le projet respecte une hierarchie a plusieurs niveaux:

```text
Utilisateur -> Personne -> Employe -> Medecin
Utilisateur -> Personne -> Patient
```

`super()` est utilise dans les constructeurs pour reutiliser correctement l'initialisation des classes parentes.

### Polymorphisme

La methode `afficher_profil()` est redefinie dans `Personne`, `Employe`, `Patient`, `Medecin` et `RendezVous`. La fonction `exemple_polymorphisme()` dans `main.py` manipule plusieurs objets via la meme methode sans connaitre leur type concret.

### Abstraction

`Utilisateur` est une classe abstraite utilisant `ABC` et `@abstractmethod`. Elle oblige les classes filles a implementer `afficher_profil()` et `sauvegarder()`.

## Design patterns

### Singleton

`DatabaseManager` garantit qu'une seule connexion SQLite est creee pendant l'execution. Toute l'application reutilise cette instance pour les operations SQL.

### Factory

`UtilisateurFactory` centralise la creation de `Patient` et `Medecin`:

```python
patient = UtilisateurFactory.creer_utilisateur(
    "patient",
    nom="Jean Kabeya",
    age=30,
    telephone="+243820000000",
    adresse="Kinshasa",
)
```

## Exceptions personnalisees

Les exceptions sont definies dans `exceptions/custom_exceptions.py`:

- `AgeInvalideError`
- `NomInvalideError`
- `RendezVousError`

Le code utilise `try`, `except`, `else` et `finally` dans les operations de sauvegarde, de connexion et dans les actions Tkinter.

## Base de donnees

La base `clinique.db` est creee automatiquement dans le dossier `project/`. Les tables sont:

- `patients`
- `medecins`
- `rendez_vous`

Le fichier `database/schema.sql` contient les scripts SQL complets: `CREATE TABLE`, `INSERT`, `SELECT`, `UPDATE` et `DELETE`.

## Requetes SQL principales

Toutes les requetes de l'application utilisent des requetes parametrees afin d'eviter les injections SQL:

```python
db.execute(
    "DELETE FROM patients WHERE id = ?",
    (patient_id,),
)
```

## Notes de presentation

Ce projet peut etre presente comme un exemple complet d'application desktop orientee objet, combinant interface graphique, persistance SQLite, validation des donnees, exceptions personnalisees et patrons de conception.

