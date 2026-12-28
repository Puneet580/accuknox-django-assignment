import threading

from concurrent.futures import ThreadPoolExecutor

from django.core.management.base import BaseCommand, CommandError
from django.dispatch import Signal, receiver


# Create a custom Django signal
test_signal = Signal()


# Register a synchronous receiver
@receiver(test_signal)
def my_receiver(sender, **kwargs):

    receiver_id = threading.get_ident()

    print("Receiver thread:", threading.current_thread().name)
    print("Receiver ID:", receiver_id)

    return receiver_id


class Command(BaseCommand):

    help = "Verify that Django signals run in the caller's thread"

    def check_thread(self):

        caller_id = threading.get_ident()

        print("Caller thread:", threading.current_thread().name)
        print("Caller ID:", caller_id)

        responses = test_signal.send(sender=self.__class__)

        if responses != [(my_receiver, caller_id)]:

            raise CommandError(
                "Receiver did not return the caller's thread ID."
            )

        print("Same thread: True")

        return caller_id

    def handle(self, *args, **options):

        print("\nExperiment 1: Main thread")

        main_id = self.check_thread()

        print("\nExperiment 2: Worker thread")

        with ThreadPoolExecutor(max_workers=1) as executor:

            future = executor.submit(self.check_thread)

            worker_id = future.result()

        if main_id == worker_id:

            raise CommandError(
                "Expected two different caller threads."
            )

        self.stdout.write(
            self.style.SUCCESS(
                "\nVerified: Both receivers executed in "
                "their respective caller's thread."
            )
        )