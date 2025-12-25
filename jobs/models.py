from django.db import models

class JobPost(models.Model):
    title = models.CharField(max_length=200, verbose_name="Intitulé du poste")
    description = models.TextField(verbose_name="Description du poste")
    skills_required = models.TextField(verbose_name="Compétences requises", help_text="Séparez les compétences par des virgules")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
