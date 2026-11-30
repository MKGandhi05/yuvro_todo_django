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

            try:
                create_url = reverse('todo_create')
            except Exception as e:
                return {
                    'result': 'failed',
                    'score': 0,
                    'message': f'Could not resolve todo_create URL: {e}',
                }

            initial_count = Todo.objects.count()

            # --- Test 1: Empty title rejected with error message ---
            resp = client.post(create_url, {'title': ''})
            if Todo.objects.count() != initial_count:
                failures.append('Empty title was accepted and a Todo was created.')
            content = resp.content.decode('utf-8').lower()
            if 'title cannot be empty' not in content and 'error' not in content:
                failures.append('Empty title was rejected but no error message was displayed.')

            # --- Test 2: Whitespace-only title rejected ---
            resp = client.post(create_url, {'title': '   '})
            if Todo.objects.count() != initial_count:
                failures.append('Whitespace-only title was accepted and a Todo was created.')
            content = resp.content.decode('utf-8').lower()
            if 'title cannot be empty' not in content and 'error' not in content:
                failures.append('Whitespace-only title was rejected but no error message was displayed.')

            # --- Test 3: Title > 100 chars rejected ---
            long_title = 'a' * 101
            resp = client.post(create_url, {'title': long_title})
            if Todo.objects.count() != initial_count:
                failures.append('Title longer than 100 characters was accepted and a Todo was created.')
            content = resp.content.decode('utf-8').lower()
            if 'title cannot exceed 100 characters' not in content and 'error' not in content:
                failures.append('Long title was rejected but no error message was displayed.')

            # --- Test 4: Valid title accepted and redirects ---
            valid_title = 'Valid Todo'
            resp = client.post(create_url, {'title': valid_title})
            if Todo.objects.count() != initial_count + 1:
                failures.append('Valid title was not saved.')
            else:
                if not Todo.objects.filter(title=valid_title).exists():
                    failures.append('Valid title was saved with incorrect content.')
            if resp.status_code not in (301, 302):
                failures.append(
                    f'Valid creation did not redirect (status {resp.status_code}).'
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
                    'Todo creation validation works correctly: empty and '
                    'whitespace-only titles are rejected with error messages, '
                    'titles over 100 characters are rejected, and valid titles '
                    'are saved and redirect.'
                ),
            }
        finally:
            runner.teardown_databases(old_config)
            teardown_test_environment()
    except Exception as e:
        return {'result': 'failed', 'score': 0, 'message': str(e)}
