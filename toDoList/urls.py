from django.urls import path
from . import views

app_name = 'toDoList'
urlpatterns = [
    path("", views.index, name = "index"),
    path("toggle_task/<int:task_id>/", views.toggle_task, name = "toggle_task"),
    path("delete_task/<int:task_id>/", views.delete_task, name = "delete_task"),
]
