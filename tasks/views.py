from django.shortcuts import render,redirect,get_object_or_404
from . models import Task
from django.db import models
from django.contrib.auth.decorators import login_required
# Create your views here.

def home(request):
    return render(request, 'home.html')


def create_task(request):
    if request.method == "POST":
        title = request.POST.get("title")
        importance = request.POST.get("importance")
        scheduled_day = request.POST.get("scheduled_day")
        start_time = request.POST.get("start_time")  # HH:MM
        end_time = request.POST.get("end_time")

        Task.objects.create(
            title=title,
            importance=importance,
            scheduled_day=scheduled_day,
            start_time=start_time if start_time else None,
            end_time=end_time if end_time else None,
        )

        return redirect("show_tasks")
    return render(request, "task/create.html")

def delete_task(request, task_id):
    task = get_object_or_404(Task,id=task_id)
    task.delete()
    return redirect(show_tasks)

@login_required
def show_tasks(request):
    query = request.GET.get("q")

    if query:
        tasks = Task.objects.filter(title__icontains=query)
    else:
        tasks = Task.objects.all()

    return render(request, "task/show_tasks.html",{
        "tasks" : tasks,
        "query" : query
    })



    tasks=Task.objects.all()
    return render(request, "task/show_tasks.html", {"tasks" : tasks})