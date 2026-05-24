from django.contrib import admin
from .models import BlogPost, Contact

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    fields = ('title', 'content', 'image', 'created_at', 'updated_at')
    list_display = ('title', 'created_at', 'updated_at')

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    fields  = ('name','email','message')
    list_display = ('name', 'email', 'message')