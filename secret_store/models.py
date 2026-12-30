 
from django.db import models
from django.contrib.auth.models import User
 
 
class Secret(models.Model):
 
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='secrets'
    )
 
    name = models.CharField(max_length=150)
 
    description = models.TextField(blank=True)
 
    category = models.CharField(max_length=100)
 
    environment = models.CharField(max_length=100)
 
    encrypted_data = models.TextField()
 
    created_at = models.DateTimeField(auto_now_add=True)
 
    updated_at = models.DateTimeField(auto_now=True)
 
    def __str__(self):
        return self.name