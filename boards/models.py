from django.db import models
from django.utils import timezone  # imported to handle time tracking

class Task(models.Model):
    STATUS_CHOICES = [
        ('todo', 'To Do'),
        ('inprogress', 'In Progress'),
        ('done', 'Done'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='todo')
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Soft Delete Fields
    is_deleted = models.BooleanField(default=False)  # False = Active, True = Trash
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title