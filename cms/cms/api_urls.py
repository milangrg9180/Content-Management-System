from django.urls import include, path
from rest_framework.routers import DefaultRouter

from blog.views import BlogViewSet
from contact.views import ContactMessageViewSet
from homepage.views import HomepageSectionViewSet
from services.views import ServiceViewSet

router = DefaultRouter()
router.register("blogs", BlogViewSet, basename="blog-api")
router.register("services", ServiceViewSet, basename="service-api")
router.register("contacts", ContactMessageViewSet, basename="contact-api")
router.register("homepage-sections", HomepageSectionViewSet, basename="homepage-section-api")

urlpatterns = [
    path("", include(router.urls)),
]
