# SmartHR - Système de Gestion CV Intelligent

## 🚀 Installation & Lancement

1. **Pré-requis** : Python 3.9+ installé.
   
2. **Installation des dépendances** :
   ```bash
   pip install -r requirements.txt
   python -m spacy download fr_core_news_sm
   ```

3. **Base de données & Admin** :
   (Déjà configuré via le script d'initialisation)
   ```bash
   python manage.py migrate
   python create_user.py
   ```
   **Login**: `admin` / `admin`

4. **Lancer le serveur** :
   ```bash
   python manage.py runserver
   ```
   Accédez à : [http://127.0.0.1:8000](http://127.0.0.1:8000)

## 🧠 Fonctionnalités IA

- **OCR** : Extraction de texte depuis Images et PDF (via `pytesseract` / `pypdf`).
- **NLP** : Parsing automatique des infos (Email, Tel, Skills) avec `SpaCy` et Regex.
- **Machine Learning** : Ranking des candidats par similarité TF-IDF vs requête de recherche.

## 📂 Structure

- `candidates/` : Gestion des profils et fichiers CV.
- `interviews/` : Planification et Calendrier.
- `ml/` : Scripts d'intelligence artificielle (OCR, Vectorisation).
- `dashboard/` : Statistiques clés.

## 🧪 Test
Connectez-vous avec `admin` / `admin`.
Allez dans "Ajouter CV" et uploadez un fichier PDF ou Image (PNG/JPG).
Le système extraira automatiquement les infos.
Allez dans "Candidats" pour voir le scoring.

---
*Généré par Antigravity AI*
