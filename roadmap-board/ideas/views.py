from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from .models import Idea



def idea_list(request):
    if request.method == "POST":
        idea = get_object_or_404(Idea, pk=request.POST.get("idea_id"))
        Idea.objects.filter(pk=idea.pk).update(votes=F("votes") + 1)
        return redirect(request.get_full_path())

    ideas = Idea.objects.all()
    selected_status = request.GET.get("status", "all")
    valid_statuses = [status for status, _ in Idea.Status.choices]
    if selected_status not in valid_statuses and selected_status != "all":
        selected_status = "all"
    if selected_status != "all":
        ideas = ideas.filter(status=selected_status)
    return render(
        request,
        "ideas/index.html",
        {"ideas": ideas, "selected_status": selected_status},
    )
    
def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == "POST":
        Idea.objects.filter(pk=idea.pk).update(votes=F("votes") + 1)
        return redirect("idea_detail", pk=idea.pk)

    status_steps = list(Idea.Status.choices)
    current_step = next(
        (index for index, (status, _) in enumerate(status_steps) if status == idea.status),
        0,
    )
    progress_steps = [
        {
            "label": label,
            "active": index <= current_step,
            "current": index == current_step,
        }
        for index, (_, label) in enumerate(status_steps)
    ]
    return render(
        request,
        "ideas/detail.html",
        {"idea": idea, "progress_steps": progress_steps},
    )