"""
Question 2: Do Django signals run in the same thread as the caller?

ANSWER: YES — Django signals run in the same thread as the caller by default.

PROOF: We compare thread IDs of the sender and the signal handler.
If they match → same thread.
"""

import threading
import django
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'accuknox_assignment.settings')
django.setup()

from django.dispatch import Signal, receiver

thread_signal = Signal()

handler_thread_id = None  # Will be set inside the handler


@receiver(thread_signal)
def thread_check_handler(sender, **kwargs):
    global handler_thread_id
    handler_thread_id = threading.get_ident()
    print(f"  [Handler] Running in thread ID: {handler_thread_id}")


if __name__ == "__main__":
    sender_thread_id = threading.get_ident()
    print(f"[Sender]  Running in thread ID: {sender_thread_id}")

    thread_signal.send(sender=None)

    print(f"\n[Result] Sender thread ID  : {sender_thread_id}")
    print(f"[Result] Handler thread ID : {handler_thread_id}")

    if sender_thread_id == handler_thread_id:
        print("\n✅ CONCLUSION: Signal handler ran in the SAME thread as the caller.")
    else:
        print("\n❌ Different threads — signal ran in a separate thread.")
