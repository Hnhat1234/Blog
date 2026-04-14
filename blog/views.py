from django.shortcuts import render
from .models import Post 

# Create your views here.

def Details(request):
   Blog = Post.objects.all()

   context = {
       'blogs': Blog
   }
   return render(request, 'blog/templates/index.html', context)

def Read(request, id):
    Blog_id = Post.objects.filter(id = id).first()
    context = {'post' : Blog_id}
    path = "blog/templates/pages.html"
    return render(request, path, context)    
