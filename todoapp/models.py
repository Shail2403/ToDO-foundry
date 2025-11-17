from django.db import models
from django.core.validators import MaxLengthValidator


# Create your models here.
class Task(models.Model):
    task=models.CharField(max_length=300,        validators=[MaxLengthValidator(300, "Task description should not be longer than 300 characters")])
    is_completed=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.task