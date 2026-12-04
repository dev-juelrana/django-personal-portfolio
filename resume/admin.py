from django.contrib import admin
from .models import ResumeProfile, Certification, Language
# Register your models here.

@admin.register(ResumeProfile)
class ResumeProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'updated_at',)
    readonly_fields = ('updated_at',)

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'issuing_organization', 'issue_date',)
    ordering = ('display_order',)

@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ('name', 'proficiency', 'display_order',)
    list_filter = ('proficiency',)
    ordering = ('display_order',)