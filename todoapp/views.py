from django.shortcuts import render,redirect
from .models import Task
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

# Create your views here.
def main(request):
    return render(request, 'todoapp/main.html')

@login_required
def home(request):
    query = request.GET.get('q')

    tasks_list = Task.objects.filter(user=request.user)

    if query:
        tasks_list = tasks_list.filter(task__icontains=query)

    tasks_list = tasks_list.order_by('-created_at')

    paginator = Paginator(tasks_list, 5)
    page_number = request.GET.get('page')
    tasks = paginator.get_page(page_number)

    return render(request, 'todoapp/home.html', {'tasks': tasks})

@login_required
def add_task(request):
    if request.method == 'POST':
        task_name = request.POST.get('task')
        is_completed = 'is_completed' in request.POST
        if task_name:
            Task.objects.create(task=task_name, is_completed=is_completed, user=request.user)

    return redirect('home') 

@login_required
def delete_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id, user=request.user)
        task.delete()
    except Task.DoesNotExist:
        pass
    return redirect('home')  # redirect to home page after deletion

@login_required
def created_at(request):
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'todoapp/created_at.html', {'tasks': tasks})

@login_required

def edit_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id, user=request.user)
    except Task.DoesNotExist:
        return redirect('home')

    if request.method == 'POST':
        task_name = request.POST.get('task')
        is_completed = 'is_completed' in request.POST
        if task_name:
            task.task = task_name
            task.is_completed = is_completed
            task.save()
            return redirect('home')

    return render(request, 'todoapp/edit_task.html', {'task': task})
@login_required
def toggle_task(request, task_id):
    try:
        task = Task.objects.get(id=task_id, user=request.user)
        task.is_completed = not task.is_completed
        task.save()
    except Task.DoesNotExist:
        pass
    return redirect('home')  # redirect to home page after toggling
    

def about(request):
    return render(request, 'todoapp/about.html')
def contact(request):
    return render(request, 'todoapp/contact.html')
def service(request):
    return render(request, 'todoapp/service.html')





