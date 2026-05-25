from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect, get_object_or_404

from tasks.models import Task
from tasks.forms import TaskForm
from datetime import datetime


def index_view(request):
    tasks = Task.objects.all().order_by('-id')
    return render(request, 'tasks/index.html', {'tasks': tasks})


def task_create_view(request):
    if request.method == 'GET':
        form = TaskForm()
        return render(request, 'tasks/task_create.html', {'form': form})

    form = TaskForm(request.POST)
    if form.is_valid():
        task = form.save(commit=False)
        date_string = form.cleaned_data.get('due_date')

        if date_string:
            try:
                task.due_date = datetime.strptime(date_string, '%Y-%m-%d').date()
            except ValueError:
                form.add_error('due_date', 'Неверный формат даты! Используйте YYYY-mm-dd.')
                return render(request, 'task_create.html', {'form': form})
        else:
            task.due_date = None

        task.save()
        return redirect('index')

    return render(request, 'tasks/task_create.html', {'form': form})


def task_delete_view(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('index')