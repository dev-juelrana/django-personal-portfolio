from django.contrib import admin
from .models import Project, ProjectImage, Technology

# Register your models here.
class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_featured', 'status', 'created_at')
    exclude = ('slug',)
    list_filter = ('is_featured', 'status', 'created_at')
    search_fields = ('title', 'description')
    filter_horizontal = ('technologies',)
    inlines = [ProjectImageInline]

@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug',)
    search_fields = ('name',)