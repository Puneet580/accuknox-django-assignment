import time

from django.core.management.base import BaseCommand, CommandError
from django.dispatch import Signal, receiver


# Create a custom Django signal
test_signal = Signal()


# Register a receiver
@receiver(test_signal)
def my_receiver(sender, **kwargs):

    print("2. Receiver started")

    # Simulate a time-consuming operation
    time.sleep(5)

    print("3. Receiver completed")

    return "Completed"


class Command(BaseCommand):

    help = "Prove that Django signals execute synchronously"

    def handle(self, *args, **options):

        print("1. Before sending signal")

        start_time = time.perf_counter()

        response = test_signal.send(sender=self.__class__)

        elapsed_time = time.perf_counter() - start_time

        print("4. After sending signal")

        print(f"Execution time: {elapsed_time:.2f} seconds")

        # Verify receiver completion and execution time
        if (
            elapsed_time < 5
            or response != [(my_receiver, "Completed")]
        ):
            raise CommandError("Signal verification failed")

        self.stdout.write(
            self.style.SUCCESS(
                "Verified: Django signal executed synchronously."
            )
        )