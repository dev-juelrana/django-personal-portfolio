from django.shortcuts import render
from .models import SkillsCategory, Skill
from django.db.models import Prefetch
# Create your views here.

def skill_category(request):
    categories = SkillsCategory.objects.all()
    

    context = {
        'categories' : categories,
    }
    return render(request, 'skills/skill_category.html', context)


def skill_details(request):
    skills = Skill.objects.filter(is_active=True)

    context = {
        'skills': skills,
    }
    return render(request, 'skills/skill_details.html', context)