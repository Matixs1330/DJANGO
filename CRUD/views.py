from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
import requests 


url = "http://192.168.56.1:3000"

def obtener_datos_api(request):
    datosClientes = f"{url}/clientes"
    response = requests.get(datosClientes)
    if response.status_code == 200:
        datos = response.json()
    else:
        datos = {}
    return render(request, 'myapp/index.html', {'datos':datos})

@csrf_exempt
def agregar_cliente(request):
    if request.method == "POST":
        nuevo_cliente = {
            "nombre": request.POST.get('nombre'),
            "apellido": request.POST.get('apellido'),
            "rut": request.POST.get('rut'),
            "correo": request.POST.get('correo'),
            "direccion": request.POST.get('direccion'),
            "telefono": request.POST.get('telefono'),                
        }
        requests.post(f"{url}/clientes", json=nuevo_cliente)
        return redirect("listar_clientes")


@csrf_exempt
def actualizar_cliente(request, id):
    if request.method == "POST":
        cliente_actualizado = {
            "nombre": request.POST.get('nombre'),
            "apellido": request.POST.get('apellido'),
            "rut": request.POST.get('rut'),
            "correo": request.POST.get('correo'),
            "direccion": request.POST.get('direccion'),
            "telefono": request.POST.get('telefono'),
        }
        requests.put(f"{url}/clientes/{id}", json=cliente_actualizado)
        return redirect("listar_clientes")

def eliminarCliente(request, id):
    requests.delete(f"{url}/clientes/{id}")
    return redirect("listar_clientes")