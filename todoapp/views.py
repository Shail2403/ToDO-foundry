from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from .models import Task
from django.core.paginator import Paginator


# Create your views here.
def homelander(request):
    """ tasks=Task.objects.filter(is_completed=False).order_by('created_at')
    completed_tasks=Task.objects.filter(is_completed=True).order_by('-created_at')
    context = {
        'tasks':tasks,
        'completed_tasks':completed_tasks
    }
    return render(request,'todo_homelander.html',context) """
    
    
    pending_tasks_list=Task.objects.filter(is_completed=False).order_by('created_at')
    pending_tasks_page=request.GET.get('pending_tasks_page',1)
    pending_tasks_paginator=Paginator(pending_tasks_list,5)
    pending_tasks=pending_tasks_paginator.get_page(pending_tasks_page)
    
    completed_tasks_list=Task.objects.filter(is_completed=True).order_by('-created_at')
    completed_tasks_page=request.GET.get('completed_tasks_page',1)
    completed_tasks_paginator=Paginator(completed_tasks_list,5)
    completed_tasks=completed_tasks_paginator.get_page(completed_tasks_page)
    
    context = {
        'pending_tasks':pending_tasks,
        'completed_tasks':completed_tasks,
        'pending_tasks_paginator':pending_tasks_paginator,
        'completed_tasks_paginator':completed_tasks_paginator
    }
    
    return render(request,'todo_homelander.html',context) 


def addTask(request):
    input_task = request.POST['task']
    task_id = request.POST.get('task_id')
    if  len(input_task)<=300 and len(input_task)>=1:
        if task_id:
            curr_task=get_object_or_404(Task,pk=task_id)
            curr_task.task=input_task
            curr_task.save()
        else:
            Task.objects.create(task=input_task)
    else:
        if len(input_task)>300:
            messages.warning(request, "Use shorter text")
        elif len(input_task)<1:
            messages.warning(request, "Write something..")       
    return redirect('homelander')
    
def mark_as_done(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.is_completed=True
    task.save()
    return redirect('homelander')

def mark_as_undone(request,pk):
    task=get_object_or_404(Task,pk=pk)
    task.is_completed=False
    task.save()
    return redirect('homelander')

def delete_task(request,pk):
    curr_task=get_object_or_404(Task,pk=pk)
    curr_task.delete()
    return redirect('homelander')


""" def edit_task(request,pk):
    curr_task=get_object_or_404(Task,pk=pk)
    if request.method=='POST':
        edited_task=request.POST['task']
        curr_task=edited_task
        curr_task.save()
        return redirect('homelander')
    else:
        context={
            'curr_task':curr_task,
        } 
    return render(request,'homelander',context) """