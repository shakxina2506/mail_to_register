from django import forms
from .models import Feedback
from .models import  Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title','content']

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['name', 'email','question','is_active']