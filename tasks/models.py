from django.db import models


class TodoTask(models.Model):
    title = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['is_completed', '-created_at']
        verbose_name = 'to-do task'
        verbose_name_plural = 'to-do tasks'

    def __str__(self):
        return self.title
