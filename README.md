# AccuKnox Django Trainee assignment
Puneet Gupta · Python 3.12 · Django 5.2 · SQLite

## Run from the directory containing manage.py
Install uv or use a Python virtual environment with pip install -r requirements.txt. With pip, omit uv sync and the uv run prefix below.

```sh
uv sync --locked
uv run python manage.py migrate
uv run python manage.py question1
uv run python manage.py question2
uv run python manage.py question3
uv run python manage.py question4
uv run python manage.py test
```

## What the commands demonstrate

1. **Synchronous dispatch.** Signal.send() waits for the receiver. The receiver sleeps for five seconds. The caller verifies both elapsed time and the completed return value. Django also supports asynchronous dispatch with asend().
2. **Caller thread.** A regular def receiver invoked via send() runs on the dispatching thread. The command compares thread IDs twice, first on the main thread and then on a worker. This distinguishes waiting for work from executing it on the same thread.
3. **Transaction scope.** A synchronous receiver writing through the same database connection participates in the caller's active transaction. The command creates a Student inside atomic(). Only the post_save receiver in signal_demo/signals.py writes the ActivityLog. Counts for the unique example go from (0, 0) to (1, 1) and back to (0, 0) after a deliberate rollback. Without an outer transaction, default autocommit allows each write to commit independently. A signal alone provides no group rollback guarantee.
4. **Iterable Rectangle.** In rectangles/rectangle.py each call to __iter__ creates a fresh generator. Rectangle(10, 5) yields {'length': 10} followed by {'width': 5}. Both arguments are required integers.

The commands live under each app's management/commands directory. No web server is required. Settings use a temporary process-specific key for local demonstrations.

## Review guide

| Question | Implementation | Expected result |
| --- | --- | --- |
| 1 | [Dispatch timing](signal_demo/management/commands/question1.py) | The receiver completes before step 4. Elapsed time is at least five seconds. |
| 2 | [Thread identity](signal_demo/management/commands/question2.py) | Both runs print `Same thread: True`. The two callers have different IDs. |
| 3 | [Rollback experiment](signal_demo/management/commands/question3.py) and [receiver](signal_demo/signals.py) | Both row counts return to zero. |
| 4 | [Rectangle](rectangles/rectangle.py) and [command](rectangles/management/commands/question4.py) | Two dictionaries appear in the required order. |

### Reproduce from a fresh clone

```sh
git clone https://github.com/Puneet580/accuknox-django-assignment.git
cd accuknox-django-assignment
```

Run the uv commands above here. Alternatively, on macOS or Linux with Python 3.12 and pip, use the following setup.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py test -v 2
```

### How to interpret the checks

The first experiment checks the receiver's returned value as well as the delay. The second uses a worker as a control because a caller can wait for work on another thread. The thread comparison applies to synchronous receivers invoked by send().

In the third experiment, [AppConfig.ready()](signal_demo/apps.py) imports the receiver. It creates a log only when Django reports a newly created student. The command checks both rows **before** forcing rollback, so a missing receiver cannot produce a false pass. Each run uses a fresh identifier. If SQLite reports a missing table, run migrations from the directory containing manage.py.

The [signal tests](signal_demo/tests.py) cover dispatch, thread identity, rollback, and updates without duplicate logs. The [rectangle tests](rectangles/tests.py) check repeat iteration, required arguments, and invalid types. Expect seven tests and an OK result. Django creates a separate test database.

### Rectangle example

```python
from rectangles.rectangle import Rectangle

rect = Rectangle(length=10, width=5)
assert list(rect) == [{"length": 10}, {"width": 5}]
```

The frozen dataclass keeps the dimensions fixed. Runtime validation rejects floats, strings and booleans. Each iteration starts again at length.
