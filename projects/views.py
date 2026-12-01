from django.shortcuts import render, get_object_or_404
from .models import Project
# Create your views here.

def projects_page(request):
    projects = Project.objects.prefetch_related('technologies').filter(status='completed')

    context = {
        'projects': projects,
    }
    return render(request, 'projects/projects.html', context)


def project_detail(request, slug):
    single_project = get_object_or_404(Project.objects.prefetch_related('technologies', 'images'), slug=slug)

    context ={
        'single_project': single_project,
    }
    
    return render(request, 'projects/project_detail.html', context)