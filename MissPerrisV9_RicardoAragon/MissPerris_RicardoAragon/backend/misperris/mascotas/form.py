from django import forms
from .models import Mascota, Usuario, Empleado, Cliente, Solicitud

# formulario

'''
funcion que permite crear una solicitud con los datos ingresador por el ususario.
tambien permite generar un usuario cliente usuado sus datos ingresados, ademas
de poder generar las sugerencias para la aplicacion
'''

class SolicitudCompletaForm(forms.Form):
    run = forms.CharField(
        max_length=10,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'run',
            'placeholder': '12345678-9'
        })
    )
    nombre_cleinte = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'nombre'
        })
    )
    apellido = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'apellido'
        })
    )
    correo = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'id': 'email'
        })
    )
    telefono = forms.CharField(
        max_length=12,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'telefono',
            'type': 'tel'
        })
    )
    
    nombre_mascota = forms.ModelChoiceField(
        queryset=Mascota.objects.filter(estado='ACT'),
        required=True,
        empty_label="Selecciona una mascota",
        widget=forms.Select(attrs={
            'class': 'form-select',
            'id': 'mascota'
        })
    )
    detalle = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'id': 'mensaje',
            'rows': 4,
            'placeholder': 'Cuéntanos por qué quieres adoptar...'
        })
    )
    
    sugerencia_tipo = forms.ChoiceField(
        choices=[
            ('', 'No deseo enviar sugerencia'),
            ('MEJORA', '💡 Sugerencia de Mejora'),
            ('QUEJA', '😞 Queja o Reclamo'),
            ('FELICITACION', '🎉 Felicitación'),
            ('GENERAL', '💬 Comentario General'),
        ],
        required=False,
        widget=forms.Select(attrs={
            'class': 'form-select',
            'id': 'sugerencia_tipo'
        }),
        label='¿Deseas enviarnos una sugerencia?'
    )
    
    sugerencia_asunto = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'id': 'sugerencia_asunto',
            'placeholder': 'Título de tu sugerencia'
        }),
        label='Asunto de la sugerencia'
    )
    
    sugerencia_mensaje = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'id': 'sugerencia_mensaje',
            'rows': 3,
            'placeholder': 'Cuéntanos tu sugerencia, queja o felicitación...'
        }),
        label='Detalle de la sugerencia'
    )


class MascotaForm(forms.ModelForm):
    class Meta:
        model = Mascota
        fields = ['nombre', 'raza', 'descripcion', 'foto']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'raza': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'foto': forms.FileInput(attrs={'class': 'form-control'}),
        }


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['run', 'nombre_cleinte', 'apellido', 'correo', 'telefono']
        widgets = {
            'run': forms.TextInput(attrs={'class': 'form-control'}),
            'nombre_cleinte': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
        }


class EmpleadoForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = ['run', 'nombre_empleado', 'apellido_empledo', 'correo', 'telefono', 'ocupacion']
        widgets = {
            'run': forms.TextInput(attrs={'class': 'form-control'}),
            'nombre_empleado': forms.TextInput(attrs={'class': 'form-control'}),
            'apellido_empledo': forms.TextInput(attrs={'class': 'form-control'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'ocupacion': forms.TextInput(attrs={'class': 'form-control'}),
        }


class UsuarioForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    confirmar_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'}), 
        label='Confirmar Contraseña'
    )
    
    class Meta:
        model = Usuario
        fields = ['nombre_usuario', 'password', 'run_usuario']
        widgets = {
            'nombre_usuario': forms.TextInput(attrs={'class': 'form-control'}),
            'run_usuario': forms.TextInput(attrs={'class': 'form-control'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirmar_password = cleaned_data.get('confirmar_password')
        
        if password and confirmar_password and password != confirmar_password:
            raise forms.ValidationError('Las contraseñas no coinciden')
        
        return cleaned_data


class SolicitudForm(forms.ModelForm):
    class Meta:
        model = Solicitud
        fields = ['nombre_mascota', 'name_cliente', 'detalle']
        widgets = {
            'nombre_mascota': forms.Select(attrs={'class': 'form-select'}),
            'name_cliente': forms.Select(attrs={'class': 'form-select'}),
            'detalle': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }