from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone

from .models import Task
from .forms import TaskForm


def get_stats():
    total = Task.objects.count()
    done = Task.objects.filter(is_done=True).count()
    undone = total - done

    if total > 0:
        percent = round(done / total * 100)
    else:
        percent = 0

    return {
        "total": total,
        "done": done,
        "undone": undone,
        "pct": percent,
    }


# все задачи
def task_list(request):
    tasks = Task.objects.all()
    return render(request, "tasks/task_list.html", {
        "tasks": tasks,
        "stats": get_stats(),
        "active": "all",
    })


# только выполненные задачи
def task_done(request):
    tasks = Task.objects.filter(is_done=True)
    return render(request, "tasks/task_done.html", {
        "tasks": tasks,
        "stats": get_stats(),
        "active": "done",
    })


# только невыполненные задачи
def task_undone(request):
    tasks = Task.objects.filter(is_done=False)
    return render(request, "tasks/task_undone.html", {
        "tasks": tasks,
        "stats": get_stats(),
        "active": "undone",
    })


# создание задачи
def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)

            if task.is_done:
                task.completed_at = timezone.now()

            task.save()
            return redirect("task_list")
    else:
        form = TaskForm()

    return render(request, "tasks/task_create.html", {"form": form})


# редактирование задачи
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        old_is_done = task.is_done
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            task = form.save(commit=False)

            if task.is_done and old_is_done == False:
                task.completed_at = timezone.now()

            if task.is_done == False:
                task.completed_at = None

            task.save()
            return redirect("task_list")
    else:
        form = TaskForm(instance=task)

    return render(request, "tasks/task_edit.html", {"form": form, "task": task})


# удаление задачи
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        task.delete()
        return redirect("task_list")

    return render(request, "tasks/task_confirm_delete.html", {"task": task})


# кнопка выполнить / отменить выполнение
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if task.is_done:
        task.mark_undone()
    else:
        task.mark_done()

    return redirect(request.META.get("HTTP_REFERER", "task_list"))
