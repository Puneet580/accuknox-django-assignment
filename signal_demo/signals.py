from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Student, ActivityLog


@receiver(post_save, sender=Student)
def create_activity_log(sender, instance, created, **kwargs):

    if created:

        ActivityLog.objects.create(
            message=f"Student {instance.name} registered"
        )

        print("Activity log created successfully")