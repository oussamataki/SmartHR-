import re
from collections import Counter

def tokenize(text):
    """
    Simple tokenizer: lowercase, remove non-alphanumeric, split by space.
    """
    if not text:
        return []
    text = text.lower()
    # Keep only letters and numbers
    text = re.sub(r'[^a-z0-9\s]', '', text)
    return text.split()

def compute_baseline_score(text1, text2):
    """
    Computes a simple 'Rule-Based' compatibility score between two texts.
    Method: Jaccard Similarity (Intersection over Union) of tokens.
    
    Returns:
        float: Score between 0.0 and 1.0
    """
    tokens1 = set(tokenize(text1))
    tokens2 = set(tokenize(text2))
    
    if not tokens1 and not tokens2:
        return 0.0
        
    intersection = tokens1.intersection(tokens2)
    union = tokens1.union(tokens2)
    
    if not union:
        return 0.0
        
    return len(intersection) / len(union)

def compute_overlap_score(text_candidate, text_job_desc):
    """
    Alternative baseline: What % of job keywords are present in candidate?
    (Asymmetric metric, often more intuitive for HR)
    """
    job_tokens = set(tokenize(text_job_desc))
    cand_tokens = set(tokenize(text_candidate))
    
    if not job_tokens:
        return 0.0
        
    found = job_tokens.intersection(cand_tokens)
    return len(found) / len(job_tokens)
