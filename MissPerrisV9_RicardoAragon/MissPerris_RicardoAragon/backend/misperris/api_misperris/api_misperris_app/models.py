from django.db import models
from mascotas.models import Usuario

# Create your models here.
TIPO_SUGERENCIA_CHOICES = [
    ('MEJORA', 'Mejora'),
    ('QUEJA', 'Queja'),
    ('FELICITACION', 'Felicitación'),
    ('GENERAL', 'General'),
]

ESTADO_SUGERENCIA_CHOICES = [
    ('PENDIENTE', 'Pendiente'),
    ('EN_REVISION', 'En Revisión'),
    ('RESUELTA', 'Resuelta'),
    ('RECHAZADA', 'Rechazada'),
]


class Sugerencia(models.Model):
    usuario = models.ForeignKey(
        Usuario, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='sugerencias'
    )

    nombre_contacto = models.CharField(max_length=100, help_text="Nombre de quien envía")
    email_contacto = models.EmailField(help_text="Email de contacto")
    telefono_contacto = models.CharField(max_length=12, blank=True, null=True)
    
    tipo = models.CharField(
        max_length=20, 
        choices=TIPO_SUGERENCIA_CHOICES, 
        default='GENERAL'
    )
    asunto = models.CharField(max_length=200)
    mensaje = models.TextField()
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    estado = models.CharField(
        max_length=20, 
        choices=ESTADO_SUGERENCIA_CHOICES, 
        default='PENDIENTE'
    )
    
    respuesta_admin = models.TextField(blank=True, null=True)
    fecha_respuesta = models.DateTimeField(blank=True, null=True)
    
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.CharField(max_length=255, blank=True, null=True)
    
    class Meta:
        verbose_name = "Sugerencia"
        verbose_name_plural = "Sugerencias"
        ordering = ['-fecha_creacion']
        db_table = 'api_sugerencias'
    
    def __str__(self):
        return f"{self.tipo} - {self.asunto} ({self.nombre_contacto})"