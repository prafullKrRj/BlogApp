from datetime import datetime

from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=100)
    body = models.CharField(max_length=100000)
    created = models.DateTimeField(default=datetime.now)
