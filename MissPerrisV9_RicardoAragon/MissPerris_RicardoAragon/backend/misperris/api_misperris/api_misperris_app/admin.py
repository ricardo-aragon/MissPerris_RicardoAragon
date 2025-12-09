from django.contrib import admin
from rest_framework.authtoken.admin import TokenAdmin
from api_misperris_app.models import Sugerencia

# Register your models here.

TokenAdmin.raw_id_fields = ['user']

@admin.register(Sugerencia)
class SugerenciaAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre_contacto', 'email_contacto', 'tipo', 'asunto', 
                    'estado', 'fecha_creacion', 'usuario']
    list_filter = ['tipo', 'estado', 'fecha_creacion']
    search_fields = ['nombre_contacto', 'email_contacto', 'asunto', 'mensaje']
    readonly_fields = ['fecha_creacion', 'fecha_actualizacion', 'ip_address', 'user_agent']
    
    fieldsets = (
        ('Información del Contacto', {
            'fields': ('usuario', 'nombre_contacto', 'email_contacto', 'telefono_contacto')
        }),
        ('Detalles de la Sugerencia', {
            'fields': ('tipo', 'asunto', 'mensaje', 'estado')
        }),
        ('Respuesta del Administrador', {
            'fields': ('respuesta_admin', 'fecha_respuesta')
        }),
        ('Metadata', {
            'fields': ('fecha_creacion', 'fecha_actualizacion', 'ip_address', 'user_agent'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if change and obj.respuesta_admin and not obj.fecha_respuesta:
            from django.utils import timezone
            obj.fecha_respuesta = timezone.now()
        super().save_model(request, obj, form, change)