import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smarthr.settings')
django.setup()

from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@smarthr.com', 'admin')
    print("Superuser 'admin' created with password 'admin'.")
else:
    print("User 'admin' already exists.")
