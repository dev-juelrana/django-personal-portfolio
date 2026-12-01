from django.urls import path
from . import views


urlpatterns = [
  path('categories/', views.skill_category, name='skill_category'),
  path('details/', views.skill_details, name='skill_details'),
]