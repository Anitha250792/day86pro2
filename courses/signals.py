# courses/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import StudentProfile, InstructorProfile, User

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_profile_on_user_creation(sender, instance, created, **kwargs):
    """
    When a User is created, create a StudentProfile or InstructorProfile
    depending on instance.role.
    """
    if not created:
        return

    if instance.role == User.STUDENT:
        StudentProfile.objects.create(user=instance)
    elif instance.role == User.INSTRUCTOR:
        InstructorProfile.objects.create(user=instance)
