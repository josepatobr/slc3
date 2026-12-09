from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from cadastro.models import UserSingUp
from .models import Principal_Tasks, Stages, Status_Tasks


def home(request):
    tasks = Principal_Tasks.objects.all()

    if request.method == "POST":
        name_task = (request.POST.get("name_task") or "").strip()
        description_task = (request.POST.get("description_task") or "").strip()

        if not name_task:
            messages.error(request, "O nome da tarefa não pode estar vazio.")
            return redirect("home")

        Principal_Tasks.objects.create(
            name_task=name_task,
            description_task=description_task,
            user=request.user if request.user.is_authenticated else None,
        )
        messages.success(request, "Cadastro feito com sucesso!")
        return redirect("home")

    return render(request, "home.html", {"tasks": tasks})


def tasks(request, task_id):
    all_tasks = Principal_Tasks.objects.all()
    task = get_object_or_404(Principal_Tasks, id=task_id)
    stages = Stages.objects.filter(principal_task=task)

    if request.method == "POST":
        if "description_task" in request.POST:
            nova_descricao = (request.POST.get("description_task") or "").strip()
            task.description_task = nova_descricao
            task.save()
            messages.success(request, "Descrição atualizada com sucesso!")
            return redirect("tasks", task_id=task.id)

        stage_id = request.POST.get("stage_id")

        if stage_id:
            stage_to_update = get_object_or_404(Stages, id=stage_id, principal_task=task)

            name_stage_change = request.POST.get("name_stage_change")
            description_stage_change = request.POST.get("description_stage_change")
            comment_stage_change = request.POST.get("comment_stage_change")
            status_stage = request.POST.get("status_stage")
            project_manager_stage = request.POST.get("project_manager_stage")
            date_stage = request.POST.get("date_stage")

            if name_stage_change and name_stage_change.strip():
                stage_to_update.name_stages = name_stage_change.strip()

            if description_stage_change and description_stage_change.strip():
                stage_to_update.description_stages = description_stage_change.strip()

            if comment_stage_change and comment_stage_change.strip():
                stage_to_update.comment_stages = comment_stage_change.strip()

            if status_stage in set(Status_Tasks.values):
                stage_to_update.status_stages = status_stage

            if date_stage:
                stage_to_update.end_date = date_stage

            stage_to_update.save()

            if project_manager_stage and project_manager_stage.strip().isdigit():
                stage_to_update.project_manager.set([int(project_manager_stage.strip())])
            elif project_manager_stage == "":
                stage_to_update.project_manager.clear()

            messages.success(request, "Alterações salvas com sucesso!")
        else:
            name_stages = (request.POST.get("name_stages") or "").strip()
            status_stages = request.POST.get("status_stages")
            valid_statuses = set(Status_Tasks.values)

            if name_stages:
                Stages.objects.create(
                    name_stages=name_stages,
                    principal_task=task,
                    status_stages=(
                        status_stages
                        if status_stages in valid_statuses
                        else Status_Tasks.not_started
                    ),
                )
                messages.success(request, "Tarefa criada com sucesso!")
            else:
                messages.error(request, "O nome da tarefa não pode estar vazio.")

        return redirect("tasks", task_id=task.id)

    context = {
        "tasks": all_tasks,
        "task": task,
        "stages": stages,
        "managers": UserSingUp.objects.all(),
    }
    return render(request, "tasks.html", context)



