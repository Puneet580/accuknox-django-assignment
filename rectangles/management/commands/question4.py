from django.core.management.base import BaseCommand

from rectangles.rectangle import Rectangle


class Command(BaseCommand):
    help = "Iterate over a rectangle in length, width order."

    def handle(self, *args, **options):
        for dimension in Rectangle(10, 5):
            self.stdout.write(str(dimension))
