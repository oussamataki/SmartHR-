from django.db import models
from candidates.models import Candidate

class Interview(models.Model):
    TYPE_CHOICES = [
        ('RH', 'Entretien RH'),
        ('TECH', 'Entretien Technique'),
        ('BOTH', 'RH + Technique'),
        ('FINAL', 'Entretien Final'),
    ]
    
    MODE_CHOICES = [
        ('REMOTE', 'Distanciel (Visio)'),
        ('ONSITE', 'Présentiel'),
    ]
    
    STATUS_CHOICES = [
        ('PLANNED', 'Planifié'),
        ('DONE', 'Terminé'),
        ('CANCELLED', 'Annulé'),
    ]

    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name='interviews')
    date_time = models.DateTimeField()
    interview_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='RH')
    mode = models.CharField(max_length=10, choices=MODE_CHOICES, default='REMOTE')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PLANNED')
    message = models.TextField(blank=True, null=True, help_text="Message envoyé au candidat")
    location = models.CharField(max_length=200, blank=True, null=True, default="Google Meet/Bureau")
    reminder_sent = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_interview_type_display()} - {self.candidate} le {self.date_time}"
