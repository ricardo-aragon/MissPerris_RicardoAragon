from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.cache import cache
from django.conf import settings
import requests 

# Create your views here.
from .models import Mascota, Cliente, Solicitud, Empleado, Usuario
from .form import SolicitudCompletaForm, MascotaForm, ClienteForm, EmpleadoForm, UsuarioForm, SolicitudForm

def index(request):

    user = {
        'autentication': False,
        'username': 'Inacapito'
    }

    context = {'user': user}
    return render(request, 'mascotas/index.html', context)

# sistema para identificar usuarios con rol de empleado y redirigirlos a el panel de adminitracion
def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        try:
            usuario = Usuario.objects.get(nombre_usuario=username)
        except Usuario.DoesNotExist:
            return render(request, 'mascotas/login.html', {'error': 'Usuario no encontrado'})
        
        
        if usuario.password != password:
            return render(request, 'mascotas/login.html', {'error': 'Contraseña incorrecta'})
        
        run_user = usuario.run_usuario

        
        if Empleado.objects.filter(run=run_user).exists():
            
            request.session['es_empleado'] = True
            request.session['usuario_id'] = usuario.id
            request.session['username'] = usuario.nombre_usuario
            return redirect('mascotas:panel_admin')
        elif Cliente.objects.filter(run=run_user).exists():
            
            request.session['es_empleado'] = False
            request.session['usuario_id'] = usuario.id
            request.session['username'] = usuario.nombre_usuario
            return redirect('mascotas:index')  
        else:
            return render(request, 'mascotas/login.html', {'error': 'RUN no asociado a ningún usuario'})

    return render(request, 'mascotas/login.html')


# metodo para mostrar las mascotas disponibles en la web
# recientemente Cache agregado, esto permite al sistema almacenar datos en la RAM y evitar procesos repetitivos
def galeria(request):
    cache_key = "galeria_mascotas"
    mascotas = cache.get(cache_key)

    if mascotas is None:
        print("⚠ No estaba en caché → consultando BD y guardando...")
        mascotas = list(Mascota.objects.all())
        cache.set(cache_key, mascotas, settings.CACHE_TIMEOUT_GALERIA)
    else:
        print("✔ Recuperado desde CACHÉ → no se consultó la BD")

    return render(request, 'mascotas/galeria.html', {'mascotas': mascotas})


def quienes_somos(request):
    return render(request, 'mascotas/quienes_somos.html')

