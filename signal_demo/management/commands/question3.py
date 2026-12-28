from uuid import uuid4

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from signal_demo.models import ActivityLog, Student


class DemoRollback(Exception):
    """Force rollback without masking genuine database errors."""


class Command(BaseCommand):
    help = "Verify that the synchronous post_save write shares the caller's transaction."

    def handle(self, *args, **options):
        name = uuid4().hex
        email = f"{name}@example.com"
        students = Student.objects.filter(email=email)
        logs = ActivityLog.objects.filter(message=f"Student {name} registered")

        def verify(stage, expected):
            counts = students.count(), logs.count()
            self.stdout.write(f"{stage}: students={counts[0]}, logs={counts[1]}")
            if counts != expected:
                raise CommandError(f"Expected {expected}, got {counts}")

        verify("Before", (0, 0))
        try:
            with transaction.atomic():
                # Only the post_save receiver writes to ActivityLog.
                Student.objects.create(name=name, email=email)
                verify("Inside transaction", (1, 1))
                raise DemoRollback()
        except DemoRollback:
            verify("After rollback", (0, 0))
        self.stdout.write("Verified: both writes rolled back together.")
