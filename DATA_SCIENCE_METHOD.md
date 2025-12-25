# 🧪 Méthodologie Data Science - SmartHR

## 1. Introduction
Ce document décrit l'approche scientifique adoptée pour le module d'intelligence artificielle de SmartHR. L'objectif est d'automatiser le matching CV/Offre et de segmenter les candidats, tout en fournissant des métriques d'évaluation transparentes.

## 2. Pipeline de Traitement des Données (NLP)

### 2.1 Collecte
Les données proviennent des CVs uploadés (PDF/Images).
- **Outil** : Tesseract OCR / PyPDF.
- **Données Brutes** : Texte non structuré.

### 2.2 Prétraitement (Preprocessing)
Avant toute modélisation, le texte subit les transformations suivantes :
1. **Nettoyage** : Suppression des caractères spéciaux, conversion en minuscules.
2. **Tokenization** : Découpage en mots (tokens).
3. **Stopwords** : Suppression des mots vides (le, la, de...).
4. **Extraction d'Entités** : Utilisation de Regex et SpaCy pour isoler les emails, noms et compétences.

## 3. Modélisation

### 3.1 Matching Supervisé (Offre <-> CV)
Nous comparons deux approches :

#### A. Baseline (Approche Naïve)
- **Algorithme** : Coefficient de Jaccard (Recouvrement de mots).
- **Formule** : `J(A,B) = |A ∩ B| / |A ∪ B|`
- **Avantage** : Simple, explicable.
- **Inconvénient** : Ne gère pas les synonymes ni l'importance des mots rares.

#### B. Machine Learning (TF-IDF + Cosine) - *Modèle Retenu*
- **Vectorisation** : TF-IDF (Term Frequency-Inverse Document Frequency).
  - Poids fort pour les mots rares discriminants (ex: "Python", "Kubernetes").
  - Poids faible pour les mots communs (ex: "gestion", "équipe").
- **Mesure de Similarité** : Cosinus.
  - `Cos(θ) = (A . B) / (||A|| ||B||)`
  - Résultat normalisé entre 0 (pas de lien) et 1 (identique).

### 3.2 Clustering Non-Supervisé (Segmentation)
Pour découvrir des types de profils sans étiquettes préalables.
- **Algorithme** : K-Means.
- **Input** : Vecteurs TF-IDF des CVs.
- **Nombre de clusters (k)** : 3 (Configurable).
- **Interprétation** : Analyse des centroïdes pour identifier les mots-clés dominants de chaque groupe (ex: Groupe 1 = Dev, Groupe 2 = Sales).

## 4. Évaluation et Métriques

Pour valider le modèle, nous utilisons un **Gold Standard Dataset** (jeu de test annoté manuellement avec des paires CV/Offre labellisées "Match" ou "Non-Match").

### Métriques Calculées
- **Accuracy** : Taux de prédictions correctes.
- **Precision** : Capacité à ne pas proposer de faux positifs.
- **Recall (Rappel)** : Capacité à ne pas rater de bons candidats.
- **F1-Score** : Moyenne harmonique (compromis Précision/Rappel).

### Résultats Courants
Les résultats sont visibles en temps réel dans le dashboard :
- La Baseline a généralement un Recall faible (rate les synonymes).
- L'approche TF-IDF améliore significativement le F1-Score grâce à la pondération contextuelle.

## 5. Limites et Perspectives
- **Limites** : Le modèle actuel ne comprend pas le sens profond (sémantique) comme BERT. "Java" et "JavaScript" sont vus comme totalement différents.
- **Amélioration Future** : Utiliser des Embeddings (Word2Vec ou sBERT) pour capturer la sémantique.
