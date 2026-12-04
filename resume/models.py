from django.db import models

# Create your models here.

class ResumeProfile(models.Model):
    summary = models.TextField()
    career_objective = models.TextField(blank=True)
    resume_file = models.FileField(upload_to='uploads/resume/', blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Resume Profile'
        verbose_name_plural = 'Resume Profile'

    def __str__(self):
        return 'My Resume'


class Certification(models.Model):
    title = models.CharField(max_length=200)
    issuing_organization = models.CharField(max_length=150)
    issue_date = models.DateField(blank=True, null=True)
    credential_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', '-issue_date',]

    def __str__(self):
        return self.title



class Language(models.Model):
    PROFICIENCY_CHOICES = [
        ('Basic', 'Basic'),
        ('Conversational', 'Conversational'),
        ('Intermediate', 'Intermediate'),
        ('Fluent', 'Fluent'),
        ('Native', 'Native'),
    ]

    name = models.CharField(max_length=80)
    proficiency = models.CharField(max_length=20, choices=PROFICIENCY_CHOICES)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order',]

    def __str__(self):
        return self.name


