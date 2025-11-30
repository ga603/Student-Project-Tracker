from django.db import models
from django.contrib.auth.models import User

class Project(models.Model):
    # This links the project to a specific user (Login requirement)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    
    # Basic data fields
    title = models.CharField(max_length=200)
    description = models.TextField()
    status_choices = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
    ]
    status = models.CharField(max_length=20, choices=status_choices, default='pending')
    feedback = models.TextField(blank=True, null=True) 
    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return self.title