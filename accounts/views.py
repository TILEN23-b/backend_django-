from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def home(request):
    return HttpResponse("<h1>wellome back tilen</h1><br><p>Welcome to the accounts page</p>")