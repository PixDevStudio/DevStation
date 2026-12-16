<div align="center">

# 🖥️ DevStation

### Developer Environment Manager

Une application de bureau pour centraliser, superviser et gérer
les environnements de développement Windows, WSL et Docker.

![Python](https://img.shields.io/badge/Python-3.15-3776AB?logo=python&logoColor=white)
![PySide6](https://img.shields.io/badge/PySide6-6.12.1-41CD52?logo=qt&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-11-0078D4)
![WSL](https://img.shields.io/badge/WSL-2-E95420?logo=ubuntu&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Integration-2496ED?logo=docker&logoColor=white)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)

Développé par **Frédérik Beausoleil-Cormier** — Pixel & Craft

</div>

---

## 📑 Table des matières

- [Présentation](#présentation)
- [Objectifs](#objectifs)
- [Fonctionnalités](#fonctionnalités)
- [Technologies](#technologies)
- [Architecture](#architecture)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Gestion des dépendances](#gestion-des-dépendances)
- [Qualité du code](#qualité-du-code)
- [Tests](#tests)
- [Distribution](#distribution)
- [Roadmap](#roadmap)
- [Auteur](#auteur)
- [Licence](#licence)

---

## Présentation

DevStation est une application de bureau développée en Python avec
PySide6, destinée à simplifier la gestion quotidienne des environnements
de développement.

Le projet constitue une évolution de TerminalToolkit, une collection
de scripts Bash et Zsh utilisés pour automatiser différentes tâches
de développement.

DevStation vise à regrouper ces fonctionnalités dans une interface
graphique moderne, centralisée et personnalisable.

L'application est principalement destinée aux développeurs travaillant
avec Windows, WSL et Docker.

> [!IMPORTANT]
> DevStation est actuellement en phase de développement initial.
> Les fonctionnalités présentées dans cette documentation sont
> en cours de conception ou de réalisation.

---

## Objectifs

- Centraliser les outils de développement.
- Simplifier la gestion des services locaux.
- Visualiser les ports utilisés et disponibles.
- Identifier les processus associés aux services.
- Faciliter la communication entre Windows et WSL.
- Automatiser les tâches répétitives.
- Réutiliser les scripts existants de TerminalToolkit.
- Proposer une interface graphique intuitive et personnalisable.
- Maintenir une architecture modulaire et évolutive.

---

## Fonctionnalités

### Dashboard

- [ ] Vue générale de l'environnement de développement
- [ ] Résumé des services actifs
- [ ] Utilisation du processeur
- [ ] Utilisation de la mémoire vive
- [ ] Statistiques des ports
- [ ] Raccourcis personnalisables

### Port Manager

- [ ] Affichage des ports locaux en écoute
- [ ] Identification des processus associés
- [ ] Affichage des PID
- [ ] Identification des environnements Windows, WSL et Docker
- [ ] Recherche et filtrage
- [ ] Actualisation automatique
- [ ] Ouverture des services Web dans le navigateur
- [ ] Configuration de ports personnalisés

### Service Manager

- [ ] Démarrage des services configurés
- [ ] Arrêt des services
- [ ] Redémarrage des services
- [ ] Gestion des commandes personnalisées
- [ ] Consultation des journaux d'exécution

### Docker Manager

- [ ] Liste des conteneurs
- [ ] Démarrage et arrêt des conteneurs
- [ ] Gestion des images
- [ ] Consultation des volumes
- [ ] Consultation des logs Docker

### Project Manager

- [ ] Gestion des projets locaux
- [ ] Ouverture dans Visual Studio Code
- [ ] Ouverture dans PyCharm
- [ ] Ouverture dans Sublime Text
- [ ] Gestion des projets favoris
- [ ] Accès rapide aux dépôts Git

### Settings

- [ ] Thème clair et sombre
- [ ] Configuration des chemins
- [ ] Configuration des environnements
- [ ] Gestion des préférences utilisateur
- [ ] Sauvegarde des paramètres

---

## Technologies

### Technologies principales

| Technologie | Version de développement | Utilisation |
|---|---|---|
| Python | 3.15.3 | Langage principal |
| PySide6 | 6.12.1 | Interface graphique |
| Qt Designer | Inclus avec PySide6 | Conception visuelle |
| QSS | — | Personnalisation graphique |
| Windows | 11 | Plateforme principale |
| WSL | 2 | Environnement Linux |
| Ubuntu | — | Exécution des scripts Linux |
| Docker Desktop | — | Gestion des conteneurs |

### Dépendances applicatives

| Bibliothèque | Version | Responsabilité prévue |
|---|---|---|
| PySide6 | 6.12.1 | Interface graphique |
| QtAwesome | 1.4.2 | Bibliothèque d'icônes |
| psutil | 7.2.2 | Informations système et processus |
| docker | 7.2.0 | Communication avec Docker Engine |
| Pillow | 13.0.0 | Traitement des images |
| python-dotenv | 1.2.4 | Variables d'environnement |

### Outils de développement

| Outil | Version | Utilisation |
|---|---|---|
| Ruff | 0.17.7 | Analyse et formatage du code |
| pytest | 9.2.0 | Tests automatisés |
| pytest-qt | 4.5.0 | Tests des interfaces Qt |
| PyInstaller | 6.22.3 | Génération des exécutables |

---

## Architecture

DevStation adopte une architecture modulaire permettant de séparer
la présentation, la logique applicative et les interactions système.

### Structure du projet

```text
DevStation/
├── assets/
│   ├── icons/
│   └── images/
├── src/
│   ├── __init__.py
│   ├── models/
│   │   └── __init__.py
│   ├── services/
│   │   └── __init__.py
│   ├── styles/
│   │   └── main.qss
│   ├── ui/
│   └── windows/
│       ├── __init__.py
│       └── main_window.py
├── tests/
├── .gitignore
├── main.py
├── README.md
├── requirements.txt
├── requirements-dev.txt
└── requirements-lock.txt
```

### Responsabilité des dossiers

| Dossier | Description |
|---|---|
| `assets/` | Ressources graphiques |
| `assets/icons/` | Icônes SVG et ICO |
| `assets/images/` | Images et illustrations |
| `src/` | Code source de l'application |
| `src/models/` | Modèles et structures de données |
| `src/services/` | Logique métier et interactions système |
| `src/styles/` | Feuilles de style Qt |
| `src/ui/` | Interfaces créées avec Qt Designer |
| `src/windows/` | Gestion des fenêtres et événements |
| `tests/` | Tests automatisés |

### Architecture fonctionnelle prévue

```mermaid
flowchart TD
    A["DevStation"] --> B["Interface PySide6"]
    B --> C["Fenêtres et événements"]
    C --> D["Services applicatifs"]
    D --> E["Modèles de données"]
    D --> F["Windows"]
    D --> G["WSL Ubuntu"]
    D --> H["Docker Engine"]
```

---

## Installation

### Prérequis

- Windows 11
- Python 3.15 avec pip pour reproduire l'environnement actuel
- Git
- WSL 2 pour les fonctionnalités Linux
- Docker Desktop pour les fonctionnalités Docker

Les instructions suivantes utilisent PowerShell Windows
depuis la racine du projet.

### 1. Créer un environnement virtuel

```powershell
python -m venv .venv
```

### 2. Activer l'environnement virtuel

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Mettre à jour pip

```powershell
python -m pip install --upgrade pip
```

### 4. Installer les dépendances de développement

```powershell
python -m pip install -r requirements-dev.txt
```

### 5. Vérifier les dépendances

```powershell
python -m pip check
```

### 6. Vérifier l'interpréteur

```powershell
python -c "import sys; print(sys.executable)"
```

L'interpréteur doit correspondre à celui de l'environnement
virtuel du projet.

---

## Utilisation

### Lancer l'application

Lorsque le point d'entrée de l'application sera implémenté :

```powershell
python main.py
```

### Ouvrir Qt Designer

```powershell
pyside6-designer
```

### Désactiver l'environnement virtuel

```powershell
deactivate
```

### Développement depuis WSL

Le projet peut également être utilisé depuis un terminal
WSL avec les fonctions personnalisées de TerminalToolkit.

```bash
venv-win
```

```bash
python main.py
```

```bash
pyside6-designer
```

```bash
deactivate-win
```

> [!NOTE]
> Les commandes `venv-win` et `deactivate-win` sont des fonctions
> Zsh personnalisées provenant de TerminalToolkit.
> Elles nécessitent une configuration externe au dépôt DevStation.

---

## Gestion des dépendances

Le projet utilise trois fichiers pour organiser les dépendances.

| Fichier | Utilisation |
|---|---|
| `requirements.txt` | Dépendances applicatives directes |
| `requirements-dev.txt` | Dépendances applicatives et outils de développement |
| `requirements-lock.txt` | Instantané des versions installées |

### Installer les dépendances applicatives

```bash
python -m pip install -r requirements.txt
```

### Installer les dépendances de développement

```bash
python -m pip install -r requirements-dev.txt
```

### Reproduire les versions enregistrées

```bash
python -m pip install -r requirements-lock.txt
```

### Actualiser l'instantané

```bash
python -m pip freeze > requirements-lock.txt
```

### Vérifier les dépendances

```bash
python -m pip check
```

### Consulter les mises à jour disponibles

```bash
python -m pip list --outdated
```

---

## Qualité du code

Le projet utilise Ruff pour l'analyse statique et le formatage
du code Python.

### Analyse du code

```bash
python -m ruff check .
```

### Correction automatique

```bash
python -m ruff check . --fix
```

### Organisation des imports

```bash
python -m ruff check . --select I --fix
```

### Formatage

```bash
python -m ruff format .
```

### Vérification du formatage

```bash
python -m ruff format --check .
```

### Conventions de développement

| Élément | Convention | Exemple |
|---|---|---|
| Variables | snake_case | `port_number` |
| Fonctions | snake_case | `refresh_ports()` |
| Méthodes | snake_case | `start_service()` |
| Classes | PascalCase | `PortManager` |
| Constantes | UPPER_SNAKE_CASE | `DEFAULT_PORT` |
| Fichiers Python | snake_case | `port_service.py` |
| Documentation | Google Style Docstrings | `"""Description."""` |
| Typage | Type Hints | `port: int` |

### Principes

- Respecter les conventions PEP 8.
- Utiliser des noms explicites.
- Privilégier les fonctions courtes.
- Séparer la logique métier de l'interface graphique.
- Éviter les opérations bloquantes dans le thread graphique.
- Documenter les comportements importants.
- Utiliser l'anglais pour les identifiants du code source.

---

## Tests

Les tests seront développés avec pytest et pytest-qt.

### Exécuter tous les tests

```bash
python -m pytest
```

### Afficher les résultats détaillés

```bash
python -m pytest -v
```

### Exécuter les tests d'un dossier

```bash
python -m pytest tests/
```

### Arrêter au premier échec

```bash
python -m pytest -x
```

---

## Distribution

La génération d'un exécutable Windows est prévue avec PyInstaller.

### Génération standard

```bash
python -m PyInstaller main.py
```

### Génération d'un exécutable unique

```bash
python -m PyInstaller --onefile --windowed --name DevStation main.py
```

### Fichier de sortie prévu

```text
dist/DevStation.exe
```

La configuration de distribution devra également intégrer
les interfaces Qt, les feuilles de style et les ressources
graphiques utilisées par l'application.

---

## Roadmap

### Version 0.1.0 — Foundation

- [x] Définition du projet
- [x] Choix des technologies
- [x] Création de l'environnement virtuel
- [x] Installation des dépendances
- [x] Création de l'architecture initiale
- [ ] Initialisation de l'interface PySide6
- [ ] Création de la fenêtre principale
- [ ] Navigation latérale
- [ ] Affichage des ports locaux

### Version 0.2.0 — Environment Manager

- [ ] Intégration Windows
- [ ] Intégration WSL
- [ ] Identification des processus
- [ ] Actualisation automatique
- [ ] Recherche et filtrage

### Version 0.3.0 — Service Manager

- [ ] Démarrage des services
- [ ] Arrêt des services
- [ ] Redémarrage des services
- [ ] Services personnalisés

### Version 0.4.0 — Docker Integration

- [ ] Communication avec Docker Engine
- [ ] Gestion des conteneurs
- [ ] Consultation des logs et volumes

### Version 0.5.0 — Customization

- [ ] Thème clair et sombre
- [ ] Gestion des préférences
- [ ] Personnalisation de l'interface
- [ ] Sauvegarde des paramètres

### Version 1.0.0 — Stable Release

- [ ] Tests fonctionnels
- [ ] Optimisation des performances
- [ ] Documentation complète
- [ ] Distribution Windows

---

## Auteur

**Frédérik Beausoleil-Cormier**

Fondateur de Pixel & Craft

Développement Web, applications de bureau et automatisation.

---

## Licence

La licence du projet reste à déterminer.

---

<div align="center">

**DevStation — Pixel & Craft**

Développé avec Python et Qt.

</div>