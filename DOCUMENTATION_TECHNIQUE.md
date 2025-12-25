# 📘 Documentation Technique Complète - SmartHR

Ce document détaille l'ensemble des fonctionnalités, technologies, architectures et algorithmes utilisés dans le projet **SmartHR**.

---

## 🏗️ Architecture Globale

Le projet est une application web monolithique construite avec **Django** (Python). Elle suit l'architecture **MVT (Model-View-Template)** classique de Django.

### Structure du Projet
- **`smarthr/`** : Configuration principale (Settings, URLs, WSGI).
- **`candidates/`** : Gestion centrale des candidats (Upload, Stockage, Parsing).
- **`jobs/`** : Gestion des offres d'emploi et matching candidats.
- **`interviews/`** : Module de planification des entretiens.
- **`dashboard/`** : Tableau de bord analytique et statistiques.
- **`ml/`** : Moteur d'Intelligence Artificielle (OCR, NLP, Matching).
- **`accounts/`** : Gestion des utilisateurs et authentification.

---

## 🚀 Technologies & Stack Technique

### Backend
- **Langage** : Python 3.9+
- **Framework Web** : Django (>= 4.2)
- **Base de Données** : SQLite (Configuration par défaut, facile à migrer vers PostgreSQL).

### Intelligence Artificielle & Data Science
- **OCR (Reconnaissance Optique de Caractères)** :
  - `pytesseract` (Wrapper Tesseract-OCR) : Pour extraire le texte des images (JPG, PNG).
  - `pypdf` : Pour l'extraction de texte native depuis les fichiers PDF.
  - `Pillow (PIL)` : Manipulation d'images avant OCR.
- **NLP (Traitement du Langage Naturel)** :
  - `spaCy` (Modèle `fr_core_news_sm`) : Reconnaissance d'entités nommées (NER) pour extraire les noms de personnes.
  - `RegEx` (Expressions Régulières) : Extraction robuste des emails et numéros de téléphone.
- **Machine Learning (Matching)** :
  - `scikit-learn` :
    - `TfidfVectorizer` : Vectorisation des textes (CVs et Offres).
    - `cosine_similarity` : Calcul de similarité entre l'offre et les candidats.
  - `NumPy` & `Pandas` : Manipulation de données performante.
- **LLM (Large Language Models) - Optionnel** :
  - `OpenAI API` (`gpt-3.5-turbo`) : Intégration possible pour une extraction plus intelligente si une clé API est fournie dans `.env`.

### Frontend
- **Moteur de Template** : Django Templates (Jinja-like).
- **HTML5 / CSS3** : Interface utilisateur.
- **JavaScript** :
  - `Chart.js` : Pour la visualisation des graphiques dans le Dashboard.

---

## 🧩 Fonctionnalités Détaillées

### 1. Gestion des Candidats (`candidates`)
Cette application gère le cycle de vie des CVs.
- **Upload Multi-format** : Cœur du système. Accepte les formats PDF, JPG, PNG.
- **Extraction Automatique (Pipeline)** :
  1. **Détection du Type** : Le système identifie si c'est un PDF ou une Image.
  2. **Extraction Texte (OCR)** : 
     - Si Image : Utilisation de Tesseract.
     - Si PDF : Utilisation de `pypdf`.
  3. **Parsing Intelligent (NLP)** :
     - **Email/Tel** : Extraction par Regex.
     - **Nom** : Tentative via SpaCy (NER), fallback sur des heuristiques (analyse des premières lignes).
     - **Compétences** : Recherche par mots-clés prédéfinis (liste maintenue dans `ml/text_cleaning.py`) avec correspondance insensible à la casse.
     - **Profil** : Déduction basée sur la structure des premières lignes du CV.
- **Stockage** : Sauvegarde du fichier original et des métadonnées extraites en base de données.

### 2. Moteur de Recherche & Matching IA (`jobs` & `ml`)
Permet de trouver le bon candidat pour une offre.
- **Création d'Offres** : Les recruteurs créent des fiches de poste avec Titre, Description et Compétences requises.
- **Algorithme de Ranking (`rank_candidates` dans `ml/cv_vectorizer.py`)** :
  1. **Corpus Construction** : Le système concatène les compétences, le profil et le texte brut du CV (pondération forte sur les compétences).
  2. **Vectorisation (TF-IDF)** : Transformation du texte en vecteurs numériques, ce qui permet de mesurer l'importance relative des mots (Term Frequency - Inverse Document Frequency).
  3. **Calcul de Similarité** : Utilisation de la **Similarité Cosinus** entre le vecteur de l'offre (Query) et les vecteurs des candidats.
  4. **Résultat** : Un score de 0 à 100% est attribué à chaque candidat.

