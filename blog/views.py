import math

from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Post

def details(request):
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


def read(request, id):
    post = get_object_or_404(Post, id=id)
    post.read_time = max(1, math.ceil(len(post.content.split()) / 200))

    context = {'post': post}
    return render(request, 'blog/templates/pages.html', context)
