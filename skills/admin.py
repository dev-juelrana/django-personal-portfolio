from django.contrib import admin
from .models import Skill, SkillsCategory


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1

    fields = (
        'name',
        'icon',
        'proficiency',
        'is_featured',
        'is_active',
        'display_order',
    )

    ordering = ('display_order',)


@admin.register(SkillsCategory)
class SkillsCategoryAdmin(admin.ModelAdmin):
    list_display = ('name','proficiency', 'is_active', 'display_order',)

    list_editable = ('proficiency', 'is_active', 'display_order',)

    search_fields = ('name',)

    list_filter = ('is_active',)

    ordering = ('display_order',)

    inlines = [SkillInline]


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'category',
        'proficiency',
        'is_featured',
        'is_active',
        'display_order',
    )

    list_filter = (
        'category',
        'is_featured',
        'is_active',
    )

    search_fields = (
        'name',
        'category__name',
    )

    list_editable = (
        'proficiency',
        'is_featured',
        'is_active',
        'display_order',
    )

    ordering = (
        'category',
        'display_order',
    )

    list_select_related = ('category',)