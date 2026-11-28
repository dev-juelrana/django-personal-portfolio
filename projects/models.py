from django.db import models
from django.utils.text import slugify

# Create your models here.
class Technology(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)

    def save(self, *args, **kwargs):
            if not self.slug:
                super().save(*args, **kwargs)
                self.slug = f"{slugify(self.title)}-{self.pk}"
                return super().save(update_fields=['slug'])
            super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']



class Project(models.Model):
    STATUS_CHOICES = [
        ('completed', 'Completed'),
        ('in_progress', 'In_Progress'),
        ('upcoming', 'Upcoming'),
    ]
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    description = models.TextField()
    thumbnail = models.ImageField(upload_to='uploads/projects/thumbnail/', blank=True, null=True)
    technologies = models.ManyToManyField(Technology, related_name='projects', blank=True)
    live_url =models.URLField(blank=True, null=True)
    github_url = models.URLField(blank=True, unique=True)
    is_featured = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='completed')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            super().save(*args, **kwargs)
            self.slug = f"{slugify(self.title)}-{self.pk}"
            return super().save(update_fields=['slug'])
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']


class ProjectImage(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='uploads/projects/gallery/')
    caption = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.project.title}- Image"

    class Meta:
        ordering = ['-created_at']

        


