from .models import Task
from django.urls import path
from . import views

app_name = 'toDo'
urlpatterns = [
    path("", views.index, name = 'index'),
    path("toggle_task/<int:task_id>./", views.toggle_task, name = 'toggle_task'),
    path("delete_task/<int:task_id>/",  views.delete_task, name = "delete_task"),
    # 💥 UPDATED to point to the function-based view 💥
    path('signup/', views.signup, name='signup'),
]