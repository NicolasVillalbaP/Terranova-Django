from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    # username, first_name, last_name, email, password vienen de AbstractUser
    cedula = models.CharField(max_length=50, unique=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.username} ({self.email})"
