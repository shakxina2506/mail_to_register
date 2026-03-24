from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import FeedbackForm
from .models import Post,Feedback

@login_required
def home(request):
    posts = Post.objects.all()
    return render(request, 'home.html', {'posts':posts})


@login_required
def post_detail(request,slug):
    post = get_object_or_404(Post,slug=slug)
    return render(request, 'post_detail.html', {'post':post})


@login_required
def about(request):
    posts = Post.objects.all()
    return render(request, 'about.html', {'posts':posts})


def feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            request.session['user_name'] = form.cleaned_data.get('name')
            form.save()
            return redirect('thanks')
    else:
        form = FeedbackForm()
    return render(request, 'feedback.html', {'form': form})


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})