### 3. Tableau de Bord Analytique (`dashboard`)
Visualisation des données RH clés.
- **KPIs** : Nombre total de candidats, entretiens planifiés, favoris.
- **Graphiques (Analytics View)** :
  - **Top Compétences** : Analyse de fréquence des compétences détectées sur l'ensemble de la base (Tokenization simple).
  - **Répartition des Profils** : Groupement par titre de poste (ex: Développeur, Data Scientist).
  - **Types d'Entretiens** : Stats sur les phases de recrutement (RH, Technique, Final).

### 4. Gestion des Entretiens (`interviews`)
- **Planification** : Création d'événements liés à un candidat et une date.
- **Statuts** : Suivi de l'état (Planifié, Terminé, Annulé).
- **Vue Calendrier** : (Fonctionnalité prévue/intégrée dans les templates).

### 5. Sécurité & Administration
- **Authentification** : Système d'auth Django standard (`login`, `logout`).
- **Permissions** : Décorateurs `@login_required` pour protéger les vues sensibles.

---

## 📦 Dépendances Principales (`requirements.txt`)

| Librairie | Usage |
|-----------|-------|
| `Django` | Framework Web Core |
| `pytesseract` | Interface Python pour Tesseract OCR |
| `spacy` | Traitement avancé du langage (NER) |
| `scikit-learn` | Algorithmes de Machine Learning (TF-IDF) |
| `numpy` / `pandas` | Calcul scientifique et manipulation de données |
| `pillow` | Traitement d'images |
| `python-dotenv` | Gestion des variables d'environnement (.env) |
| `opencv-python` | (Optionnel) Pré-traitement d'images avancé |

---

## ⚙️ Configuration Requise

Pour faire tourner le projet, les éléments suivants sont nécessaires sur le serveur :
1. **Python 3.9+**
2. **Tesseract-OCR** : Binaire installé au niveau système (Windows/Linux) et accessible via le PATH.
3. **Modèle Spacy** : `python -m spacy download fr_core_news_sm`

---

## 🧪 Module "Data Science Lab" & Expérimentations (`ml` & `ds_lab`)

Une surcouche expérimentale a été ajoutée pour valider et expliquer les choix algorithmiques. Elle est isolée dans une vue dédiée (`/dashboard/ds-lab/`).

### 1. Évaluation des Modèles (`ml/evaluation.py`)
Ce module permet de mesurer objectivement la performance du moteur de matching.
- **Approche** : Comparaison entre les prédictions du système et un "Gold Standard" (Jeu de données annoté manuellement).
- **Métriques Calculées** :
  - **Accuracy** : Taux de prédictions correctes.
  - **Precision** : Pertinence des résultats positifs.
  - **Recall** : Capacité à trouver tous les résultats pertinents.
  - **F1-Score** : Moyenne harmonique (compromis Précision/Rappel).

### 2. Matching Baseline (`ml/baseline_matching.py`)
Sert de point de comparaison pour justifier l'usage de l'IA.
- **Méthode** : Indice de Jaccard (simple recouvrement de mots-clés entre le CV et l'Offre).
- **Utilité** : Démontre que l'IA (TF-IDF/Cosine) capture mieux le contexte que la simple présence de mots communs.

### 3. Clustering Non-Supervisé (`ml/clustering.py`)
Segmentation automatique de la base de candidats sans étiquettes pré-définies.
- **Algorithme** : **K-Means**.
- **Vectorisation** : TF-IDF sur le contenu concaténé (Profil + Skills + Texte).
- **Centroïdes** : Extraction des 5 mots-clés les plus représentatifs pour chaque cluster (Explainability).
- **Visualisation** : Graphique en barres de la répartition des groupes dans le Data Science Lab.

### 4. Nouvelle Architecture Dashboard
Pour garantir la stabilité de l'application principale tout en permettant l'innovation :
- **Dashboard Principal (`analytics_view`)** : Affiche uniquement les statistiques descriptives robustes (Compétences, Profils).
- **Data Science Lab (`data_science_view`)** : Environnement "Bac à sable" pour les métriques ML, le clustering et les démos comparatives.
