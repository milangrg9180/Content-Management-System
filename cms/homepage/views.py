from django.shortcuts import render
from rest_framework import viewsets

from .serializers import HomepageSectionSerializer
from .models import HomepageSection
from blog.models import Blog
from services.models import Service


def home(request):
    sections = HomepageSection.objects.all()
    services = Service.objects.all()
    blogs = Blog.objects.filter(is_published=True)
    return render(request, "home.html", {"sections": sections, "services": services, "blogs": blogs})


class HomepageSectionViewSet(viewsets.ModelViewSet):
    queryset = HomepageSection.objects.all().order_by("title")
    serializer_class = HomepageSectionSerializer
