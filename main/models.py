from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    role_choices = (
        ('Client', 'CLIENT'),
        ('Provider', 'PROVIDER'),
    )
    role = models.CharField(max_length=20, choices=role_choices, default='Client')
    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.username} ({self.role})"
    
class TrainerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField()
    experience = models.IntegerField(default=0)
    specialization = models.CharField(max_length=255)

    def __str__(self):
        return self.user.username
    
class Program(models.Model):
    trainer = models.ForeignKey(TrainerProfile, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    duration_weeks = models.IntegerField(help_text="Duration in weeks")
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f"{self.title} - {self.trainer.user.username}"
    
class Enrollment(models.Model):
    client = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'CLIENT'})
    program = models.ForeignKey(Program, on_delete=models.CASCADE)
    start_date = models.DateField(auto_now_add=True)
    active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('client', 'program')
    
    def __str__(self):
        return f"{self.client.username} enrolled in {self.program.title}"