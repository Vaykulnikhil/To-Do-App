from django.db import models

class ToDoModel(models.Model):

    id = models.IntegerField(name='id', primary_key=True)
    title = models.CharField(name='title', max_length=64)
    description = models.TextField(name='description')
    is_completed = models.BooleanField(name='is_completed', default=0)
