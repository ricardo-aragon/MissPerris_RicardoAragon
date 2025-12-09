from django.contrib import admin
from .models import Mascota, Cliente, Empleado, Usuario, Solicitud

# admin 

'''
funciones para al administrador de django, con estos podemos indicarle al administrador
de django que puede y no controlar
'''

@admin.register(Mascota)
class MascotaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'raza', 'estado']
    list_filter = ['estado']
    search_fields = ['nombre', 'raza']


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['nombre_cleinte', 'apellido', 'correo', 'telefono', 'estado']
    list_filter = ['estado']
    search_fields = ['nombre_cleinte', 'apellido', 'correo', 'run']


@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ['nombre_empleado', 'apellido_empledo', 'ocupacion', 'estado']
    list_filter = ['ocupacion', 'estado']
    search_fields = ['nombre_empleado', 'apellido_empledo', 'run']


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ['nombre_usuario', 'run_usuario', 'estado']
    list_filter = ['estado']
    search_fields = ['nombre_usuario', 'run_usuario']


@admin.register(Solicitud)
class SolicitudAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre_mascota', 'name_cliente', 'fecha', 'estado']
    list_filter = ['estado', 'fecha']
    search_fields = ['detalle', 'nombre_mascota__nombre', 'name_cliente__nombre_cleinte']
    date_hierarchy = 'fecha'

