from django.contrib import admin
from .models import TodoTask


@admin.register(TodoTask)
class TodoTaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_completed', 'created_at', 'updated_at')
    list_filter = ('is_completed',)
    search_fields = ('title', 'description')
    ordering = ('is_completed', '-created_at')
