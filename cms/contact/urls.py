from django.urls import path
from .views import contact_view
from .views import signup

urlpatterns = [
    path('', contact_view, name='contact'),
    path('signup/', signup, name='signup'),
]
