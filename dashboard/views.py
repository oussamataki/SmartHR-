from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from candidates.models import Candidate
from interviews.models import Interview
from django.utils import timezone

@login_required
def home(request):
    total_candidates = Candidate.objects.count()
    favorites = Candidate.objects.filter(is_favorite=True).count()
    planned_interviews = Interview.objects.filter(status='PLANNED').count()
    
    # Recent candidates
    recent_candidates = Candidate.objects.order_by('-created_at')[:5]
    
    # Upcoming interviews
    # Upcoming interviews (All planned, even if slightly in past for visibility)
    upcoming_interviews = Interview.objects.filter(
        status='PLANNED'
    ).order_by('date_time')[:5]
    
    context = {
        'total_candidates': total_candidates,
        'favorites': favorites,
        'planned_interviews': planned_interviews,
        'recent_candidates': recent_candidates,
        'upcoming_interviews': upcoming_interviews
    }
    return render(request, 'dashboard/home.html', context)

@login_required
def analytics_view(request):
    from collections import Counter
    from django.db.models import Count
    import json
    
    # 1. Skills Analysis (NLP-ish)
    all_skills_text = " ".join([c.skills for c in Candidate.objects.all() if c.skills])
    skills_list = [s.strip().lower() for s in all_skills_text.replace(',', ' ').split() if len(s) > 2] 
    
    skills_counter = Counter(skills_list).most_common(10)
    skills_labels = [s[0].title() for s in skills_counter]
    skills_data = [s[1] for s in skills_counter]
    
    # 2. Profiles Distribution
    profiles_dist = Candidate.objects.values('profile').annotate(count=Count('profile')).order_by('-count')
    prof_labels = [p['profile'] or "Non spécifié" for p in profiles_dist]
    prof_data = [p['count'] for p in profiles_dist]
    
    # 3. Interviews Distribution
    interviews_dist = Interview.objects.values('interview_type').annotate(count=Count('id'))
    type_labels = []
    type_data = []
    type_dict = dict(Interview.TYPE_CHOICES)
    for i in interviews_dist:
        label = type_dict.get(i['interview_type'], i['interview_type'])
        type_labels.append(label)
        type_data.append(i['count'])
        
    context = {
        'skills_labels': json.dumps(skills_labels),
        'skills_data': json.dumps(skills_data),
        'prof_labels': json.dumps(prof_labels),
        'prof_data': json.dumps(prof_data),
        'type_labels': json.dumps(type_labels),
        'type_data': json.dumps(type_data),
    }
    return render(request, 'dashboard/analytics.html', context)

@login_required
def data_science_view(request):
    """
    Vue dédiée pour les expérimentations Data Science (Clustering, Eval...)
    """
    from collections import Counter
    import json
    
    # Import ML Modules
    from ml.evaluation import evaluate_model
    from ml.baseline_matching import compute_baseline_score
    from ml.cv_vectorizer import rank_candidates, cosine_similarity, TfidfVectorizer
    from ml.clustering import perform_clustering
    
    # Helper for ML Scoring
    def ml_scorer_wrapper(text1, text2):
        try:
            vect = TfidfVectorizer().fit_transform([text1, text2])
            return cosine_similarity(vect[0], vect[1])[0][0]
        except:
            return 0.0

    # A. Evaluation Metrics
    eval_ml = evaluate_model(ml_scorer_wrapper, threshold=0.1)
    eval_baseline = evaluate_model(compute_baseline_score, threshold=0.1)

    # B. Clustering
    all_candidates = list(Candidate.objects.all())
    cluster_map, cluster_keywords = perform_clustering(all_candidates, n_clusters=3)
    
    # Save clusters
    for cand in all_candidates:
        if cand.id in cluster_map:
            cid = cluster_map[cand.id]
            cand.cluster_id = cid
            cand.cluster_label = f"Groupe {cid+1}"
            cand.save()
            
    cluster_counts = [0, 0, 0]
    for cid in cluster_map.values():
        if 0 <= cid < 3:
            cluster_counts[cid] += 1
            
    # C. Comparison Demo
    demo_comparison = {}
    if all_candidates:
        c = all_candidates[0]
        job_text = "Développeur Python Django avec expérience SQL et API."
        cv_text = f"{c.profile} {c.skills} {c.raw_text[:500]}"
        score_base = compute_baseline_score(cv_text, job_text)
        score_ml = ml_scorer_wrapper(cv_text, job_text)
        
        demo_comparison = {
            "candidate": c.first_name,
            "job_text": job_text,
            "score_base": round(score_base * 100, 1),
            "score_ml": round(score_ml * 100, 1)
        }

    context = {
        'eval_ml': eval_ml,
        'eval_baseline': eval_baseline,
        'cluster_counts': json.dumps(cluster_counts),
        'cluster_keywords': cluster_keywords,
        'demo_comparison': demo_comparison
    }
    return render(request, 'dashboard/ds_dashboard.html', context)
