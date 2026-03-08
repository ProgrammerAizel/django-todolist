from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'), # URL to home page
    path('create/', views.create_task,name='create_task'),# URL to page to create a task
    path('tasks/', views.show_tasks, name='show_tasks'),# URL to the page where the tasks is displayed
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),# it's not a url it is to idedntify the id of the task to delete
]