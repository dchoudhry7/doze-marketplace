import os
import django

def create_admin():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'doze.settings')
    django.setup()
    
    from main.models import User
    
    # Diagnostic logs
    from django.conf import settings
    db_engine = settings.DATABASES['default']['ENGINE']
    print(f"[SUPERUSER SCRIPT] Database engine in use: {db_engine}")
    if 'sqlite3' in db_engine:
        print("[SUPERUSER SCRIPT] WARNING: Using SQLite database on Render! Database changes may be lost on redeploy/restart.")

    username = os.environ.get('DJANGO_SUPERUSER_USERNAME') or \
               os.environ.get('SUPERUSER_USERNAME') or \
               os.environ.get('ADMIN_USERNAME') or \
               os.environ.get('username') or \
               'admin'
               
    email = os.environ.get('DJANGO_SUPERUSER_EMAIL') or \
            os.environ.get('SUPERUSER_EMAIL') or \
            os.environ.get('ADMIN_EMAIL') or \
            os.environ.get('email') or \
            'admin@doze.com'
            
    password = os.environ.get('DJANGO_SUPERUSER_PASSWORD') or \
               os.environ.get('SUPERUSER_PASSWORD') or \
               os.environ.get('ADMIN_PASSWORD') or \
               os.environ.get('password')
    
    if not password:
        print("[SUPERUSER SCRIPT] Error: No password environment variable found! (Checked DJANGO_SUPERUSER_PASSWORD, SUPERUSER_PASSWORD, ADMIN_PASSWORD, password). Skipping superuser creation/update.")
        return
    else:
        print(f"[SUPERUSER SCRIPT] Password found. Proceeding with user: {username}")

        
    if User.objects.filter(username=username).exists():
        print(f"User '{username}' already exists. Updating credentials/status...")
        user = User.objects.get(username=username)
        user.set_password(password)
        user.email = email
        user.is_staff = True
        user.is_superuser = True
        user.is_approved = True
        user.role = 'Provider'
        user.save()
        print(f"User '{username}' updated successfully!")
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
