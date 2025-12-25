from django.core.management.base import BaseCommand
from django.utils import timezone
from django.core.mail import send_mail
from interviews.models import Interview
from datetime import timedelta
import os

class Command(BaseCommand):
    help = 'Envoie un email de rappel aux RH pour les entretiens prevus dans moins de 24h'

    def handle(self, *args, **kwargs):
        now = timezone.now()
        tomorrow = now + timedelta(days=1)
        
        # Trouver les entretiens dans les 24h a venir, non rappeles
        upcoming = Interview.objects.filter(
            status='PLANNED',
            reminder_sent=False,
            date_time__gte=now,
            date_time__lte=tomorrow
        )
        
        count = upcoming.count()
        self.stdout.write(f"Trouve {count} entretiens a rappeler.")
        
        for interview in upcoming:
            try:
                subject = f"RAPPEL: Entretien demain - {interview.candidate.first_name} {interview.candidate.last_name}"
                message = f"""Bonjour RH,

Ceci est un rappel automatique.

Vous avez un entretien prévu DEMAIN (ou dans les 24h) :
- Candidat : {interview.candidate.first_name} {interview.candidate.last_name}
- Date : {interview.date_time.strftime('%d/%m/%Y à %H:%M')}
- Type : {interview.get_interview_type_display()}
- Support : {interview.get_mode_display()}
- Contact : {interview.candidate.email} / {interview.candidate.phone}

Bon courage !
SmartHR Bot 🤖
"""
                recipient = os.getenv('EMAIL_HOST_USER') or "oussamataki366@gmail.com"
                
                send_mail(
                    subject=subject,
                    message=message,
                    from_email="oussamataki366@gmail.com",
                    recipient_list=[recipient],
                    fail_silently=False
                )
                
                interview.reminder_sent = True
                interview.save()
                self.stdout.write(self.style.SUCCESS(f"Rappel envoye pour {interview.candidate.first_name}"))
                
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Erreur envoi rappel {interview.id}: {e}"))
