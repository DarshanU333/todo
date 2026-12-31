# from django.http import HttpResponse 
from django.shortcuts import render
from app1.models import Task
def home(req):
    tasks=Task.objects.filter(is_completed=False).order_by('-updated_at')
    c_tasks=Task.objects.filter(is_completed=True).order_by('-updated_at')
    edit_id = req.GET.get('edit')
    if edit_id:
        edit_id = int(edit_id)
    context={
        'tasks':tasks,
        'c_tasks':c_tasks,
        'edit_id':edit_id,
        }
    return render(req,'home.html',context)