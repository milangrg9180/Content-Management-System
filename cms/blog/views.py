from django.shortcuts import get_object_or_404, redirect, render
from rest_framework import viewsets

from .forms import BlogForm
from .models import Blog
from .serializers import BlogSerializer

def blog_page(request, id=None):
    blogs = Blog.objects.filter(is_published=True).order_by('-created_at')
    selected_blog = None

    if id:
        selected_blog = get_object_or_404(Blog, id=id, is_published=True)

    return render(request, 'blog.html', {
        'blogs': blogs,
        'selected_blog': selected_blog
    })


def blog_create(request):
    form = BlogForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("blog")
    return render(request, "blog_form.html", {"form": form, "page_title": "Create Blog"})


def blog_edit(request, id):
    blog = get_object_or_404(Blog, id=id)
    form = BlogForm(request.POST or None, request.FILES or None, instance=blog)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("blog_detail", id=blog.id)
    return render(request, "blog_form.html", {"form": form, "page_title": "Edit Blog"})


def blog_delete(request, id):
    blog = get_object_or_404(Blog, id=id)
    if request.method == "POST":
        blog.delete()
        return redirect("blog")
    return render(request, "confirm_delete.html", {"item_name": blog.title, "cancel_url": "blog"})


class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all().order_by("-created_at")
    serializer_class = BlogSerializer
