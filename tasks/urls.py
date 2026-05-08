from django.urls import path

from . import views

urlpatterns = [
    path("", views.task_list, name="task_list"),
    path("done/", views.task_done, name="task_done"),
    path("undone/", views.task_undone, name="task_undone"),
    path("create/", views.task_create, name="task_create"),
    path("<int:pk>/edit/", views.task_edit, name="task_edit"),
    path("<int:pk>/delete/", views.task_delete, name="task_delete"),
    path("<int:pk>/toggle/", views.task_toggle, name="task_toggle"),
]
