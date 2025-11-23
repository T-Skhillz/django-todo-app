from django.contrib import admin
from django.urls import path, include 

urlpatterns = [
    path('admin/', admin.site.urls),    
    path('toDoList/', include('toDoList.urls')),
    path('toDo/', include('toDo.urls')),

    # 💥 ADD THIS LINE FOR AUTHENTICATION 💥
    # This includes login, logout, password change, etc.
    path('', include('django.contrib.auth.urls')), 
]