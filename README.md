# Yuvro Todo Django

A simple Django-based Todo application for ERP feature development. This starter codebase contains intentional bugs for candidates to fix.

## Architecture Overview

- Django project named `yuvro_todo` with a single app `todos`.
- Models: `Todo` with fields `title`, `completed`, `created_at`.
- Views: Function-based views for listing, creating, toggling completion, and filtering todos.
- Templates: Basic HTML templates for the todo list and creation form.
- Database: SQLite (default for development).

## How to Run Locally

1. Ensure Python 3.8+ is installed.
2. Install dependencies: `pip install -r requirements.txt`
3. Apply migrations: `python manage.py migrate`
4. Run the development server: `python manage.py runserver 0.0.0.0:8000`
5. Access the app at `http://localhost:8000/`

## Instructions for Candidates

You are tasked with fixing three bugs in the Todo application:

1. **Fix Todo Completion Toggle**: The toggle view currently does not update the `completed` status. Fix it so that toggling changes the status.
2. **Fix Todo Filtering by Status**: The filter view incorrectly filters todos. Fix it to correctly filter by `completed` status (e.g., `/filter/?status=completed` should show only completed todos).
3. **Fix Todo Creation Validation**: The creation view allows empty titles and titles longer than 100 characters. Add validation to reject such inputs and show appropriate error messages.

After making changes, run the tests to verify your fixes: `python manage.py test`

## Project Structure

```
.
├── manage.py
├── requirements.txt
├── yuvro_todo/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── todos/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── tests.py
    ├── migrations/
    │   └── __init__.py
    └── templates/
        └── todos/
            ├── todo_list.html
            └── todo_form.html
```
