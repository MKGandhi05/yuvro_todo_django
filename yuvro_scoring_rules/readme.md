# Yuvro Scoring Rules

Automated scoring harness for the `yuvro_todo_django` engineering lab.

## Overview

This directory contains the automated tests used to evaluate a candidate's fixes for the three bugs in the Django Todo application.

- `main_test.py` — Entry point. Sets up Django, runs each task test, aggregates scores, and prints a JSON scorecard to stdout.
- `test1.py` — Evaluates Task 1: Fix Todo Completion Toggle (3 marks).
- `test2.py` — Evaluates Task 2: Fix Todo Filtering by Status (4 marks).
- `test3.py` — Evaluates Task 3: Fix Todo Creation Validation (3 marks).

## Scoring

| Task | Description | Marks |
|------|-------------|-------|
| task1 | Fix Todo Completion Toggle | 3 |
| task2 | Fix Todo Filtering by Status | 4 |
| task3 | Fix Todo Creation Validation | 3 |

**Total max score: 10**

## What Each Task Verifies

### Task 1 — Todo Completion Toggle
1. Toggling a pending todo (`completed=False`) sets it to `completed=True`.
2. A second toggle flips it back to `completed=False` (reliable alternation).
3. Toggling does not modify other fields (`title`, `created_at`).
4. Toggling a non-existent todo ID returns HTTP 404 instead of crashing.

### Task 2 — Todo Filtering by Status
1. `?status=completed` shows only completed todos.
2. `?status=pending` shows only pending todos.
3. `?status=all` (and no status) shows all todos.

### Task 3 — Todo Creation Validation
1. Empty title is rejected with an error message.
2. Whitespace-only title is rejected with an error message.
3. Title longer than 100 characters is rejected with an error message.
4. A valid title is saved and the response redirects.

## How to Run Locally

From the project root (where `manage.py` lives):

```bash
python yuvro_scoring_rules/main_test.py
```

The runner will:

1. Auto-detect `DJANGO_SETTINGS_MODULE` by walking the project tree for `settings.py`.
2. Call `django.setup()`.
3. Create an isolated test database via Django's `DiscoverRunner`.
4. Execute each task's `evaluate()` function.
5. Print a combined JSON scorecard and exit with code `0`.

## Output Contract

The runner prints exactly this JSON structure to stdout:

```json
{
  "tasks": {
    "task1": { "result": "passed", "score": 3, "message": "..." },
    "task2": { "result": "passed", "score": 4, "message": "..." },
    "task3": { "result": "passed", "score": 3, "message": "..." }
  },
  "total_score": 10,
  "max_possible_score": 10
}
```

Each task result has:

- `result`: `"passed"` or `"failed"`
- `score`: allocated marks if passed, `0` otherwise
- `message`: human-readable explanation

## Notes

- All exceptions are caught inside `evaluate()` and reported as `failed` with score `0`; the runner never crashes or emits a non-zero exit code.
- Tests use Django's `Client` and `reverse()` to exercise the real URL/view pipeline, so they validate the actual behavior of the candidate's code.
- The test database is created and torn down per run, so no state leaks between runs.
