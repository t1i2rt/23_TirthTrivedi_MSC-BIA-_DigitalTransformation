from django.test import TestCase
from django.urls import reverse

from .models import TodoTask


class TodoTaskViewsTests(TestCase):
    def test_create_and_edit_task(self):
        response = self.client.post(
            reverse('task_add'),
            {'title': 'Read Django docs', 'description': 'Review generic views'},
        )

        self.assertRedirects(response, reverse('task_list'))
        task = TodoTask.objects.get(title='Read Django docs')
        response = self.client.post(
            reverse('task_edit', args=[task.pk]),
            {'title': 'Read Django forms', 'description': 'Practice ModelForms'},
        )

        self.assertRedirects(response, reverse('task_list'))
        task.refresh_from_db()
        self.assertEqual(task.title, 'Read Django forms')
        self.assertEqual(task.description, 'Practice ModelForms')

    def test_delete_requires_confirmation_post(self):
        task = TodoTask.objects.create(title='Task to remove')
        url = reverse('task_delete', args=[task.pk])

        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(TodoTask.objects.filter(pk=task.pk).exists())
        response = self.client.post(url)

        self.assertRedirects(response, reverse('task_list'))
        self.assertFalse(TodoTask.objects.filter(pk=task.pk).exists())

    def test_completion_toggle_is_post_only_and_can_be_reversed(self):
        task = TodoTask.objects.create(title='Toggle me')
        url = reverse('task_toggle', args=[task.pk])

        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.post(url)
        task.refresh_from_db()
        self.assertTrue(task.is_completed)
        self.client.post(url)
        task.refresh_from_db()
        self.assertFalse(task.is_completed)

    def test_list_paginates_five_tasks_and_keeps_search_query(self):
        for index in range(7):
            TodoTask.objects.create(
                title=f'Work item {index}',
                description='Project planning' if index < 6 else 'Something else',
            )

        response = self.client.get(reverse('task_list'))

        self.assertEqual(len(response.context['tasks']), 5)
        self.assertEqual(response.context['paginator'].num_pages, 2)
        response = self.client.get(reverse('task_list'), {'q': 'planning'})
        self.assertEqual(len(response.context['tasks']), 5)
        self.assertContains(response, '?q=planning&amp;page=2')

    def test_search_matches_title_or_description(self):
        matching_title = TodoTask.objects.create(title='Buy coffee beans')
        matching_description = TodoTask.objects.create(
            title='Prepare report',
            description='Coffee break after the meeting',
        )
        TodoTask.objects.create(title='Water plants')

        response = self.client.get(reverse('task_list'), {'q': 'coffee'})

        self.assertEqual(
            set(response.context['tasks']),
            {matching_title, matching_description},
        )
        self.assertContains(response, 'coffee')

    def test_empty_and_no_result_states(self):
        response = self.client.get(reverse('task_list'))
        self.assertContains(response, 'Your list is clear')

        response = self.client.get(reverse('task_list'), {'q': 'missing'})
        self.assertContains(response, 'No matching tasks')


class TodoTaskAdminTests(TestCase):
    def test_task_appears_in_admin(self):
        from django.contrib.auth import get_user_model

        user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='ExampleAdminPassword739!',
        )
        self.client.force_login(user)
        TodoTask.objects.create(title='Admin task')

        response = self.client.get(reverse('admin:tasks_todotask_changelist'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Admin task')
