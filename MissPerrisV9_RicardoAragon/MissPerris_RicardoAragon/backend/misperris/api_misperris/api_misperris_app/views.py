from rest_framework import viewsets, status, filters
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

from api_misperris_app.models import Sugerencia
from api_misperris_app.serializers import (
    SugerenciaSerializer, 
    SugerenciaCreateSerializer, 
    SugerenciaRespuestaSerializer
)


@method_decorator(csrf_exempt, name='dispatch')
class SugerenciaViewSet(viewsets.ModelViewSet):
    queryset = Sugerencia.objects.all().select_related('usuario').order_by('-fecha_creacion')
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre_contacto', 'email_contacto', 'asunto', 'mensaje']
    ordering_fields = ['fecha_creacion', 'estado', 'tipo']
    
    def get_serializer_class(self):
        if self.action == 'create':
            return SugerenciaCreateSerializer
        elif self.action == 'responder':
            return SugerenciaRespuestaSerializer
        return SugerenciaSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'list', 'retrieve', 'pendientes', 'por_tipo']:
            return [AllowAny()]
        return [AllowAny()] 
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        estado = self.request.query_params.get('estado', None)
        if estado:
            queryset = queryset.filter(estado=estado)
        
        tipo = self.request.query_params.get('tipo', None)
        if tipo:
            queryset = queryset.filter(tipo=tipo)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def pendientes(self, request):
        sugerencias = self.queryset.filter(estado='PENDIENTE')
        serializer = self.get_serializer(sugerencias, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def por_tipo(self, request):
        tipo = request.query_params.get('tipo', None)
        if tipo:
            sugerencias = self.queryset.filter(tipo=tipo)
            serializer = self.get_serializer(sugerencias, many=True)
            return Response(serializer.data)
        return Response({'error': 'Debe proporcionar el parámetro tipo'}, 
                       status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['patch'])
    def responder(self, request, pk=None):
        sugerencia = self.get_object()
        serializer = SugerenciaRespuestaSerializer(
            sugerencia, 
            data=request.data, 
            partial=True
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response(
                SugerenciaSerializer(sugerencia).data,
                status=status.HTTP_200_OK
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login_api(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response(
            {'error': 'Por favor proporcione username y password'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    user = authenticate(username=username, password=password)
    
    if user:
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user_id': user.id,
            'username': user.username,
            'message': 'Login exitoso'
        })
    
    return Response(
        {'error': 'Credenciales inválidas'},
        status=status.HTTP_401_UNAUTHORIZED
    )


@api_view(['POST'])
def logout_api(request):
    if request.user.is_authenticated:
        request.user.auth_token.delete()
        return Response({'message': 'Logout exitoso'})
    
    return Response(
        {'error': 'No autenticado'},
        status=status.HTTP_401_UNAUTHORIZED
    )


@api_view(['GET'])
def user_info(request):
    if request.user.is_authenticated:
        return Response({
            'id': request.user.id,
            'username': request.user.username,
            'email': request.user.email,
            'is_staff': request.user.is_staff,
        })
    
    return Response(
        {'error': 'No autenticado'},
        status=status.HTTP_401_UNAUTHORIZED
    )