def formulario(request):
    mascotas = Mascota.objects.all()
    if request.method == 'POST':
        form = SolicitudCompletaForm(request.POST)
        
        if form.is_valid():
            cliente, created = Cliente.objects.get_or_create(
                run=form.cleaned_data['run'],
                defaults={
                    'nombre_cleinte': form.cleaned_data['nombre_cleinte'],
                    'apellido': form.cleaned_data['apellido'],
                    'correo': form.cleaned_data['correo'],
                    'telefono': form.cleaned_data['telefono']
                }
            )
            
            if not created:
                cliente.nombre_cleinte = form.cleaned_data['nombre_cleinte']
                cliente.apellido = form.cleaned_data['apellido']
                cliente.correo = form.cleaned_data['correo']
                cliente.telefono = form.cleaned_data['telefono']
                cliente.save()
            
            solicitud = Solicitud.objects.create(
                name_cliente=cliente,
                nombre_mascota=form.cleaned_data['nombre_mascota'],
                detalle=form.cleaned_data['detalle']
            )
            
            sugerencia_tipo = form.cleaned_data.get('sugerencia_tipo')
            sugerencia_enviada = False
            
            if sugerencia_tipo:  
                sugerencia_asunto = form.cleaned_data.get('sugerencia_asunto', '').strip()
                sugerencia_mensaje = form.cleaned_data.get('sugerencia_mensaje', '').strip()
                
                if sugerencia_asunto and sugerencia_mensaje:
                    usuario_id = None
                    try:
                        usuario = Usuario.objects.get(run_usuario=form.cleaned_data['run'])
                        usuario_id = usuario.id
                    except Usuario.DoesNotExist:
                        pass  
                    
                    nombre_completo = f"{form.cleaned_data['nombre_cleinte']} {form.cleaned_data['apellido']}"
                    api_payload = {
                        'nombre_contacto': nombre_completo,
                        'email_contacto': form.cleaned_data['correo'],
                        'telefono_contacto': form.cleaned_data.get('telefono', ''),
                        'tipo': sugerencia_tipo,
                        'asunto': sugerencia_asunto,
                        'mensaje': sugerencia_mensaje,
                        'usuario': usuario_id
                    }
                    
                    try:
                        api_url = 'http://localhost:8001/api/sugerencias/'
                        response = requests.post(
                            api_url, 
                            json=api_payload, 
                            timeout=5
                        )
                        
                        if response.status_code == 201:
                            sugerencia_enviada = True
                    except requests.exceptions.RequestException as e:

                        print(f"Error al enviar sugerencia a la API: {e}")
            
            if sugerencia_enviada:
                messages.success(
                    request, 
                    f'¡Solicitud enviada exitosamente para {solicitud.nombre_mascota.nombre}! '
                    f'Tu sugerencia también ha sido registrada. Nos contactaremos contigo pronto.'
                )
            else:
                messages.success(
                    request, 
                    f'¡Solicitud enviada exitosamente! Nos contactaremos contigo pronto para la '
                    f'adopción de {solicitud.nombre_mascota.nombre}.'
                )
            
            return redirect('mascotas:formulario')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = SolicitudCompletaForm()
    
    context = {
        'form': form,
        'mascotas': Mascota.objects.filter(estado='ACT')
    }

    return render(request, 'mascotas/formulario.html', context)

def empleado_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.session.get('es_empleado'):
            messages.error(request, 'Debes iniciar sesión como empleado')
            return redirect('mascotas:login')
        return view_func(request, *args, **kwargs)
    return wrapper

# panel que muestras las funcionalidades que los administradores pueden ejercer
# muestra funciones que le permiten leer, editar, actualizar, eliminar. datos almacenados dentro de la base de datos
@empleado_required
def panel_admin(request):
    cache_key = "dashboard_stats"
    stats = cache.get(cache_key)

    if stats is None:
        stats = {
            'total_mascotas': Mascota.objects.count(),
            'total_clientes': Cliente.objects.count(),
            'total_empleados': Empleado.objects.count(),
            'total_solicitudes': Solicitud.objects.count(),
        }
        cache.set(cache_key, stats, settings.CACHE_TIMEOUT_ESTADISTICAS)

    return render(request, 'mascotas/panel/dashboard.html', stats)



@empleado_required
def mascotas_lista(request):
    cache_key = "mascotas_activas"
    mascotas = cache.get(cache_key)

    if mascotas is None:
        mascotas = list(Mascota.objects.filter(estado='ACT'))
        cache.set(cache_key, mascotas, settings.CACHE_TIMEOUT_MASCOTAS)

    return render(request, 'mascotas/panel/mascotas_lista.html', {'mascotas': mascotas})


@empleado_required
def mascota_crear(request):
    if request.method == 'POST':
        form = MascotaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            cache.delete("mascotas_activas")
            cache.delete("galeria_mascotas")
            cache.delete("dashboard_stats")
            messages.success(request, 'Mascota creada exitosamente')
            return redirect('mascotas:mascotas_lista')
    else:
        form = MascotaForm()
    return render(request, 'mascotas/panel/mascota_form.html', {'form': form, 'accion': 'Crear'})


@empleado_required
def mascota_editar(request, pk):
    mascota = get_object_or_404(Mascota, pk=pk)
    if request.method == 'POST':
        form = MascotaForm(request.POST, request.FILES, instance=mascota)
        if form.is_valid():
            form.save()
            cache.delete("mascotas_activas")
            cache.delete("galeria_mascotas")
            cache.delete("dashboard_stats")
            messages.success(request, 'Mascota actualizada exitosamente')
            return redirect('mascotas:mascotas_lista')
    else:
        form = MascotaForm(instance=mascota)
    return render(request, 'mascotas/panel/mascota_form.html', {'form': form, 'accion': 'Editar'})


