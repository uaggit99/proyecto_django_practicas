from datetime import datetime
from django.http import HttpResponse, Http404
from django.shortcuts import render, redirect


# Create your views here.
def libros(request, nombre=None, autor=None):
    if nombre and autor:
        return HttpResponse(f'Soy vista de libros y autores')
    elif nombre:
        return HttpResponse(f'soy solo lista de libros')
    elif autor:
        return HttpResponse(f'soy sol lista de autores')
    else:
        return HttpResponse(f'soy page sin parametros')

def enSistema(request):
    return redirect('/libros/')

def libros2(request):
    try:
        datos_libros={
            'nombre':'Cien años de soledad',
            'autor':'gabriel garcia marquez',
            'fecha_hoy':datetime.now(),
            'precio':50,
        }

        return render(request, 'libros/index.html', datos_libros)
    except Exception as e:
        raise Http404('libro NO encontrado')

def detallelibro(request):
    try:

        detalle={
            'nombreLibro':''' Cien años de soledad es una novela de Gabriel Garcia de Colombia'''
        }
        return render (request, 'libros/detalle.html', detalle)
    except Exception as e:
        raise Http404('Detalle libro ruta no valida')










