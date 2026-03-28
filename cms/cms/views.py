from django.shortcuts import render
from blog.models import Blog
from services.models import Service
from homepage.models import HomepageSection

def home(request):
    sections = HomepageSection.objects.all()
    services = Service.objects.all()
    blogs = Blog.objects.filter(is_published=True)[:3]

    context = {
        'sections': sections,
        'services': services,
        'blogs': blogs
    }
    return render(request, 'home.html', context)