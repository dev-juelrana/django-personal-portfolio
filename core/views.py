from django.shortcuts import render
from projects.models import Project
# Create your views here.
def home(request):
    featured_projects = Project.objects.filter(is_featured =True, status='completed').prefetch_related('technologies')[:3]

    context = {
    
        'featured_projects': featured_projects,
    }
    return render(request, 'core/home.html', context)
