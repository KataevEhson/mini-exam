from django.db import models
from django.contrib.auth.models import User




class Post(models.Model):
    title = models.CharField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)


