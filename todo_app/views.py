from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import generic

from todo_app.models import Task, Tag


class IndexView(generic.ListView):
    model = Task
    template_name = "todo_app/index.html"
    context_object_name = "index"

    def post(self, request, *args, **kwargs):
        task_id = request.POST.get("task_id")
        action = request.POST.get("action")

        if task_id:
            task = get_object_or_404(Task, pk=task_id)
            if action == "complete":
                task.is_done = True
            elif action == "undo":
                task.is_done = False
            task.save()

        return redirect("todo_app:index")


class TaskListView(generic.ListView):
    model = Task
    template_name = "todo_app/task_list.html"
    context_object_name = "task_list"


class AddTaskView(generic.CreateView):
    model = Task
    template_name = "todo_app/task_add.html"
    fields = ["content", "deadline", "tags"]
    success_url = reverse_lazy("todo_app:index")


class UpdateTaskView(generic.UpdateView):
    model = Task
    template_name = "todo_app/task_update.html"
    fields = [
        "content", "deadline", "tags"
    ]
    success_url = reverse_lazy("todo_app:index")


class DeleteTaskView(generic.DeleteView):
    model = Task
    success_url = reverse_lazy("todo_app:index")


class ToggleTaskStatusView(generic.View):
    def post(self, request, *args, **kwargs):
        task = get_object_or_404(Task, pk=kwargs["pk"])
        task.is_done = not task.is_done
        task.save()
        return redirect("todo_app:index")


class TagListView(generic.ListView):
    model = Tag
    template_name = "todo_app/tag_list.html"
    context_object_name = "tag_list"


class AddTagView(generic.CreateView):
    model = Tag
    template_name = "todo_app/tag_add.html"
    fields = [
        "name"
    ]
    success_url = reverse_lazy("todo_app:tag-list")


class UpdateTagView(generic.UpdateView):
    model = Tag
    template_name = "todo_app/tag_update.html"
    fields = [
        "name"
    ]
    success_url = reverse_lazy("todo_app:tag-list")


class DeleteTagView(generic.DeleteView):
    model = Tag
    success_url = reverse_lazy("todo_app:tag-list")
