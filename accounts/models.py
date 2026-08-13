from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    is_approved = models.BooleanField(default=False)

    def save(self,  *args, **kwargs):
        if self.is_superuser:
            self.is_staff = True

        if self.is_staff:
            self.is_approved = True

        super().save(*args, **kwargs)

    def __str__(self):
        return self.username
