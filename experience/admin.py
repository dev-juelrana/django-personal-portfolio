from django.contrib import admin
from .models import Experience
# Register your models here.

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('job_title', 'company', 'location', 'start_date', 'end_date', 'is_current', 'display_order')
    list_filter = ('employment_type', 'is_current')
    search_fields = ('job_title', 'company', 'location', 'description')
    ordering = ('display_order', '-start_date')
    list_editable = ('is_current', 'display_order')
    date_hierarchy = 'start_date'