"""
Question 1: By default, are Django signals executed synchronously or asynchronously?

ANSWER: Django signals are executed SYNCHRONOUSLY by default.
This means the signal handler runs in the same flow as the caller,
and the caller WAITS for all handlers to finish before continuing.

PROOF: We measure time — if signals were async, total time ≈ sender time.
If sync, total time ≈ sender time + handler time.
"""

import time
import django
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'accuknox_assignment.settings')
django.setup()

from django.dispatch import Signal, receiver

my_signal = Signal()

# This handler sleeps for 2 seconds — if sync, main code will wait
@receiver(my_signal)
def slow_handler(sender, **kwargs):
    print(f"  [Handler] Started at {time.strftime('%H:%M:%S')}")
    time.sleep(2)  # Simulate slow work
    print(f"  [Handler] Finished at {time.strftime('%H:%M:%S')}")


if __name__ == "__main__":
    print(f"[Sender] Sending signal at {time.strftime('%H:%M:%S')}")
    start = time.time()

    my_signal.send(sender=None)  # Send signal

    elapsed = time.time() - start
    print(f"[Sender] Resumed after signal. Elapsed: {elapsed:.2f}s")

    # CONCLUSION:
    # If elapsed >= 2 seconds → signal was SYNCHRONOUS (sender waited for handler)
    # If elapsed ≈ 0 seconds → signal was asynchronous
    if elapsed >= 2:
        print("\n✅ CONCLUSION: Signal is SYNCHRONOUS — sender waited for handler to complete.")
    else:
        print("\n❌ Signal appears asynchronous.")
