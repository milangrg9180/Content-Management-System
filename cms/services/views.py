from django.shortcuts import get_object_or_404, redirect, render
from rest_framework import viewsets

from .forms import ServiceForm
from .models import Service
from .serializers import ServiceSerializer

def services_page(request, id=None):
    services = Service.objects.all()
    selected_service = None

    if id:
        selected_service = get_object_or_404(Service, id=id)

    return render(request, 'services.html', {
        'services': services,
        'selected_service': selected_service
    })


def service_create(request):
    form = ServiceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("services")
    return render(request, "service_form.html", {"form": form, "page_title": "Create Service"})


def service_edit(request, id):
    service = get_object_or_404(Service, id=id)
    form = ServiceForm(request.POST or None, instance=service)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("service_detail", id=service.id)
    return render(request, "service_form.html", {"form": form, "page_title": "Edit Service"})


def service_delete(request, id):
    service = get_object_or_404(Service, id=id)
    if request.method == "POST":
        service.delete()
        return redirect("services")
    return render(request, "confirm_delete.html", {"item_name": service.name, "cancel_url": "services"})


class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all().order_by("name")
    serializer_class = ServiceSerializer
