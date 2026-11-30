import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.getcwd())

ALLOCATED_MARKS = 3


def evaluate():
    try:
        import django
        try:
            django.setup()
        except Exception:
            pass

        from django.test.utils import setup_test_environment, teardown_test_environment
        from django.test.runner import DiscoverRunner
        from django.test import Client
        from django.urls import reverse

        from todos.models import Todo

        setup_test_environment()
        runner = DiscoverRunner(verbosity=0, interactive=False)
        old_config = runner.setup_databases()

        try:
            client = Client()
            failures = []

            # --- Test 1: Toggle flips completed from False -> True ---
            todo = Todo.objects.create(title='Toggle Me', completed=False)
            try:
                url = reverse('todo_toggle', args=[todo.pk])
            except Exception as e:
                return {
                    'result': 'failed',
                    'score': 0,
                    'message': f'Could not resolve todo_toggle URL: {e}',
                }
            resp = client.get(url)
            todo.refresh_from_db()
            if not todo.completed:
                failures.append(
                    'Toggling a pending todo did not set completed=True '
                    f'(status code {resp.status_code}).'
                )

            # --- Test 2: Repeated toggle alternates state ---
            resp = client.get(url)
            todo.refresh_from_db()
            if todo.completed:
                failures.append(
                    'Second toggle did not flip completed back to False.'
                )

            # --- Test 3: Toggle does not alter other fields ---
            original_title = todo.title
            original_created = todo.created_at
            client.get(url)
            todo.refresh_from_db()
            if todo.title != original_title:
                failures.append('Toggling altered the title field.')
            if todo.created_at != original_created:
                failures.append('Toggling altered the created_at field.')

            # --- Test 4: Toggling a non-existent todo returns 404 ---
            missing_url = reverse('todo_toggle', args=[999999])
            resp_missing = client.get(missing_url)
            if resp_missing.status_code != 404:
                failures.append(
                    'Toggling a non-existent todo should return 404, got '
                    f'{resp_missing.status_code}.'
                )

            if failures:
                return {
                    'result': 'failed',
                    'score': 0,
                    'message': ' '.join(failures),
                }

            return {
                'result': 'passed',
                'score': ALLOCATED_MARKS,
                'message': (
                    'Todo completion toggle works correctly: flips state, '
                    'alternates on repeated toggles, preserves other fields, '
                    'and returns 404 for missing todos.'
                ),
            }
        finally:
            runner.teardown_databases(old_config)
            teardown_test_environment()
    except Exception as e:
        return {'result': 'failed', 'score': 0, 'message': str(e)}
