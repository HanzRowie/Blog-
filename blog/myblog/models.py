from django.db import models

# Create your models here.

class BlogPost(models.Model):
    title =  models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now_add=True)
    image =  models.ImageField(upload_to='blog_images/', blank=True, null=True)

    def __str__(self):
        return self.title
    

class Contact(models.Model):
    name = models.CharField(max_length=100 )
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.name
    