import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smarthr.settings')
django.setup()

from ml.evaluation import evaluate_model
from ml.baseline_matching import compute_baseline_score
from ml.clustering import perform_clustering
from candidates.models import Candidate

print(">>> TESTING ML MODULES...")

# 1. Baseline
print("1. Baseline Matching...")
res = evaluate_model(compute_baseline_score)
print(f"   Baseline Results: {res}")

# 2. Clustering
print("\n2. Clustering...")
try:
    cands = list(Candidate.objects.all())
    # Create dummy candidates if empty for testing
    if not cands:
        print("   Creating dummy candidates for testing...")
        Candidate.objects.create(first_name="Alice", profile="Dev Python", skills="Python Django SQL")
        Candidate.objects.create(first_name="Bob", profile="Sales", skills="Vente Marketing CRM")
        Candidate.objects.create(first_name="Charlie", profile="HR", skills="Recrutement RH Paie")
        cands = list(Candidate.objects.all())
        
    clusters, keywords = perform_clustering(cands, n_clusters=2)
    print(f"   Clusters Found: {len(keywords)}")
    print(f"   Keywords: {keywords}")
except Exception as e:
    print(f"   Clustering Failed: {e}")
    
print("\n>>> VERIFICATION COMPLETE")
