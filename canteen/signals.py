from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import StudentProfile


@receiver(post_save, sender=User)
def create_student_profile(sender, instance, created, **kwargs):
    """Create a StudentProfile when a new User is created (if not staff)"""
    if created and not instance.is_staff:
        StudentProfile.objects.get_or_create(user=instance)


@receiver(post_save, sender=User)
def save_student_profile(sender, instance, **kwargs):
    """Save the StudentProfile when the User is saved"""
    if not instance.is_staff:
        StudentProfile.objects.get_or_create(user=instance)
