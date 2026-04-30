from django.shortcuts import render, redirect
from .models import Gasto

# MENU PRINCIPAL (LISTA)
def lista_gastos(request):
    gastos = Gasto.objects.all()
    return render(request, 'lista.html', {'gastos': gastos})

# CREAR
def crear_gasto(request):
    if request.method == 'POST':
        Gasto.objects.create(
            descripcion=request.POST['descripcion'],
            monto=request.POST['monto'],
            fecha=request.POST['fecha']
        )
        return redirect('lista')
    return render(request, 'crear.html')

# EDITAR
def editar_gasto(request, id):
    gasto = Gasto.objects.get(id=id)
    if request.method == 'POST':
        gasto.descripcion = request.POST['descripcion']
        gasto.monto = request.POST['monto']
        gasto.fecha = request.POST['fecha']
        gasto.save()
        return redirect('lista')
    return render(request, 'editar.html', {'gasto': gasto})

# ELIMINAR
def eliminar_gasto(request, id):
    gasto = Gasto.objects.get(id=id)
    gasto.delete()
    return redirect('lista')