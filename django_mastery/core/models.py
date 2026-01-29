from django.db import models

# Create your models here.

class Skill(models.Model):
  name = models.CharField(max_length=50)
  level = models.IntegerField(default=1)
  created_at =models.DateTimeField(auto_now_add=True)
  
  def __str__(self):
      return self.name

class LanguangeSpeak(models.Model):
  Level_CHOICES = (
    ('BIGINNER', 'Biginner'),
    ('INTERMEDIATE', 'Intermediate'),
    ('FLUENT', 'Fluent'),
    ('EXPERT', 'Expert'),
  )
  name = models.CharField(max_length=50)
  level = models.CharField(max_length=50, choices=Level_CHOICES, default='BIGINNER')
  
  
  def __str__(self):
      return self.name
  