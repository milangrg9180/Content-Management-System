from django.urls import path
from .views import blog_create, blog_delete, blog_edit, blog_page

urlpatterns = [
    path('', blog_page, name='blog'),
    path('create/', blog_create, name='blog_create'),
    path('<int:id>/edit/', blog_edit, name='blog_edit'),
    path('<int:id>/delete/', blog_delete, name='blog_delete'),
    path('<int:id>/', blog_page, name='blog_detail'),
]
