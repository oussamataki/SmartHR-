from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Candidate
import os

# Explicit imports to debug failures
print("DEBUG: Importing candidates/views.py...")
from ml.ocr import extract_text_from_file
from ml.text_cleaning import parse_cv_text
from ml.cv_vectorizer import rank_candidates

def upload_cv(request):
    if request.method == 'POST':
        cv_files = request.FILES.getlist('cv_file') # Allow multiple if possible, but form usually sends one unless 'multiple'
        # For simplicity, single file or iterate
        for f in cv_files:
            cand = Candidate.objects.create(cv_file=f)
            # Trigger Analysis
            try:
                full_path = cand.cv_file.path
                if os.path.exists(full_path):
                    text = extract_text_from_file(full_path)
                    cand.raw_text = text
                    
                # Extraction
                    info = parse_cv_text(text)
                    if info.get('email'): cand.email = info['email']
                    if info.get('phone'): cand.phone = info['phone']
                    if info.get('skills'): cand.skills = info['skills']
                    if info.get('profile'): cand.profile = info['profile']
                    
                    # Name splitting if found
                    if info.get('name'):
                        parts = info['name'].split()
                        if len(parts) >= 1: cand.first_name = parts[0]
                        if len(parts) >= 2: cand.last_name = " ".join(parts[1:])
                    else:
                        # Fallback to filename
                        base = os.path.splitext(os.path.basename(f.name))[0]
                        cand.first_name = base
                        cand.last_name = "(Fichier)"
                    
                    cand.save()
            except Exception as e:
                print(f"Error processing CV {cand.id}: {e}")
                
        return redirect('candidate_list')
    return render(request, 'candidates/upload.html')

def candidate_list(request):
    query = request.GET.get('q', '')
    candidates = list(Candidate.objects.all())
    
    if query and candidates:
        try:
            # ML Ranking
            # We pass the list of objects and the query
            ranked_candidates = rank_candidates(candidates, query)
            candidates = ranked_candidates
        except Exception as e:
            print(f"ML Error: {e}")
            pass
            
    return render(request, 'candidates/list.html', {'candidates': candidates, 'query': query})

def delete_candidate(request, pk):
    cand = get_object_or_404(Candidate, pk=pk)
    cand.delete()
    return redirect('candidate_list')

def toggle_favorite(request, pk):
    cand = get_object_or_404(Candidate, pk=pk)
    cand.is_favorite = not cand.is_favorite
    cand.save()
    return redirect('candidate_list')
