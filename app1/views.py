from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from app1.models import Task
# Create your views here.
def app_task(req):
    task=req.POST['task']
    Task.objects.create(task=task)
    return redirect('home')

def task_done(req,pk):
    task=get_object_or_404(Task,pk=pk)
    task.is_completed=True
    task.save()
    return redirect('home')

def task_redo(req,pk):
    task=get_object_or_404(Task,pk=pk)
    task.is_completed=False
    task.save()
    return redirect('home')

def delete(req,pk):
    task=get_object_or_404(Task,pk=pk)
    task.delete()
    return redirect('home')

def update_task(req,pk):
    task=get_object_or_404(Task,pk=pk)
    if req.method=="POST":
        new_task=req.POST['task']
        task.task=new_task
        task.save()
        return redirect('home')
    # else :
    #     return render(req,'edit.html',{'task' : task})
    