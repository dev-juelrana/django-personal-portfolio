from django.shortcuts import render
from projects.models import Project
from skills.models import SkillsCategory
from experience.models import Experience
# Create your views here.
def home(request):
    featured_projects = Project.objects.filter(is_featured =True, status='completed').prefetch_related('technologies')[:3]
    categories  = SkillsCategory.objects.all()[:3]

    # exprience
    experiences = Experience.objects.all().order_by('-start_date')[:3]
    context = {
    
        'featured_projects': featured_projects,
        'categories': categories,
        'experiences': experiences,
    }
    return render(request, 'core/home.html', context)
