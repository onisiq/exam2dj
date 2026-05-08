from django.shortcuts import render, get_object_or_404, redirect
from .models import Task
from .forms import TaskForm


def _stats(tasks_qs):
    """Возвращает словарь со статистикой для прогресс-бара."""
    total = Task.objects.count()
    done  = Task.objects.filter(is_done=True).count()
    pct   = round(done / total * 100) if total else 0
    return {"total": total, "done": done, "undone": total - done, "pct": pct}


#Все задачи
def task_list(request):
    tasks = Task.objects.all()
    return render(request, "tasks/task_list.html", {
        "tasks": tasks,
        "stats": _stats(tasks),
        "active": "all",
    })


#Выполненные
def task_done(request):
    tasks = Task.objects.filter(is_done=True)
    return render(request, "tasks/task_done.html", {
        "tasks": tasks,
        "stats": _stats(tasks),
        "active": "done",
    })


# Невыполненные 
def task_undone(request):
    tasks = Task.objects.filter(is_done=False)
    return render(request, "tasks/task_undone.html", {
        "tasks": tasks,
        "stats": _stats(tasks),
        "active": "undone",
    })


#Создать
def task_create(request):
    form = TaskForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("task_list")
    return render(request, "tasks/task_create.html", {"form": form})


# Редактировать 
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)
    if form.is_valid():
        form.save()
        return redirect("task_list")
    return render(request, "tasks/task_edit.html", {"form": form, "task": task})


# Удалить 
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        task.delete()
        return redirect("task_list")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})


#выполнить/отменить выполнение
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if task.is_done:
        task.mark_undone()
    else:
        task.mark_done()
    return redirect(request.META.get("HTTP_REFERER", "task_list"))