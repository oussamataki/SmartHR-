import os
import django
from django.conf import settings
from django.core.mail import send_mail

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smarthr.settings')
django.setup()

def send_test_email():
    recipient = "oussamataki400@gmail.com"
    print(f"Tentative d'envoi d'email à {recipient}...")
    print(f"Configuration SMTP: {settings.EMAIL_HOST}:{settings.EMAIL_PORT}")
    print(f"Utilisateur: {settings.EMAIL_HOST_USER}")
    
    try:
        send_mail(
            subject="Test de connexion SmartHR 🚀",
            message="Si vous lisez ceci, c'est que la configuration email de SmartHR fonctionne parfaitement !",
            from_email="oussamataki366@gmail.com",
            recipient_list=[recipient],
            fail_silently=False,
        )
        print("SUCCES : Email envoye avec succes !")
    except Exception as e:
        print(f"ERREUR : L'envoi a echoue.\n{e}")

if __name__ == "__main__":
    send_test_email()
