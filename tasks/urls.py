from django.urls import path
from .views import (
    task_list,
    task_done,
    task_undone,
    task_create,
    task_edit,
    task_delete,
    task_toggle,
)

urlpatterns = [
    path("", task_list, name="task_list"),

    path("done/", task_done, name="task_done"),

    path("undone/", task_undone, name="task_undone"),

    path("create/", task_create, name="task_create"),

    path("edit/<int:pk>/", task_edit, name="task_edit"),

    path("delete/<int:pk>/", task_delete, name="task_delete"),

    path("toggle/<int:pk>/", task_toggle, name="task_toggle"),
]