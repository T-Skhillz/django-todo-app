from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm
from django.contrib.auth.decorators import login_required # 1. Import decorator
# New Imports for Signup:
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login # Use this to log the user in automatically after signup

# ... (Your existing index, toggle_task, delete_task views)

@login_required # 2. Protect the view
def index(request):
    # 3. Filter tasks by the currently logged-in user
    tasks = Task.objects.filter(user=request.user).order_by('-created_on')
    form = TaskForm()

    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            new_task = form.save(commit=False)
            new_task.user = request.user # 4. Assign the task to the current user
            new_task.save()
            return redirect("toDo:index")

    context = {'tasks' : tasks, 'form' : form}
    return render(request, "toDo/index.html", context)

@login_required # Protect the view
def toggle_task(request, task_id):
    # 5. Ensure task belongs to the user (optional, but recommended for security)
    task = get_object_or_404(Task, id=task_id, user=request.user) 
    task.completed = not task.completed
    task.save()
    return redirect("toDo:index")

@login_required # Protect the view
def delete_task(request, task_id):
    # 6. Ensure task belongs to the user (optional, but recommended for security)
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.delete()
    return redirect("toDo:index")

# Function-Based View for Signup
def signup(request):
    if request.method == 'POST':
        # Create a form instance and populate it with data from the request
        form = UserCreationForm(request.POST)
        if form.is_valid():
            # Save the new user
            user = form.save()
            # Optionally log the user in immediately after signup
            # login(request, user) 
            
            # Redirect to the login page
            return redirect('login') 
    else:
        # If it's a GET request, create an empty form
        form = UserCreationForm()
        
    # Render the signup template with the form
    context = {'form': form}
    return render(request, 'registration/signup.html', context)