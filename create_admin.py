import os
import django

def create_admin():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'doze.settings')
    django.setup()
    
    from main.models import User
    
    username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
    email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@doze.com')
    password = os.environ.get('DJANGO_SUPERUSER_PASSWORD')
    
    if not password:
        print("DJANGO_SUPERUSER_PASSWORD environment variable is not set. Skipping superuser creation.")
        return
        
    if User.objects.filter(username=username).exists():
        print(f"Superuser '{username}' already exists. Skipping creation.")
    else:
        User.objects.create_superuser(
            username=username,
            email=email,
            password=password,
            role='Provider',
            is_approved=True
        )
        print(f"Superuser '{username}' created successfully!")

if __name__ == '__main__':
    create_admin()
