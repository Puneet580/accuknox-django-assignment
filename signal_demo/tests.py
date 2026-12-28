from django.core.management import call_command
from django.test import SimpleTestCase, TransactionTestCase

from .models import ActivityLog, Student


class DispatchTests(SimpleTestCase):
    def test_waits_for_receiver(self):
        call_command("question1")

    def test_follows_caller_thread(self):
        call_command("question2")


class TransactionTests(TransactionTestCase):
    def test_rollback(self):
        call_command("question3")
        self.assertFalse(Student.objects.exists())
        self.assertFalse(ActivityLog.objects.exists())

    def test_autocommit_and_update(self):
        student = Student.objects.create(name="Aman", email="aman@example.com")
        student.name = "Aman Sharma"
        student.save()
        self.assertEqual(ActivityLog.objects.get().message, "Student Aman registered")
