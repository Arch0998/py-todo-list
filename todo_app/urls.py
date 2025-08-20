from django.urls import path

from todo_app import views


app_name = "todo_app"

urlpatterns = [
    path(
        "",
         views.IndexView.as_view(),
         name="index"
    ),
    path(
        "tasks/",
         views.TaskListView.as_view(),
         name="task-list"
    ),
    path(
        "add/",
         views.AddTaskView.as_view(),
         name="task-add"
    ),
    path(
        "tasks/<int:pk>/toggle/",
         views.ToggleTaskStatusView.as_view(),
         name="toggle-task-status"
    ),
    path(
        "tasks/<int:pk>/update/",
         views.UpdateTaskView.as_view(),
         name="task-update"
    ),
    path(
        "tasks/<int:pk>/delete/",
         views.DeleteTaskView.as_view(),
         name="task-delete"
    ),
    path(
        "tags/",
         views.TagListView.as_view(),
         name="tag-list"
    ),
    path(
        "tags/add/",
         views.AddTagView.as_view(),
         name="tag-add"
    ),
    path(
        "tags/<int:pk>/update/",
         views.UpdateTagView.as_view(),
         name="tag-update"
    ),
    path(
        "tags/<int:pk>/delete/",
         views.DeleteTagView.as_view(),
         name="tag-delete"
    ),
]
