from django.contrib import admin
from django.urls import path
from CRUD import views

urlpatterns = [
    path('', views.obtener_datos_api, name = 'listar_clientes'),
    path('agregar/', views.agregar_cliente, name='agregar_cliente')
]
