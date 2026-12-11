from django.shortcuts import render



def idea_list(request):
    ideas = [
        {
            "title": "Django Crash Course",
            "description": "From an empty folder to a live website, one concept at a time.",
            "votes": 12,
            "status": "done",
        },
        {
            "title": "Docker for Beginners",
            "description": "Containerize your Python apps and deploy them anywhere without environment headaches.",
            "votes": 8,
            "status": "in_progress",
        },
        {
            "title": "REST API with Django Ninja",
            "description": "Build fast, modern, and type-safe APIs on top of your existing Django models.",
            "votes": 5,
            "status": "planned",
        },
        {
        "title": "System Design Basics",
        "description": "How big sites stay fast, explained with small drawings.",
        "votes": 7,
        "status": "open",
        },
    ]
    return render(request, 'ideas/index.html', {"ideas": ideas})