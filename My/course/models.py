from django.db import models
from tinymce.models import HTMLField

# Create your models here.
class course(models.Model):
    Course_icon = models.CharField(max_length=50)
    Course_title = models.CharField(max_length=50)
    Course_desc = HTMLField()
    Course_price = models.CharField(max_length=10)
    Course_duration = models.CharField(max_length=10)

  