from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import TodoTaskForm
from .models import TodoTask


class TodoListView(ListView):
    model = TodoTask
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'
    paginate_by = 5

    def get_queryset(self):
        queryset = super().get_queryset()
        self.search_query = self.request.GET.get('q', '').strip()
        if self.search_query:
            queryset = queryset.filter(
                Q(title__icontains=self.search_query)
                | Q(description__icontains=self.search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.search_query
        context['total_tasks'] = TodoTask.objects.count()
        context['completed_tasks'] = TodoTask.objects.filter(is_completed=True).count()
        return context


class TodoCreateView(CreateView):
    model = TodoTask
    form_class = TodoTaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        messages.success(self.request, 'Task added.')
        return super().form_valid(form)


class TodoUpdateView(UpdateView):
    model = TodoTask
    form_class = TodoTaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        messages.success(self.request, 'Task updated.')
        return super().form_valid(form)


class TodoDeleteView(DeleteView):
    model = TodoTask
    template_name = 'tasks/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        messages.success(self.request, 'Task deleted.')
        return super().form_valid(form)


@require_POST
def toggle_task(request, pk):
    task = get_object_or_404(TodoTask, pk=pk)
    task.is_completed = not task.is_completed
    task.save(update_fields=['is_completed', 'updated_at'])
    status = 'completed' if task.is_completed else 'marked as active'
    messages.success(request, f'Task {status}.')
    return redirect('task_list')
