from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseBadRequest
from .models import Todo


def todo_list(request):
    todos = Todo.objects.all().order_by('-created_at')
    return render(request, 'todos/todo_list.html', {'todos': todos})


def todo_create(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        # BUG: No validation for empty title or length > 100
        Todo.objects.create(title=title)
        return redirect('todo_list')
    return render(request, 'todos/todo_form.html')


def todo_toggle(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    # BUG: Does not toggle the completed status
    # Should be: todo.completed = not todo.completed
    todo.save()
    return redirect('todo_list')


def todo_filter(request):
    status = request.GET.get('status', 'all')
    if status == 'completed':
        # BUG: Incorrect filter, should be completed=True
        todos = Todo.objects.filter(completed=False)
    elif status == 'pending':
        todos = Todo.objects.filter(completed=True)
    else:
        todos = Todo.objects.all()
    return render(request, 'todos/todo_list.html', {'todos': todos})
