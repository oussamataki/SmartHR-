try:
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
except ImportError:
    pass # Will handle gracefully in run_evaluation

# ==========================================
# 1. DATASET DE TEST (GOLD STANDARD)
# ==========================================
# Paires (CV, Offre, Est_Pertinent)
# 1 = Match, 0 = No Match
TEST_DATASET = [
    # Cas 1: Match parfait (Python Dev)
    (
        "Développeur Python avec 5 ans d'expérience. Expert Django, Flask, SQL. Aime le backend.",
        "Recherche Développeur Backend Python. Compétences exigées: Django, SQL.",
        1
    ),
    # Cas 2: Pas de match (Comptable vs Dev)
    (
        "Expert en comptabilité, Excel, gestion de paie et normes IFRS.",
        "Recherche Développeur Java Fullstack.",
        0
    ),
    # Cas 3: Match partiel mais suffisant (Data Scientist)
    (
        "Data Scientist, maitrise Python, Pandas, Scikit-learn. Machine Learning.",
        "Poste Data Analyst / Scientist. Python et ML requis.",
        1
    ),
    # Cas 4: Faux amis (Commercial vs Tech)
    (
        "Commercial terrain. Vente de logiciels CRM.",
        "Développeur CRM Salesforce.",
        0
    ),
    # Cas 5: Senior vs Junior (Match thématique)
    (
        "CTO avec 15 ans d'expérience, management, architecture.",
        "Stage développeur web.",
        0 # Trop qualifié / hors cible
    )
]

def evaluate_model(scorer_func, threshold=0.3):
    """
    Evalue une fonction de scoring donnée (baseline ou ML) sur le dataset de test.
    
    Args:
        scorer_func (callable): Fonction qui prend (text1, text2) et retourne un float.
        threshold (float): Seuil au-dessus duquel on considère positif (1).
        
    Returns:
        dict: Dictionnaire avec les métriques.
    """
    y_true = []
    y_pred = []
    
    scores = []
    
    for cv_text, job_text, expected_label in TEST_DATASET:
        score = scorer_func(cv_text, job_text)
        scores.append(score)
        
        # Binary prediction based on threshold
        pred_label = 1 if score >= threshold else 0
        
        y_true.append(expected_label)
        y_pred.append(pred_label)
        
    # Calcul des métriques
    try:
        metrics = {
            "accuracy": round(accuracy_score(y_true, y_pred), 2),
            "precision": round(precision_score(y_true, y_pred, zero_division=0), 2),
            "recall": round(recall_score(y_true, y_pred, zero_division=0), 2),
            "f1": round(f1_score(y_true, y_pred, zero_division=0), 2),
            "raw_scores": scores
        }
    except Exception as e:
        metrics = {
            "error": str(e),
            "accuracy": 0, "precision": 0, "recall": 0, "f1": 0
        }
        
    return metrics
