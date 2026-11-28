from django.shortcuts import render
from .models import Profile, Education

# Create your views here.

def about_page(request):
    profile = Profile.objects.first()
    educations = (
        profile.educations.all()
        if profile else []
    )

    context = {
        'profile' : profile,
        'educations' : educations,
    }
    return render (request, 'about/about.html', context)