@empleado_required
def mascota_eliminar(request, pk):
    mascota = get_object_or_404(Mascota, pk=pk)
    if request.method == 'POST':
        mascota.delete()
        cache.delete("mascotas_activas")
        cache.delete("galeria_mascotas")
        cache.delete("dashboard_stats")
        messages.success(request, 'Mascota eliminada exitosamente')
        return redirect('mascotas:mascotas_lista')
    return render(request, 'mascotas/panel/mascota_confirmar_eliminar.html', {'mascota': mascota})


@empleado_required
def clientes_lista(request):
    clientes = Cliente.objects.all()
    return render(request, 'mascotas/panel/clientes_lista.html', {'clientes': clientes})

@empleado_required
def cliente_crear(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            cache.delete("dashboard_stats")
            messages.success(request, 'Cliente creado exitosamente')
            return redirect('mascotas:clientes_lista')
    else:
        form = ClienteForm()
    return render(request, 'mascotas/panel/cliente_form.html', {'form': form, 'accion': 'Crear'})

@empleado_required
def cliente_editar(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            cache.delete("dashboard_stats")
            messages.success(request, 'Cliente actualizado exitosamente')
            return redirect('mascotas:clientes_lista')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'mascotas/panel/cliente_form.html', {'form': form, 'accion': 'Editar'})

@empleado_required
def cliente_eliminar(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        cliente.delete()
        cache.delete("dashboard_stats")
        messages.success(request, 'Cliente eliminado exitosamente')
        return redirect('mascotas:clientes_lista')
    return render(request, 'mascotas/panel/cliente_confirmar_eliminar.html', {'cliente': cliente})


@empleado_required
def empleados_lista(request):
    empleados = Empleado.objects.all()
    return render(request, 'mascotas/panel/empleados_lista.html', {'empleados': empleados})

@empleado_required
def empleado_crear(request):
    if request.method == 'POST':
        form = EmpleadoForm(request.POST)
        if form.is_valid():
            form.save()
            cache.delete("dashboard_stats")
            messages.success(request, 'Empleado creado exitosamente')
            return redirect('mascotas:empleados_lista')
    else:
        form = EmpleadoForm()
    return render(request, 'mascotas/panel/empleado_form.html', {'form': form, 'accion': 'Crear'})

@empleado_required
def empleado_editar(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        form = EmpleadoForm(request.POST, instance=empleado)
        if form.is_valid():
            form.save()
            cache.delete("dashboard_stats")
            messages.success(request, 'Empleado actualizado exitosamente')
            return redirect('mascotas:empleados_lista')
    else:
        form = EmpleadoForm(instance=empleado)
    return render(request, 'mascotas/panel/empleado_form.html', {'form': form, 'accion': 'Editar'})

@empleado_required
def empleado_eliminar(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        empleado.delete()
        cache.delete("dashboard_stats")
        messages.success(request, 'Empleado eliminado exitosamente')
        return redirect('mascotas:empleados_lista')
    return render(request, 'mascotas/panel/empleado_confirmar_eliminar.html', {'empleado': empleado})


@empleado_required
def usuarios_lista(request):
    usuarios = Usuario.objects.all()
    return render(request, 'mascotas/panel/usuarios_lista.html', {'usuarios': usuarios})

@empleado_required
def usuario_crear(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            cache.delete("dashboard_stats")
            messages.success(request, 'Usuario creado exitosamente')
            return redirect('mascotas:usuarios_lista')
    else:
        form = UsuarioForm()
    return render(request, 'mascotas/panel/usuario_form.html', {'form': form, 'accion': 'Crear'})

@empleado_required
def usuario_editar(request, pk):
    usuario = get_object_or_404(Usuario, pk=pk)
    if request.method == 'POST':
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            cache.delete("dashboard_stats")
            messages.success(request, 'Usuario actualizado exitosamente')
            return redirect('mascotas:usuarios_lista')
    else:
        form = UsuarioForm(instance=usuario)
    return render(request, 'mascotas/panel/usuario_form.html', {'form': form, 'accion': 'Editar'})

@empleado_required
def usuario_eliminar(request, pk):
    usuario = get_object_or_404(Usuario, pk=pk)
    if request.method == 'POST':
        usuario.delete()
        cache.delete("dashboard_stats")
        messages.success(request, 'Usuario eliminado exitosamente')
        return redirect('mascotas:usuarios_lista')
    return render(request, 'mascotas/panel/usuario_confirmar_eliminar.html', {'usuario': usuario})


@empleado_required
def solicitudes_lista(request):
    solicitudes = Solicitud.objects.all().order_by('-fecha')
    return render(request, 'mascotas/panel/solicitudes_lista.html', {'solicitudes': solicitudes})

@empleado_required
def solicitud_crear(request):
    if request.method == 'POST':
        form = SolicitudForm(request.POST)
        if form.is_valid():
            form.save()
            cache.delete("dashboard_stats")
            messages.success(request, 'Solicitud creada exitosamente')
            return redirect('mascotas:solicitudes_lista')
    else:
        form = SolicitudForm()
    return render(request, 'mascotas/panel/solicitud_form.html', {'form': form, 'accion': 'Crear'})

@empleado_required
def solicitud_editar(request, pk):
    solicitud = get_object_or_404(Solicitud, pk=pk)
    if request.method == 'POST':
        form = SolicitudForm(request.POST, instance=solicitud)
        if form.is_valid():
            form.save()
            cache.delete("dashboard_stats")
            messages.success(request, 'Solicitud actualizada exitosamente')
            return redirect('mascotas:solicitudes_lista')
    else:
        form = SolicitudForm(instance=solicitud)
    return render(request, 'mascotas/panel/solicitud_form.html', {'form': form, 'accion': 'Editar'})

@empleado_required
def solicitud_eliminar(request, pk):
    solicitud = get_object_or_404(Solicitud, pk=pk)
    if request.method == 'POST':
        solicitud.delete()
        cache.delete("dashboard_stats")
        messages.success(request, 'Solicitud eliminada exitosamente')
        return redirect('mascotas:solicitudes_lista')
    return render(request, 'mascotas/panel/solicitud_confirmar_eliminar.html', {'solicitud': solicitud})

@empleado_required
def sugerencias_lista(request):
    estado = request.GET.get('estado', '')
    tipo = request.GET.get('tipo', '')
    buscar = request.GET.get('buscar', '')

    cache_key = f"sugerencias_{estado}_{tipo}_{buscar}"
    sugerencias = cache.get(cache_key)

    if sugerencias is None:
        try:
            api_url = 'http://localhost:8001/api/sugerencias/'

            params = {}
            if estado:
                params['estado'] = estado
            if tipo:
                params['tipo'] = tipo
            if buscar:
                params['search'] = buscar

            response = requests.get(api_url, params=params, timeout=10)

            if response.status_code == 200:
                data = response.json()
                sugerencias = (
                    data.get('results', data) if isinstance(data, dict)
                    else data
                )
            else:
                sugerencias = []

            cache.set(cache_key, sugerencias, settings.CACHE_TIMEOUT_API)

        except requests.exceptions.RequestException:
            sugerencias = []
            messages.error(request, 'Error al conectar con la API')

    stats = {
        'total': len(sugerencias),
        'pendientes': len([s for s in sugerencias if s.get('estado') == 'PENDIENTE']),
        'en_revision': len([s for s in sugerencias if s.get('estado') == 'EN_REVISION']),
        'resueltas': len([s for s in sugerencias if s.get('estado') == 'RESUELTA']),
    }

    context = {
        'sugerencias': sugerencias,
        'stats': stats,
        'filtro_estado': estado,
        'filtro_tipo': tipo,
        'buscar': buscar,
    }
    return render(request, 'mascotas/panel/sugerencias_lista.html', context)


@empleado_required
def sugerencia_detalle(request, pk):
    try:
        api_url = f'http://localhost:8001/api/sugerencias/{pk}/'
        response = requests.get(api_url, timeout=10)
        
        if response.status_code == 200:
            sugerencia = response.json()
        else:
            messages.error(request, 'No se pudo cargar la sugerencia')
            return redirect('mascotas:sugerencias_lista')
    except requests.exceptions.RequestException as e:
        messages.error(request, f'Error al conectar con la API: {str(e)}')
        return redirect('mascotas:sugerencias_lista')
    
    if request.method == 'POST':
        respuesta_admin = request.POST.get('respuesta_admin', '').strip()
        nuevo_estado = request.POST.get('estado', 'PENDIENTE')
        
        if respuesta_admin:
            try:
                login_url = 'http://localhost:8001/api/auth/login/'
                
                update_url = f'http://localhost:8001/api/sugerencias/{pk}/responder/'
                payload = {
                    'respuesta_admin': respuesta_admin,
                    'estado': nuevo_estado
                }
                                
                update_response = requests.patch(
                    f'http://localhost:8001/api/sugerencias/{pk}/',
                    json=payload,
                    timeout=10
                )
                
                if update_response.status_code in [200, 201]:
                    messages.success(request, 'Respuesta enviada exitosamente')
                    return redirect('mascotas:sugerencias_lista')
                else:
                    messages.error(request, 'Error al enviar la respuesta')
            except requests.exceptions.RequestException as e:
                messages.error(request, f'Error al conectar con la API: {str(e)}')
        else:
            messages.error(request, 'Debes escribir una respuesta')
    
    context = {
        'sugerencia': sugerencia
    }
    return render(request, 'mascotas/panel/sugerencia_detalle.html', context)


@empleado_required
def sugerencia_cambiar_estado(request, pk):
    if request.method == 'POST':
        nuevo_estado = request.POST.get('estado')
        
        try:
            api_url = f'http://localhost:8001/api/sugerencias/{pk}/'
            payload = {'estado': nuevo_estado}
            
            response = requests.patch(api_url, json=payload, timeout=10)
            
            if response.status_code in [200, 201]:
                messages.success(request, f'Estado cambiado a {nuevo_estado}')
            else:
                messages.error(request, 'Error al cambiar el estado')
        except requests.exceptions.RequestException as e:
            messages.error(request, f'Error al conectar con la API: {str(e)}')
    
    return redirect('mascotas:sugerencias_lista')


@empleado_required
def sugerencia_eliminar(request, pk):
    if request.method == 'POST':
        try:
            api_url = f'http://localhost:8001/api/sugerencias/{pk}/'
            response = requests.delete(api_url, timeout=10)
            
            if response.status_code == 204:
                messages.success(request, 'Sugerencia eliminada exitosamente')
            else:
                messages.error(request, 'Error al eliminar la sugerencia')
        except requests.exceptions.RequestException as e:
            messages.error(request, f'Error al conectar con la API: {str(e)}')
        
        return redirect('mascotas:sugerencias_lista')
    
    try:
        api_url = f'http://localhost:8001/api/sugerencias/{pk}/'
        response = requests.get(api_url, timeout=10)
        
        if response.status_code == 200:
            sugerencia = response.json()
        else:
            messages.error(request, 'No se pudo cargar la sugerencia')
            return redirect('mascotas:sugerencias_lista')
    except requests.exceptions.RequestException:
        messages.error(request, 'Error al conectar con la API')
        return redirect('mascotas:sugerencias_lista')
    
    context = {'sugerencia': sugerencia}
    return render(request, 'mascotas/panel/sugerencia_confirmar_eliminar.html', context)