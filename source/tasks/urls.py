from django.urls import path

from articles.views import index_view, task_create_view, task_delete_view

urlpatterns = [
    path('', index_view, name='index'),
    path('add/', task_create_view, name='task_create'),
    path('<int:pk>/delete/', task_delete_view, name='task_delete'),
]