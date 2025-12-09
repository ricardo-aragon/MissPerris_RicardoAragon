from django.db import models

ESTADO_CHOICES = [
        ('ACT', 'Activo'),
        ('INA', 'Inactivo'),
    ]

# Create your models here.
class Mascota(models.Model):
    nombre = models.CharField(max_length=100)
    raza = models.CharField(max_length=100)
    descripcion = models.TextField()
    foto = models.ImageField(upload_to='mascotas/', blank=True, null=True)
    estado = models.CharField(max_length=100, choices=ESTADO_CHOICES, default='ACT')
    
    def __str__(self):
        return self.nombre
    
    class Meta:
        verbose_name = "Mascota"
        verbose_name_plural = "Mascotas"

class Cliente(models.Model):
    run = models.CharField(max_length=10)
    nombre_cleinte = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.TextField()
    telefono = models.CharField(max_length=12)
    estado = models.CharField(max_length=100, choices=ESTADO_CHOICES, default='ACT')

    def __str__(self):
        return self.nombre_cleinte
    
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

class Empleado(models.Model):
    run = models.CharField(max_length=10)
    nombre_empleado = models.CharField(max_length=100)
    apellido_empledo = models.CharField(max_length=100)
    correo = models.TextField()
    telefono = models.CharField(max_length=12)
    ocupacion = models.CharField(max_length=50)
    estado = models.CharField(max_length=100, choices=ESTADO_CHOICES, default='ACT')

    def __str__(self):
        return self.nombre_empleado
    
    class Meta:
        verbose_name = "Empleado"
        verbose_name_plural = "Empleados"

class Usuario(models.Model):
    nombre_usuario = models.CharField(max_length=100)
    password = models.CharField(max_length=128)
    run_usuario = models.CharField(max_length=12, unique=True)
    estado = models.CharField(max_length=100, choices=ESTADO_CHOICES, default='ACT')

    def __str__(self):
        return self.nombre_usuario
    
    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

class Solicitud(models.Model):
    nombre_mascota = models.ForeignKey(Mascota, on_delete=models.CASCADE)
    name_cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    detalle = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=100, choices=ESTADO_CHOICES, default='ACT')

    def __str__(self):
        return f"Solicitud de {self.name_cliente} para {self.nombre_mascota}"
    
    class Meta:
        verbose_name = 'Solicitud'
        verbose_name_plural = 'Solicitudes'