"""
Script to create Django superuser (admin)
Run this file: python create_admin.py
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.contrib.auth.models import User

# Create superuser
username = 'admin'
email = 'admin@rsshoes.com'
password = 'raza098'

if User.objects.filter(username=username).exists():
    print(f"User '{username}' already exists!")
    user = User.objects.get(username=username)
    user.set_password(password)
    user.is_staff = True
    user.is_superuser = True
    user.save()
    print(f"Password updated for user '{username}'")
else:
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f"Superuser '{username}' created successfully!")

print("\n" + "="*50)
print("Admin Login Credentials:")
print("="*50)
print(f"Username: {username}")
print(f"Password: {password}")
print(f"Email: {email}")
print("="*50)
print("\nAccess admin panel at: http://127.0.0.1:8000/admin/")
