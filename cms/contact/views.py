from django.shortcuts import redirect, render
from rest_framework import viewsets
from .forms import RegisterForm
from .models import ContactMessage
from .serializers import ContactMessageSerializer
def contact_view(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            subject=request.POST['subject'],
            message=request.POST['message']
        )
        return redirect('contact')
    return render(request, 'contact.html')
def signup(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("home")
    return render(request, "Signup.html", {"form": form})
class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all().order_by("-created_at")
    serializer_class = ContactMessageSerializer