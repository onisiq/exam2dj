from django.db import models
from django.utils import timezone


class Task(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Создано")
    completed_at = models.DateTimeField(null=True, blank=True, verbose_name="Выполнено")
    is_done = models.BooleanField(default=False, verbose_name="Выполнено")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Задача"
        verbose_name_plural = "Задачи"

    def __str__(self):
        return self.title

    def mark_done(self):
        if not self.is_done:
            self.is_done = True
            self.completed_at = timezone.now()
            self.save()

    def mark_undone(self):
        self.is_done = False
        self.completed_at = None
        self.save()

    @property
    def duration(self):
       
        if not self.is_done or not self.completed_at:
            return None

        delta = self.completed_at - self.created_at
        total = int(delta.total_seconds())

        days = delta.days
        hours = (total % 86400) // 3600
        minutes = (total % 3600) // 60

        parts = []

        if days:
            parts.append(f"{days} д.")
        if hours:
            parts.append(f"{hours} ч.")
        if minutes:
            parts.append(f"{minutes} мин.")

        if parts:
            return " ".join(parts)
        else:
            return "меньше минуты"
