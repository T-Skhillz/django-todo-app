from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm
from django.views.decorators.http import require_POST
from django.contrib import messages

def index(request):
    tasks = Task.objects.order_by("-created_at")
    form = TaskForm()

    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("toDoList:index")
        
    context = {"tasks" : tasks, "form" : form}
    return render(request, "toDoList/index.html", context)

@require_POST
def toggle_task(request, task_id):
    task = get_object_or_404(Task, id = task_id)
    task.completed = not task.completed
    task.save()
    return redirect("toDoList:index")

@require_POST
def delete_task(request, task_id):
    task = get_object_or_404(Task, id = task_id)
    task.delete()
    messages.success(request, "Task deleted successfully")
    return redirect("toDoList:index")
