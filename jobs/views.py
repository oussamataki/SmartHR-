from django.shortcuts import render, redirect, get_object_or_404
from .models import JobPost
from candidates.models import Candidate
from ml.cv_vectorizer import rank_candidates # Using existing ML engine

def job_list(request):
    jobs = JobPost.objects.all().order_by('-created_at')
    return render(request, 'jobs/list.html', {'jobs': jobs})

def job_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        desc = request.POST.get('description')
        skills = request.POST.get('skills')
        
        JobPost.objects.create(
            title=title,
            description=desc,
            skills_required=skills
        )
        return redirect('job_list')
        
    return render(request, 'jobs/create.html')

def job_detail(request, pk):
    job = get_object_or_404(JobPost, pk=pk)
    
    # AI MATCHING LOGIC
    # We construct a query from the job description and skills
    query = f"{job.title} {job.skills_required} {job.skills_required} {job.description}"
    
    # Get all candidates
    candidates = list(Candidate.objects.all())
    
    # Rank them
    match_results = rank_candidates(candidates, query)
    
    # Filter only those with score > 0 to be relevant
    recommended = [c for c in match_results if c.ml_score > 10] 
    
    return render(request, 'jobs/detail.html', {
        'job': job, 
        'candidates': recommended
    })

def job_edit(request, pk):
    job = get_object_or_404(JobPost, pk=pk)
    if request.method == 'POST':
        job.title = request.POST.get('title')
        job.description = request.POST.get('description')
        job.skills_required = request.POST.get('skills')
        job.save()
        return redirect('job_detail', pk=pk)
        
    return render(request, 'jobs/edit.html', {'job': job})

def job_delete(request, pk):
    job = get_object_or_404(JobPost, pk=pk)
    job.delete()
    return redirect('job_list')
