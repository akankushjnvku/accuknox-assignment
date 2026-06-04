# AccuKnox Django Trainee Assignment

## Project Structure

```
accuknox_assignment/
├── accuknox_assignment/        # Django project settings
├── signals_demo/               # Django Signals questions (Q1, Q2, Q3)
│   ├── models.py               # MyModel for Q3 DB transaction test
│   ├── q1_synchronous.py       # Q1: Signals are synchronous
│   ├── q2_same_thread.py       # Q2: Signals run in same thread
│   └── q3_same_transaction.py  # Q3: Signals run in same DB transaction
└── custom_classes/
    └── rectangle.py            # Custom iterable Rectangle class
```

## Setup

```bash
pip install django
cd accuknox_assignment
python manage.py migrate
```

## Running the Solutions

```bash
# From accuknox_assignment/ directory:

# Q1 - Synchronous signals
python signals_demo/q1_synchronous.py

# Q2 - Same thread
python signals_demo/q2_same_thread.py

# Q3 - Same DB transaction
python signals_demo/q3_same_transaction.py

# Custom Rectangle class
python custom_classes/rectangle.py
```

---

## Answers Summary

### Topic: Django Signals

**Q1: Are Django signals synchronous or asynchronous by default?**

**SYNCHRONOUS.** The signal sender blocks and waits for all handlers to complete before continuing. Proof: a handler with `time.sleep(2)` causes the sender's elapsed time to be ≥ 2 seconds.

**Q2: Do Django signals run in the same thread as the caller?**

**YES.** `threading.get_ident()` returns the same thread ID in both the sender and handler, confirming they share the same thread.

**Q3: Do Django signals run in the same database transaction as the caller?**

**YES.** When a `post_save` handler raises an exception inside `transaction.atomic()`, the entire transaction — including the original `save()` — is rolled back. The object does not persist in the DB, proving the signal shares the caller's transaction.

---

### Topic: Custom Classes in Python

**Rectangle class** implements `__iter__` using Python's generator (`yield`), first yielding `{'length': <value>}` then `{'width': <value>}`.
