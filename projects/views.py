from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Project, Technology

# Create your views here.

def projects_page(request):
    projects = Project.objects.prefetch_related(
        'technologies'
    ).all()

    # Search
    search_query = request.GET.get('q', '')

    if search_query:
        projects = projects.filter(
            title__icontains=search_query
        )

    # Status Filter
    status = request.GET.get('status', '')

    if status:
        projects = projects.filter(status=status)

    # Technology Filter
    technology = request.GET.get('technology', '')

    if technology:
        projects = projects.filter(
            technologies__slug=technology
        )

    projects = projects.distinct().order_by('-created_at')

    # Pagination
    paginator = Paginator(projects, 6)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'technologies': Technology.objects.all(),
        'search_query': search_query,
        'selected_status': status,
        'selected_technology': technology,
    }
    return render(request, 'projects/project_list.html', context)


def project_detail(request, slug):
    single_project = get_object_or_404(Project.objects.prefetch_related('technologies', 'images'), slug=slug)

    context ={
        'single_project': single_project,
    }
    
    return render(request, 'projects/project_detail.html', context)