from django.db import models

# Create your models here.
class Service(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, help_text="Bootstrap icon class")
    description = models.TextField()

    def __str__(self):
        return self.name