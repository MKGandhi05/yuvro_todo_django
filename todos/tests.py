from django.test import TestCase, Client
from django.urls import reverse
from .models import Todo


class TodoTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.todo = Todo.objects.create(title='Test Todo', completed=False)

    def test_toggle_completion(self):
        response = self.client.get(reverse('todo_toggle', args=[self.todo.pk]))
        self.todo.refresh_from_db()
        self.assertTrue(self.todo.completed)

    def test_filter_completed(self):
        Todo.objects.create(title='Completed Todo', completed=True)
        response = self.client.get(reverse('todo_filter') + '?status=completed')
        self.assertContains(response, 'Completed Todo')
        self.assertNotContains(response, 'Test Todo')

    def test_create_validation_empty_title(self):
        response = self.client.post(reverse('todo_create'), {'title': ''})
        self.assertEqual(Todo.objects.count(), 1)  # Only the one from setUp
        self.assertContains(response, 'Title cannot be empty')

    def test_create_validation_long_title(self):
        long_title = 'a' * 101
        response = self.client.post(reverse('todo_create'), {'title': long_title})
        self.assertEqual(Todo.objects.count(), 1)
        self.assertContains(response, 'Title cannot exceed 100 characters')
