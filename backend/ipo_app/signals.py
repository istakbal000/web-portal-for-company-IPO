from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import UserProfile


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        # Type ignore to suppress linter warnings
        UserProfile.objects.create(user=instance)  # type: ignore


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance, 'userprofile'):
        # Type ignore to suppress linter warnings
        instance.userprofile.save()  # type: ignore