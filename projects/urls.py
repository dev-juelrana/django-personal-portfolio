from django.urls import path
from . import views

app_name = 'projects'
urlpatterns = [
    path('', views.projects_page, name='projects_page'),
    path('detail/<slug:slug>/', views.project_detail, name='project_detail')
]