from django.db import models
from django.contrib.auth.models import User

class Ride(models.Model):
    status_choices = [
        ('requested', 'Requested'),
        ('accepted', 'Accepted'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    ]
    rider=models.ForeignKey(User, related_name='rides_as_rider', on_delete=models.CASCADE)
    driver=models.ForeignKey(User,related_name='rides_as_driver', on_delete=models.SET_NULL, null=True, blank=True)
    current_location = models.CharField(max_length=200,null=True,blank=True)
    pickup_location = models.CharField(max_length=255)
    dropoff_location = models.CharField(max_length=255)
    status = models.CharField(max_length=20,choices=status_choices ,default='requested')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Ride {self.id} - {self.rider.username} to {self.dropoff_location} | Status: {self.status}"

