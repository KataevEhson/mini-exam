from django.db import models
from django.contrib.auth.models import User




class Post(models.Model):
    title = models.CharField()
    status = models.CharField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        managed = True
        verbose_name = 'Моя задача'
        verbose_name_plural = 'Задачи'
        permissions = [
            ("complate_task", "Can complate all tasks"),
            ("custom_add_post", "Can add post")
        ]
