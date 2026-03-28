from django.db import models

# Create your models here.

class HomepageSection(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, blank=True)
    image = models.ImageField(upload_to='homepage/', blank=True)

    def __str__(self):
        return self.title