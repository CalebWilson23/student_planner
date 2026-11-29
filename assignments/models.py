from django.db import models
from django.conf import settings

# Create your models here.


# Represents one school assignment in the database
class Assignment(models.Model):

    
        # Requires every assignment to belong to a user
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    # Name of the assignment
    title = models.CharField(max_length=200)

    # Class or course the assignment belongs to
    course = models.CharField(max_length=100)

    # Extra information about the assignment
    description = models.TextField(blank=True)

    # Date the assignment is due
    due_date = models.DateField()

    # Choices available for assignment priority
    PRIORITY_CHOICES = [
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    ]

    # Stores the selected priority
    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES
    )

    # False means unfinished; True means completed
    completed = models.BooleanField(default=False)