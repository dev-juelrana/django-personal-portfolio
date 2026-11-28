from .models import SiteSetting, SocialLink

def global_site_data(request):
    site_setting = SiteSetting.objects.first()
    social_links = SocialLink.objects.filter(is_active=True)
    return dict(site_setting=site_setting, social_links=social_links)