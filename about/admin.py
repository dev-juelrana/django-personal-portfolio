from django.contrib import admin
from .models import Profile, Education

# Register your models here.
class EducationInline(admin.TabularInline):
    model = Education
    extra = 1
    ordering = ('-start_date',)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'professional_title', 'is_available', 'updated_at')
    search_fields = ('full_name', 'professional_title')

    def has_add_permission(self, request):
            return not Profile.objects.exists()
    
    def has_delete_permission(self, request, obj = None):
        return False


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('degree', 'institution','start_date', 'end_date', 'currently_studying')
    list_filter = ('currently_studying',)
    search_fields = ('degree', 'institution')
    ordering = ('-start_date',)