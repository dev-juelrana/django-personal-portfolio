from django.db import models

# Create your models here.

class SiteSetting(models.Model):
    site_name = models.CharField(max_length=150)
    tagline = models.CharField(max_length=255, blank=True)
    logo = models.ImageField(upload_to='uploads/site/', blank=True, null=True)
    favicon = models.ImageField(upload_to='uploads/core/site', blank=True, null=True)
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField( blank=True)
    email = models.EmailField(blank=True)
    location = models.CharField(max_length=150, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.site_name

    class Meta:
        verbose_name = 'Site Setting'
        verbose_name_plural = 'Site Settings'


class SocialLink(models.Model):
    platform = models.CharField(max_length=50)
    url = models.URLField()
    icon = models.CharField(max_length=100, blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.platform

    class Meta:
        ordering = ['display_order']
        verbose_name = 'Social Link'
        verbose_name_plural = 'Social Links'