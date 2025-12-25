from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
import numpy as np

def perform_clustering(candidates, n_clusters=3):
    """
    Applique K-Means pour grouper les candidats.
    
    Returns:
        dict: { candidate_id: cluster_id }
        dict: { cluster_id: [top_keywords] }
    """
    if len(candidates) < n_clusters:
        return {}, {}
        
    # 1. Corpus Prep
    # On mixe skills et raw_text pour avoir de la matière
    corpus = [f"{c.profile or ''} {c.skills or ''} {c.raw_text[:1000] or ''}" for c in candidates]
    ids = [c.id for c in candidates]
    
    # 2. Vectorization
    vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
    X = vectorizer.fit_transform(corpus)
    
    # 3. Clustering
    kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    kmeans.fit(X)
    
    labels = kmeans.labels_
    
    # Map ID to Cluster
    results = {}
    for idx, cluster_id in enumerate(labels):
        results[ids[idx]] = int(cluster_id)
        
    # 4. Extract Keywords per Cluster (Centroids)
    # Get terms
    terms = vectorizer.get_feature_names_out()
    # Get centers
    centers = kmeans.cluster_centers_
    
    cluster_keywords = {}
    for i in range(n_clusters):
        # Sort indices of the center by weight descending
        top_indices = centers[i].argsort()[::-1][:5] # Top 5 words
        keywords = [terms[ind] for ind in top_indices]
        cluster_keywords[i] = keywords
        
    return results, cluster_keywords
