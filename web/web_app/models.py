from django.db import models

class  PersonalInfo(models.Model):
    name = models.CharField(max_length = 100)
    email = models.EmailField()

    def __str__(self):
        return self.name

class ProfileInfo(models.Model):
    avatar = models.ImageField(default = None, upload_to = 'images/')
    bio = models.TextField(blank = True, null = True)

    def __str__(self):
        return f'{self.id}'

class AddressInfo(models.Model):
    name = models.CharField(max_length = 200)
    city = models.CharField(max_length = 100)

    def __str__(self):
        return self.name
