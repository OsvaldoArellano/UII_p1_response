from django.shortcuts import render, HttpResponse

# Create your views here.

def inicio(request):
    return HttpResponse('<h1>Hola Osvaldo Arellano Gpo 5ºJ</h1>')