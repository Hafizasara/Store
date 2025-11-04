from django.db import models

class Flowers(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='flowers/', blank=True, null=True)

    def __str__(self):
        return self.name
