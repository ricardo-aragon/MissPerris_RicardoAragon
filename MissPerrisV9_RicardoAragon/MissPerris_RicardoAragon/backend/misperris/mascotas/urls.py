from django.urls import path
from . import views

app_name = 'mascotas'

urlpatterns = [
    # URLs públicas
    path('', views.index, name='index'),
    path('login/', views.login, name='login'),
    path('galeria/', views.galeria, name='galeria'),
    path('quienes-somos/', views.quienes_somos, name='quienes_somos'),
    path('formulario/', views.formulario, name='formulario'),
    
    # Panel de administración
    path('panel/', views.panel_admin, name='panel_admin'),
    
    # Mascotas
    path('panel/mascotas/', views.mascotas_lista, name='mascotas_lista'),
    path('panel/mascotas/crear/', views.mascota_crear, name='mascota_crear'),
    path('panel/mascotas/<int:pk>/editar/', views.mascota_editar, name='mascota_editar'),
    path('panel/mascotas/<int:pk>/eliminar/', views.mascota_eliminar, name='mascota_eliminar'),
    
    # Clientes
    path('panel/clientes/', views.clientes_lista, name='clientes_lista'),
    path('panel/clientes/crear/', views.cliente_crear, name='cliente_crear'),
    path('panel/clientes/<int:pk>/editar/', views.cliente_editar, name='cliente_editar'),
    path('panel/clientes/<int:pk>/eliminar/', views.cliente_eliminar, name='cliente_eliminar'),
    
    # Empleados
    path('panel/empleados/', views.empleados_lista, name='empleados_lista'),
    path('panel/empleados/crear/', views.empleado_crear, name='empleado_crear'),
    path('panel/empleados/<int:pk>/editar/', views.empleado_editar, name='empleado_editar'),
    path('panel/empleados/<int:pk>/eliminar/', views.empleado_eliminar, name='empleado_eliminar'),
    
    # Usuarios
    path('panel/usuarios/', views.usuarios_lista, name='usuarios_lista'),
    path('panel/usuarios/crear/', views.usuario_crear, name='usuario_crear'),
    path('panel/usuarios/<int:pk>/editar/', views.usuario_editar, name='usuario_editar'),
    path('panel/usuarios/<int:pk>/eliminar/', views.usuario_eliminar, name='usuario_eliminar'),
    
    # Solicitudes
    path('panel/solicitudes/', views.solicitudes_lista, name='solicitudes_lista'),
    path('panel/solicitudes/crear/', views.solicitud_crear, name='solicitud_crear'),
    path('panel/solicitudes/<int:pk>/editar/', views.solicitud_editar, name='solicitud_editar'),
    path('panel/solicitudes/<int:pk>/eliminar/', views.solicitud_eliminar, name='solicitud_eliminar'),

    # Sugerencias
    path('panel/sugerencias/', views.sugerencias_lista, name='sugerencias_lista'),
    path('panel/sugerencias/<int:pk>/', views.sugerencia_detalle, name='sugerencia_detalle'),
    path('panel/sugerencias/<int:pk>/cambiar-estado/', views.sugerencia_cambiar_estado, name='sugerencia_cambiar_estado'),
    path('panel/sugerencias/<int:pk>/eliminar/', views.sugerencia_eliminar, name='sugerencia_eliminar'),

]