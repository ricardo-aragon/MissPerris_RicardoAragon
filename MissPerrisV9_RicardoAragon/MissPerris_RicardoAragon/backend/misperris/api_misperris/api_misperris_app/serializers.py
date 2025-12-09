from rest_framework import serializers
from mascotas.models import Usuario
from api_misperris_app.models import Sugerencia


class UsuarioBasicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = ['id', 'nombre_usuario', 'run_usuario']


class SugerenciaSerializer(serializers.ModelSerializer):
    usuario_detalle = UsuarioBasicoSerializer(source='usuario', read_only=True)
    tipo_display = serializers.CharField(source='get_tipo_display', read_only=True)
    estado_display = serializers.CharField(source='get_estado_display', read_only=True)
    
    class Meta:
        model = Sugerencia
        fields = [
            'id', 'usuario', 'usuario_detalle', 'nombre_contacto', 
            'email_contacto', 'telefono_contacto', 'tipo', 'tipo_display',
            'asunto', 'mensaje', 'fecha_creacion', 'fecha_actualizacion',
            'estado', 'estado_display', 'respuesta_admin', 'fecha_respuesta',
            'ip_address', 'user_agent'
        ]
        read_only_fields = ['fecha_creacion', 'fecha_actualizacion', 'ip_address', 'user_agent']


class SugerenciaCreateSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Sugerencia
        fields = [
            'usuario', 'nombre_contacto', 'email_contacto', 
            'telefono_contacto', 'tipo', 'asunto', 'mensaje'
        ]
        extra_kwargs = {
            'usuario': {'required': False, 'allow_null': True},
            'telefono_contacto': {'required': False, 'allow_null': True}
        }
    
    def create(self, validated_data):
        request = self.context.get('request')
        if request:
            x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
            if x_forwarded_for:
                validated_data['ip_address'] = x_forwarded_for.split(',')[0]
            else:
                validated_data['ip_address'] = request.META.get('REMOTE_ADDR')
            
            validated_data['user_agent'] = request.META.get('HTTP_USER_AGENT', '')
        
        return super().create(validated_data)


class SugerenciaRespuestaSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Sugerencia
        fields = ['respuesta_admin', 'estado']
    
    def update(self, instance, validated_data):
        from django.utils import timezone
        
        if 'respuesta_admin' in validated_data and validated_data['respuesta_admin']:
            validated_data['fecha_respuesta'] = timezone.now()
        
        return super().update(instance, validated_data)