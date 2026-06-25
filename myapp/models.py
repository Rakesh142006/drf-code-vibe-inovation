from django.db import models

# Create your models here.
class user(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    image = models.ImageField(upload_to='user_images/', blank=True,null=True)

    def __str__(self):
        return self.name
