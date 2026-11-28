from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class SkillsCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=100, blank=True)
    proficiency = models.PositiveIntegerField(
        default=0, 
        validators=[
            MinValueValidator(0), 
            MaxValueValidator(100)
        ]
    )
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['display_order']
        verbose_name = 'Skill Category'
        verbose_name_plural = 'Skill Categories'



class Skill(models.Model):
    category = models.ForeignKey(SkillsCategory, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100, unique=True)
    icon = models.CharField(max_length=100, blank=True)
    proficiency = models.PositiveIntegerField(
        default=0, 
        validators=[
            MinValueValidator(0), 
            MaxValueValidator(100)
        ]
    )
    is_featured = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
            return self.name
    
    class Meta:
        ordering = ['display_order']
        verbose_name = 'Skill'
        verbose_name_plural = 'Skills'
    

