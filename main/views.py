from django.shortcuts import render
from .models import Worker, Client

def index(request):
    all_workers = Worker.objects.all()
    all_clients = Client.objects.all()
    return render(request, 'main/index.html', {'workers': all_workers, 'clients': all_clients})

def about(request):
    return render(request, 'main/about.html')

def contacts(request):
    return render(request, 'main/contacts.html')