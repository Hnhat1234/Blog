import math

from django.core.paginator import Paginator
from django.shortcuts import render

from .models import Post

# Create your views here.

def Details(request):
   blog_posts = Post.objects.all().order_by('-created_at')

   page = Paginator(blog_posts, 5)
   page_number = request.GET.get('page')
   page_obj = page.get_page(page_number)

   for post in page_obj.object_list:
       post.read_time = max(1, math.ceil(len(post.content.split()) / 200))

   page_start = ((page_obj.number - 1) * page.per_page) + 1 if page_obj.paginator.count else 0
   page_end = page_start + len(page_obj.object_list) - 1 if page_obj.object_list else 0

   context = {
       'page_obj': page_obj,
       'total_posts': page_obj.paginator.count,
       'page_start': page_start,
       'page_end': page_end,
   }
   return render(request, 'blog/templates/index.html', context)

def Read(request, id):
    post = Post.objects.filter(id=id).first()
    if post:
        post.read_time = max(1, math.ceil(len(post.content.split()) / 200))

    context = {'post': post}
    path = "blog/templates/pages.html"
    return render(request, path, context)    
