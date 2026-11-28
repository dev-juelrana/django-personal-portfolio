from django.urls import path
from . import views


urlpatterns = [
  path('categories/', views.skill_categry, name='skill_categry'),
  path('details/', views.skill_details, name='skill_details'),
]