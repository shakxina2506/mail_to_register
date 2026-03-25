from django.shortcuts import render, redirect
from .forms import FeedbackForm, PostForm
from .models import Post, Feedback


def home(request):
    posts = Post.objects.all()
    return render(request, 'home.html', {'posts': posts})

def post(request):
    posts = Post.objects.filter(is_active=True)
    return render(request, 'post.html', {'posts': posts})



def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = PostForm()
    return redirect('post_list.html',{'form': form})


def about(request):
    return render(request, 'about.html')

def feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('feedback')

    else:
        form = FeedbackForm()
    context = {
        'form':form,
        'feedback':Feedback.objects.filter(is_active=True).order_by('-created_at')
     }
    return render(request,'feedback.html',context)

