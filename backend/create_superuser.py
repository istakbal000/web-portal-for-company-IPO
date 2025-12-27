import os
import sys
import django
from django.contrib.auth import get_user_model

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Set the Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ipo_portal.settings')

# Setup Django
django.setup()

# Get or create superuser
User = get_user_model()
try:
    # Try to get existing user
    user = User.objects.get(username='Istakbalhussa')
    print('User already exists')
except User.DoesNotExist:
    # If user doesn't exist, create superuser
    user = User.objects.create_superuser(
        username='Istakbalhussa',
        email='istakbal.hussain@example.com',
        password='Istakbal@123'
    )
    print('Superuser created successfully')

# Update the UserProfile for the user to have admin role
from ipo_app.models import UserProfile
# Type ignore to suppress linter warnings
try:
    profile = user.userprofile  # This should exist due to the signal
    profile.role = 'admin'
    profile.save()
    print('Admin profile updated for user')
except Exception:
    # If for some reason the profile doesn't exist, create it
    profile = UserProfile.objects.create(user=user, role='admin')  # type: ignore
    print('Admin profile created for user')