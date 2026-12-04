from django.shortcuts import render
from .models import ResumeProfile, Certification, Language
from experience.models import Experience
from about.models import Education
from skills.models import Skill
from projects.models import Project


# Create your views here.
def resume_page(request):
    resume = ResumeProfile.objects.first()
    experiences = Experience.objects.all()[:1]
    educations = Education.objects.all()[:1]
    skills = Skill.objects.all()[:9]
    projects = Project.objects.filter(is_featured=True).prefetch_related('technologies')
    certifications = Certification.objects.all()
    languages = Language.objects.all()

    context = {
        'resume' : resume,
        'experiences': experiences,
        'educations': educations,
        'skills' : skills,
        'projects': projects,
        'certifications': certifications,
        'languages': languages,
    }
    return render(request, 'resume/resume.html', context)