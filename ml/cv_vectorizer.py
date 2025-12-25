try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
except ImportError:
    TfidfVectorizer = None
    cosine_similarity = None

def rank_candidates(candidates_list, query):
    if not candidates_list or not query:
        return candidates_list
        
    if not TfidfVectorizer:
        return candidates_list # Fallback if sklearn missing

    # Prepare data
    # We prioritize structured data (skills, profile) over raw text
    corpus = []
    for cand in candidates_list:
        # Heavily weight the skills and profile
        text = f"{cand.profile or ''} {cand.skills or ''} " * 3
        text += (cand.raw_text or "")[:2000] # Truncate raw text to avoid noise
        corpus.append(text)
        
    corpus.append(query)
    
    try:
        # Use simple stop words. For french we might want to load a list but 'english' is default
        vectorizer = TfidfVectorizer(max_features=5000) 
        matrix = vectorizer.fit_transform(corpus)
        
        query_vec = matrix[-1]
        cand_vecs = matrix[:-1]
        
        scores = cosine_similarity(query_vec, cand_vecs).flatten()
        
        for i, val in enumerate(scores):
            candidates_list[i].ml_score = round(float(val) * 100, 1)
            
        candidates_list.sort(key=lambda x: x.ml_score, reverse=True)
        
    except Exception as e:
        print(f"Ranking Error: {e}")
        
    return candidates_list
