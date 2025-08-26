from django.shortcuts import render, get_object_or_404, redirect
from .models import Task
from .forms import TaskFilterForm, TaskCreateForm


def home(request):
    return render(request, 'home.html')


def task_list(request):
    form = TaskFilterForm(request.GET or None)
    tasks = Task.objects.all()

    if form.is_valid():
        if form.cleaned_data['category']:
            tasks = tasks.filter(category=form.cleaned_data['category'])
        if form.cleaned_data['search']:
            tasks = tasks.filter(title__icontains=form.cleaned_data['search'])

    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'form': form,
    })


def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, 'tasks/task_detail.html', {'task': task})



def task_create(request):
    if request.method == 'POST':
        form = TaskCreateForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')  
    else:
        form = TaskCreateForm()
    
    return render(request, 'tasks/task_create.html', {'form': form})