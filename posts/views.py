from django.http import HttpResponse
from django.shortcuts import render

from posts.models import Post


# Create your views here.
def index(request):
    posts = Post.objects.all()
    return render(request, 'index.html', context={'posts': posts})


def post(request, post_id):
    post = Post.objects.get(id=post_id)
    return render(request, 'posts.html', context={'posts': post})