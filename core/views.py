from django.shortcuts import render, redirect
from projects.models import Project
from skills.models import SkillsCategory
from experience.models import Experience
from contact.forms import ContactForm
from django.contrib import messages
# Create your views here.
def home(request):
    featured_projects = Project.objects.filter(is_featured =True, status='completed').prefetch_related('technologies')[:3]
    categories  = SkillsCategory.objects.all()[:3]

    # exprience
    experiences = Experience.objects.all().order_by('-start_date')[:3]
    # Contact
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thanks! Your message successfully save.')
            return redirect('home')
    else:
        form = ContactForm()

    context = {
    
        'featured_projects': featured_projects,
        'categories': categories,
        'experiences': experiences,
        'form': form,
    }
    return render(request, 'core/home.html', context)
