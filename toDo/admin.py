from django.contrib import admin
from .models import Task

class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_on', 'completed')
    list_filter = ['created_on', 'completed']
    search_fields = ['title']

admin.site.register(Task, TaskAdmin)
