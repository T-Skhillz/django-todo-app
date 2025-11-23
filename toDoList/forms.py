from .models import Task
from django import forms

class TaskForm(forms.ModelForm):
    
    class Meta:
        model = Task
        fields = ("title",)

        widgets = {
        "title": forms.TextInput(attrs={
            "placeholder": "Enter task title...",
            "class": "form-control"
        })
    }
