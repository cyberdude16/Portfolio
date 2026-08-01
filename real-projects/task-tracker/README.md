# Task Tracker CLI

A task manager that runs in the terminal. Your tasks persist to a JSON file
(atomic writes — no corruption risk), and everything is covered by unit tests.

This project was built deliberately **without AI** as a learning exercise:
it teaches data modeling, persistence, CLI design, error handling, and testing.

## Features

- Add, list (with status filter), start, complete, and delete tasks
- Tasks stored in a human-readable JSON file
- Safe atomic writes (`os.replace`)
- Strict validation (empty titles and bad statuses are rejected)
- Unit tests for the model, storage, and CLI layers

## Usage

```bash
python -m task_tracker add "Write Upwork proposal"
python -m task_tracker list
python -m task_tracker list in-progress
python -m task_tracker start <task-id>
python -m task_tracker complete <task-id>
python -m task_tracker delete <task-id>
```

Use `--file my-other.json` to point at a different data file.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Why this builds real skills

| Layer | What you practice |
| --- | --- |
| `models.py` | Dataclasses, validation, object design |
| `store.py` | Persistence, file I/O, atomic writes |
| `cli.py` | `argparse`, command dispatch, user-facing output |
| `tests/` | Test design, isolation with temp files |

## Ideas to extend it yourself

- Due dates and sorting by due date
- `search` command matching titles
- Export to CSV
- A `--color` option for status marks
