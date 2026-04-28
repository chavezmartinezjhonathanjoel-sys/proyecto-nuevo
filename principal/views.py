from django.shortcuts import render

def inicio(request):
    # Datos que enviaremos a la plantilla
    contexto = {
        'nombre': 'Mundo'
    }
    # render(petición, archivo_html, datos)
    return render(request, 'principal/inicio.html', contexto)


def base(request):
    # Datos que enviaremos a la plantilla
    contexto = {
        'nombre': 'Mundo'
    }
    # render(petición, archivo_html, datos)
    return render(request, 'principal/base.html', contexto)


def servicios(request):
    # Datos que enviaremos a la plantilla
    contexto = {
        'nombre': 'Mundo'
    }
    # render(petición, archivo_html, datos)
    return render(request, 'principal/servicios.html', contexto)

def contacto(request):
    # Datos que enviaremos a la plantilla
    contexto = {
        'nombre': 'Mundo'
    }
    # render(petición, archivo_html, datos)
    return render(request, 'principal/contacto.html', contexto)

def usuario(request):
    # Datos que enviaremos a la plantilla
    contexto = {
        'nombre': 'Mundo'
    }
    # render(petición, archivo_html, datos)
    return render(request, 'principal/usuario.html', contexto)

def salir(request):
    # Datos que enviaremos a la plantilla
    contexto = {
        'nombre': 'Mundo'
    }
    # render(petición, archivo_html, datos)
    return render(request, 'principal/salir.html', contexto)


