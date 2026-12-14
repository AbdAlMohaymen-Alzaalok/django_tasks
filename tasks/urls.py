from django.urls import path
from . import views

urlpatterns = [
path('lists/',views.ListTasks.as_view(),name='lists'),
path('create/task/',views.CreateTask.as_view(),name='create_task'),
path('update/task/<int:pk>/',views.UpdateTask.as_view(),name='update_task'),
path('delete/task/<int:pk>/',views.DeleteTask.as_view(),name='delete_task'),
path('dashboard/',views.dashboard,name='dashboard')
]
