"""
Question 3: By default, do Django signals run in the same database transaction as the caller?

ANSWER: YES — Django signals run in the same database transaction as the caller by default.

PROOF STRATEGY:
- We wrap a save() inside transaction.atomic()
- In the post_save signal handler, we intentionally raise an exception
- If signals share the same transaction → the entire transaction (including the save) rolls back
- If signals had a separate transaction → the save would persist despite the handler exception

We check if the object exists in DB after the transaction fails.
If it does NOT exist → rollback happened → same transaction. ✅
"""

import django
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'accuknox_assignment.settings')
django.setup()

from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver
from signals_demo.models import MyModel


@receiver(post_save, sender=MyModel)
def raise_exception_in_handler(sender, instance, **kwargs):
    print(f"  [Handler] post_save fired for: {instance.name}")
    print(f"  [Handler] Now raising an IntentionalError to test transaction scope...")
    raise Exception("IntentionalError: Proving signal shares transaction with caller")


if __name__ == "__main__":
    # Make sure DB is migrated
    from django.db import connection
    with connection.schema_editor() as schema_editor:
        try:
            schema_editor.create_model(MyModel)
        except Exception:
            pass  # Table may already exist

    print("[Test] Starting atomic transaction block...")
    try:
        with transaction.atomic():
            obj = MyModel(name="TestObject")
            print(f"[Sender] Saving MyModel instance: '{obj.name}'")
            obj.save()  # This triggers post_save → handler → exception
            print("[Sender] This line should NOT be reached")
    except Exception as e:
        print(f"\n[Caught Exception] {e}")

    # Now check if the object was saved to DB
    count = MyModel.objects.filter(name="TestObject").count()
    print(f"\n[DB Check] Objects with name='TestObject' in DB: {count}")

    if count == 0:
        print("\n✅ CONCLUSION: Object was NOT saved — transaction rolled back.")
        print("   This proves the signal handler runs in the SAME DB transaction as the caller.")
    else:
        print("\n❌ Object was saved despite exception — signals use separate transaction.")
