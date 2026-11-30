import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.getcwd())

ALLOCATED_MARKS = 4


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

            # Create a mix of completed and pending todos
            completed_todo = Todo.objects.create(title='Completed Task', completed=True)
            pending_todo = Todo.objects.create(title='Pending Task', completed=False)

            try:
                filter_url = reverse('todo_filter')
            except Exception as e:
                return {
                    'result': 'failed',
                    'score': 0,
                    'message': f'Could not resolve todo_filter URL: {e}',
                }

            # --- Test 1: status=completed shows only completed todos ---
            resp = client.get(filter_url + '?status=completed')
            content = resp.content.decode('utf-8')
            if 'Completed Task' not in content:
                failures.append('Filter status=completed did not include completed todo.')
            if 'Pending Task' in content:
                failures.append('Filter status=completed incorrectly included pending todo.')

            # --- Test 2: status=pending shows only pending todos ---
            resp = client.get(filter_url + '?status=pending')
            content = resp.content.decode('utf-8')
            if 'Pending Task' not in content:
                failures.append('Filter status=pending did not include pending todo.')
            if 'Completed Task' in content:
                failures.append('Filter status=pending incorrectly included completed todo.')

            # --- Test 3: status=all (or missing) shows all todos ---
            resp = client.get(filter_url + '?status=all')
            content = resp.content.decode('utf-8')
            if 'Completed Task' not in content or 'Pending Task' not in content:
                failures.append('Filter status=all did not include all todos.')

            resp = client.get(filter_url)
            content = resp.content.decode('utf-8')
            if 'Completed Task' not in content or 'Pending Task' not in content:
                failures.append('Filter with no status did not include all todos.')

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
                    'Todo filtering works correctly: status=completed shows only '
                    'completed, status=pending shows only pending, and all/no '
                    'status shows all todos.'
                ),
            }
        finally:
            runner.teardown_databases(old_config)
            teardown_test_environment()
    except Exception as e:
        return {'result': 'failed', 'score': 0, 'message': str(e)}
