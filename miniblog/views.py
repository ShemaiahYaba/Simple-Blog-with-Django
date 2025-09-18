from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Post
from .forms import PostForm

def home(request):
    posts = Post.objects.all().order_by("-created_at")
    return render(request, "miniblog/home.html", {"posts": posts})

def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = PostForm()
    return render(request, "miniblog/create_post.html", {"form": form})

def api_posts(request):
    data = list(Post.objects.values("title", "body", "created_at"))
    return JsonResponse(data, safe=False)
