from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskViewsTests(TestCase):
    def test_create_task(self):
        response = self.client.post(
            reverse("task_create"),
            {"title": "Выучить Django", "description": "CRUD и шаблоны"},
        )

        self.assertRedirects(response, reverse("task_list"))
        task = Task.objects.get()
        self.assertEqual(task.title, "Выучить Django")
        self.assertFalse(task.is_done)
        self.assertIsNone(task.completed_at)

    def test_toggle_task_sets_and_clears_completed_at(self):
        task = Task.objects.create(title="Сдать ToDo")

        response = self.client.post(reverse("task_toggle", args=[task.pk]))
        task.refresh_from_db()

        self.assertRedirects(response, reverse("task_list"), fetch_redirect_response=False)
        self.assertTrue(task.is_done)
        self.assertIsNotNone(task.completed_at)

        self.client.post(reverse("task_toggle", args=[task.pk]))
        task.refresh_from_db()

        self.assertFalse(task.is_done)
        self.assertIsNone(task.completed_at)

    def test_done_and_undone_pages_filter_tasks(self):
        done_task = Task.objects.create(title="Готово")
        active_task = Task.objects.create(title="В работе")
        done_task.mark_done()

        done_response = self.client.get(reverse("task_done"))
        undone_response = self.client.get(reverse("task_undone"))

        self.assertContains(done_response, done_task.title)
        self.assertNotContains(done_response, active_task.title)
        self.assertContains(undone_response, active_task.title)
        self.assertNotContains(undone_response, done_task.title)
