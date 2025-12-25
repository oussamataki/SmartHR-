from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from .models import Interview
from candidates.models import Candidate
from django.core.mail import send_mail
from django.utils.dateparse import parse_datetime


def generate_professional_email(candidate, date_time, mode, location_detail, itype_display):
    """
    Constructs a professional email content.
    """
    mode_text = "en visioconférence" if mode == 'REMOTE' else "dans nos locaux"
    location_info = f"Lien Google Meet : {location_detail}" if mode == 'REMOTE' else f"Adresse : {location_detail}"
    
    subject = f"Invitation à un entretien {itype_display} - {candidate.first_name} {candidate.last_name}"
    
    body = f"""Bonjour {candidate.first_name},

Suite à l'étude de votre candidature, nous sommes ravis de vous informer que votre profil a retenu toute notre attention.

Nous souhaiterions vous inviter à un {itype_display} qui se déroulera {mode_text}.

📅 Date et Heure : {date_time.strftime('%d/%m/%Y à %H:%M')}
📍 Lieu / Lien : {location_info}

Merci de bien vouloir confirmer votre disponibilité par retour de mail.
Dans l'attente de vous rencontrer, nous vous souhaitons une excellente journée.

Cordialement,

L'équipe Recrutement
SmartHR
"""
    return subject, body

def schedule_interview(request):
    if request.method == 'POST':
        candidate_id = request.POST.get('candidate')
        date_str = request.POST.get('date_time')
        itype = request.POST.get('type')
        mode = request.POST.get('mode')
        location_detail = request.POST.get('location_detail') or ('Google Meet' if mode == 'REMOTE' else 'Bureau Principal')
        
        date_time = parse_datetime(date_str)
        
        try:
            print(f"DEBUG: Processing scheduling for candidate ID {candidate_id}")
            cand = Candidate.objects.get(pk=candidate_id)
            print(f"DEBUG: Candidate found: {cand.first_name} {cand.last_name} ({cand.email})")
            
            interview = Interview.objects.create(
                candidate=cand,
                date_time=date_time,
                interview_type=itype,
                mode=mode,
                location=location_detail,
                message="" 
            )
            print("DEBUG: Interview object created.")
            
            # Generate Email
            itype_display = dict(Interview.TYPE_CHOICES).get(itype, 'Entretien')
            subject, email_content = generate_professional_email(cand, date_time, mode, location_detail, itype_display)
            
            interview.message = email_content
            interview.save()
            
            # Send Email
            if cand.email:
                print(f"DEBUG: Attempting to send email to {cand.email}...")
                send_mail(
                    subject=subject,
                    message=email_content,
                    from_email="oussamataki366@gmail.com",
                    recipient_list=[cand.email],
                    fail_silently=False 
                )
                print(f"DEBUG: Email SENT successfully to {cand.email}")
            else:
                print("DEBUG: Candidate has NO EMAIL. Skipping send.")
                
        except Exception as e:
            print(f"ERROR inside schedule_interview: {e}")
            import traceback
            traceback.print_exc()
            
        return redirect('candidate_list')

    candidates = Candidate.objects.all()
    return render(request, 'interviews/schedule.html', {'candidates': candidates})

def calendar_view(request):
    interviews = Interview.objects.order_by('date_time')
    return render(request, 'interviews/calendar.html', {'interviews': interviews})

def get_events(request):
    # Json endpoint for FullCalendar
    interviews = Interview.objects.all()
    events = []
    for i in interviews:
        events.append({
            'title': f"{i.candidate.first_name} {i.candidate.last_name}",
            'start': i.date_time.isoformat(),
            'description': i.get_interview_type_display(),
            'color': '#3788d8' if i.status == 'PLANNED' else '#28a745'
        })
    return JsonResponse(events, safe=False)

def interview_list(request):
    interviews = Interview.objects.all().order_by('-date_time')
    return render(request, 'interviews/list.html', {'interviews': interviews})

def delete_interview(request, pk):
    interview = get_object_or_404(Interview, pk=pk)
    
    # Optional: Send cancellation email
    if interview.candidate.email:
        try:
            send_mail(
                subject=f"Annulation Entretien - {interview.candidate.first_name} {interview.candidate.last_name}",
                message=f"Bonjour,\n\nL'entretien prévu le {interview.date_time} a été annulé.\n\nCordialement,\nSmartHR",
                from_email="oussamataki366@gmail.com",
                recipient_list=[interview.candidate.email],
                fail_silently=True
            )
        except:
            pass
            
    interview.delete()
    return redirect('interview_list')
