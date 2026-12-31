from django.urls import path
from app1.views import *

urlpatterns = [
    # add task
    path('task/',app_task,name='app_task'),
    # task done
    path('done/<int:pk>/',task_done,name='task_done'),
    # redo task
    path('redo/<int:pk>/',task_redo,name='redo'),
    # delete task
    path('delete/<int:pk>/',delete,name='delete'),
    # update task
    path('update/<int:pk>/',update_task,name='update')
]
