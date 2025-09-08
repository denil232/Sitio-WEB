from django.shortcuts import render,HttpResponse

# Create your views here.
def home(request):
    return render(request,"core/home.html")

def galeria(request):
    return render(request,"core/galeria.html")

def quienes(request):
    return render(request, 'core/quienes.html')

def preguntas(request):
    return render(request, 'core/preguntas.html')

def galeria(request):
    return render(request, 'core/galeria.html')

def preguntas(request):
    return render(request, 'core/preguntas.html')



