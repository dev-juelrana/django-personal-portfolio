from django.shortcuts import render
from projects.models import Project
from skills.models import SkillsCategory
# Create your views here.
def home(request):
    featured_projects = Project.objects.filter(is_featured =True, status='completed').prefetch_related('technologies')[:3]
    categories  = SkillsCategory.objects.all()[:3]
    context = {
    
        'featured_projects': featured_projects,
        'categories': categories,
    }
    return render(request, 'core/home.html', context)
