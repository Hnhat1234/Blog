from django.shortcuts import render
from django.core.paginator import Paginator 
from .models import Post 

# Create your views here.

def Details(request):
   Blog = Post.objects.all().order_by('-created_at')
   
   page = Paginator(Blog, 5)
   page_number = request.GET.get('page')
   page_obj = page.get_page(page_number)
   
   context = {
       'page_obj': page_obj,
       'blogs': page_obj.object_list
   }
   return render(request, 'blog/templates/index.html', context)

def Read(request, id):
    Blog_id = Post.objects.filter(id = id).first()
    context = {'post' : Blog_id}
    path = "blog/templates/pages.html"
    return render(request, path, context)    
