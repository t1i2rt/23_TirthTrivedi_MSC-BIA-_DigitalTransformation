from django.urls import path

from . import views

urlpatterns = [
    path('', views.TodoListView.as_view(), name='task_list'),
    path('tasks/add/', views.TodoCreateView.as_view(), name='task_add'),
    path('tasks/<int:pk>/edit/', views.TodoUpdateView.as_view(), name='task_edit'),
    path('tasks/<int:pk>/delete/', views.TodoDeleteView.as_view(), name='task_delete'),
    path('tasks/<int:pk>/complete/', views.toggle_task, name='task_toggle'),
]
