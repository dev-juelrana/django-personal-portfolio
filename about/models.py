from django.db import models

# Create your models here.
class Profile(models.Model):
    full_name = models.CharField(max_length=150)
    professional_title = models.CharField(max_length=200)
    profile_image = models.ImageField(upload_to='uploads/about/', blank=True, null=True)
    short_bio = models.CharField(max_length=300, blank=True)
    description = models.TextField()
    resume = models.FileField(upload_to='uploads/about/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profile'


class Education(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='educations')
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=150)
    field_of_study = models.CharField(max_length=150, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    currently_studying = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.degree}-{self.institution}"

    class Meta:
        ordering = ['-start_date', 'display_order']
        verbose_name = 'Education'
        verbose_name_plural = 'Education'

