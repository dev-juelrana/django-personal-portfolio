from django.contrib import admin
from .models import SiteSetting, SocialLink

# Register your models here.
@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'email', 'updated_at')
    search_fields = ('site_name', 'email')

    def has_add_permission(self, request):
        return not SiteSetting.objects.exists()

    def has_delete_permission(self, request, obj = None):
        return False



@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('platform', 'url', 'is_active', 'display_order')
    list_editable = ('is_active', )
    list_filter = ('is_active',)
    search_fields = ('platform',)
    ordering = ('display_order',)