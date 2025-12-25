from django.db import models

class Candidate(models.Model):
    first_name = models.CharField(max_length=100, blank=True, null=True)
    last_name = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    
    profile = models.CharField(max_length=100, blank=True, null=True, help_text="Ex: Data Scientist, Developer")
    skills = models.TextField(blank=True, null=True)
    experience = models.TextField(blank=True, null=True, help_text="Années d'expérience ou résumé")
    
    cv_file = models.FileField(upload_to='cvs/')
    raw_text = models.TextField(blank=True, null=True, help_text="Contenu extrait via OCR")
    
    ml_score = models.FloatField(default=0.0) # Score temporaire pour le tri courant
    is_favorite = models.BooleanField(default=False)
    
    # Clustering (New Fields for Data Science Module)
    cluster_id = models.IntegerField(null=True, blank=True, help_text="Groupe d'appartenance (0-2)")
    cluster_label = models.CharField(max_length=100, null=True, blank=True, help_text="Etiquette du cluster (ex: Tech, Sales...)")
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.profile})"
