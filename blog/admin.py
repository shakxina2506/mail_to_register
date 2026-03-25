from django.contrib import admin
from .models import Post
from .models import Feedback

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'content')

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('name', 'email','question','is_active')



