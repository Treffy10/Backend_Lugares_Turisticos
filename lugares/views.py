from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from rest_framework.pagination import PageNumberPagination
from django.shortcuts import get_object_or_404
from django.db.models import Q, Count, Avg
from django.utils import timezone
from datetime import timedelta

from .models import (
    Lugar, Imagen, Favorito, Resena, Alerta, RegistroBusqueda
)
from .serializers import (
    LugarListSerializer, LugarDetailSerializer, LugarCreateUpdateSerializer,
    ImagenSerializer, FavoritoSerializer, ResenaListSerializer,
    ResenaCreateSerializer, ResenaAprobacionSerializer, AlertaSerializer,
    TopLugaresSerializer
)


# ==================== PAGINACIÓN ====================
class LugarPagination(PageNumberPagination):
    """Paginación personalizada para lugares."""
    page_size = 12
    page_size_query_param = 'page_size'
    max_page_size = 100


# ==================== VIEWSETS ====================
class LugarViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar lugares turísticos.
    
    Endpoints:
    - GET /api/lugares/ - Listar lugares con paginación
    - POST /api/lugares/ - Crear nuevo lugar (admin)
    - GET /api/lugares/{id}/ - Detalle del lugar
    - PUT/PATCH /api/lugares/{id}/ - Actualizar lugar (admin)
    - DELETE /api/lugares/{id}/ - Eliminar lugar (admin)
    - GET /api/lugares/search/ - Buscar por nombre
    - GET /api/lugares/filter/ - Filtrar por categoría
    - PATCH /api/lugares/{id}/ocultar/ - Ocultar lugar (admin)
    - PATCH /api/lugares/{id}/mostrar/ - Mostrar lugar (admin)
    """
    
    pagination_class = LugarPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre', 'descripcion', 'zona']
    ordering_fields = ['creado_en', 'nombre']
    ordering = ['-creado_en']
    
    def get_queryset(self):
        """Filtra lugares activos para usuarios normales."""
        if self.request.user.is_staff:
            return Lugar.objects.all()
        return Lugar.objects.filter(activo=True)
    
    def get_serializer_class(self):
        """Selecciona el serializer según la acción."""
        if self.action == 'retrieve':
            return LugarDetailSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return LugarCreateUpdateSerializer
        return LugarListSerializer
    
    def get_permissions(self):
        """Define permisos según la acción."""
        if self.action in ['create', 'update', 'partial_update', 'destroy', 'ocultar', 'mostrar']:
            permission_classes = [IsAdminUser]
        else:
            permission_classes = [AllowAny]
        return [permission() for permission in permission_classes]
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """
        Endpoint de búsqueda de lugares.
        GET /api/lugares/search/?q=Cueva
        """
        query = request.query_params.get('q', '')
        
        if not query:
            return Response(
                {'error': 'Parámetro "q" requerido para buscar.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Buscar en nombre, descripción y zona
        lugares = Lugar.objects.filter(
            Q(nombre__icontains=query) |
            Q(descripcion__icontains=query) |
            Q(zona__icontains=query),
            activo=True
        )
        
        if not lugares.exists():
            return Response({
                'mensaje': 'No encontramos el paraíso que buscas, intenta con otro nombre',
                'resultados': []
            }, status=status.HTTP_200_OK)
        
        # Registrar búsqueda
        RegistroBusqueda.objects.create(
            usuario=request.user if request.user.is_authenticated else None,
            termino_busqueda=query,
            lugares_encontrados=lugares.count()
        )
        
        serializer = self.get_serializer(
            lugares,
            many=True,
            context={'request': request}
        )
        
        return Response({
            'cantidad': lugares.count(),
            'resultados': serializer.data
        })
    
    @action(detail=False, methods=['get'])
    def filter(self, request):
        """
        Endpoint para filtrar lugares por categoría.
        GET /api/lugares/filter/?categoria=cataratas
        """
        categoria = request.query_params.get('categoria', '')
        
        if not categoria:
            return Response(
                {'error': 'Parámetro "categoria" requerido.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        lugares = Lugar.objects.filter(
            categoria=categoria,
            activo=True
        )
        
        if not lugares.exists():
            return Response({
                'mensaje': f'No hay lugares en la categoría "{categoria}"',
                'resultados': []
            })
        
        serializer = self.get_serializer(
            lugares,
            many=True,
            context={'request': request}
        )
        
        return Response({
            'categoria': categoria,
            'cantidad': lugares.count(),
            'resultados': serializer.data
        })
    
    @action(detail=True, methods=['patch'], permission_classes=[IsAdminUser])
    def ocultar(self, request, pk=None):
        """
        Oculta un lugar temporalmente.
        PATCH /api/lugares/{id}/ocultar/
        """
        lugar = self.get_object()
        lugar.activo = False
        lugar.save()
        
        return Response({
            'mensaje': f'Lugar "{lugar.nombre}" ocultado exitosamente.'
        })
    
    @action(detail=True, methods=['patch'], permission_classes=[IsAdminUser])
    def mostrar(self, request, pk=None):
        """
        Muestra un lugar nuevamente.
        PATCH /api/lugares/{id}/mostrar/
        """
        lugar = self.get_object()
        lugar.activo = True
        lugar.save()
        
        return Response({
            'mensaje': f'Lugar "{lugar.nombre}" visible nuevamente.'
        })


class ImagenViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar imágenes de lugares.
    
    POST /api/imagenes/ - Subir imagen
    DELETE /api/imagenes/{id}/ - Eliminar imagen
    """
    serializer_class = ImagenSerializer
    permission_classes = [IsAdminUser]
    
    def get_queryset(self):
        return Imagen.objects.all()


class FavoritoViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar favoritos.
    
    GET /api/favoritos/ - Listar mis favoritos
    POST /api/favoritos/ - Agregar favorito
    DELETE /api/favoritos/{id}/ - Eliminar favorito
    """
    serializer_class = FavoritoSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = LugarPagination
    
    def get_queryset(self):
        """Solo retorna los favoritos del usuario actual."""
        return Favorito.objects.filter(usuario=self.request.user)
    
    def create(self, request, *args, **kwargs):
        """Crea un favorito para el usuario actual."""
        lugar_id = request.data.get('lugar')
        
        # Verificar que el lugar existe
        lugar = get_object_or_404(Lugar, id=lugar_id)
        
        # Verificar que no existe ya
        favorito, created = Favorito.objects.get_or_create(
            usuario=request.user,
            lugar=lugar
        )
        
        if not created:
            return Response(
                {'error': 'Este lugar ya está en tus favoritos.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer = self.get_serializer(favorito)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['post'])
    def toggle(self, request):
        """
        Alterna un lugar en favoritos (agregar/quitar).
        POST /api/favoritos/toggle/?lugar_id=<id>
        """
        lugar_id = request.query_params.get('lugar_id')
        
        if not lugar_id:
            return Response(
                {'error': 'Parámetro "lugar_id" requerido.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        lugar = get_object_or_404(Lugar, id=lugar_id)
        favorito = Favorito.objects.filter(
            usuario=request.user,
            lugar=lugar
        ).first()
        
        if favorito:
            favorito.delete()
            return Response({
                'mensaje': f'"{lugar.nombre}" removido de favoritos.',
                'es_favorito': False
            })
        else:
            Favorito.objects.create(usuario=request.user, lugar=lugar)
            return Response({
                'mensaje': f'"{lugar.nombre}" agregado a favoritos.',
                'es_favorito': True
            }, status=status.HTTP_201_CREATED)


class ResenaViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar reseñas.
    
    GET /api/resenas/ - Listar reseñas (solo aprobadas para usuarios)
    POST /api/resenas/ - Crear reseña
    GET /api/resenas/{id}/ - Detalle de reseña
    GET /api/resenas/pendientes/ - Ver pendientes (admin)
    PATCH /api/resenas/{id}/aprobar/ - Aprobar reseña (admin)
    PATCH /api/resenas/{id}/rechazar/ - Rechazar reseña (admin)
    """
    permission_classes = [IsAuthenticated]
    pagination_class = LugarPagination
    
    def get_queryset(self):
        """Filtra según el usuario."""
        if self.request.user.is_staff:
            return Resena.objects.all()
        return Resena.objects.filter(estado='aprobada')
    
    def get_serializer_class(self):
        """Selecciona serializer según la acción."""
        if self.action == 'create':
            return ResenaCreateSerializer
        elif self.action in ['aprobar', 'rechazar']:
            return ResenaAprobacionSerializer
        return ResenaListSerializer
    
    def create(self, request, *args, **kwargs):
        """Crea una reseña para el usuario actual."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Crear reseña con el usuario actual
        resena = serializer.save(usuario=request.user)
        
        return Response(
            ResenaListSerializer(resena).data,
            status=status.HTTP_201_CREATED
        )
    
    @action(detail=False, methods=['get'], permission_classes=[IsAdminUser])
    def pendientes(self, request):
        """
        Obtiene reseñas pendientes de aprobación.
        GET /api/resenas/pendientes/
        """
        resenas = Resena.objects.filter(estado='pendiente').order_by('-creado_en')
        
        page = self.paginate_queryset(resenas)
        if page is not None:
            serializer = ResenaListSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = ResenaListSerializer(resenas, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['patch'], permission_classes=[IsAdminUser])
    def aprobar(self, request, pk=None):
        """Aprueba una reseña."""
        resena = self.get_object()
        resena.estado = 'aprobada'
        resena.save()
        
        return Response({
            'mensaje': 'Reseña aprobada.',
            'estado': 'aprobada'
        })
    
    @action(detail=True, methods=['patch'], permission_classes=[IsAdminUser])
    def rechazar(self, request, pk=None):
        """Rechaza una reseña y optionalmente banea al usuario."""
        resena = self.get_object()
        resena.estado = 'rechazada'
        
        # Banear usuario si está en spam
        if request.data.get('banear', False):
            resena.usuario_baneado = True
            # Aquí se podrían rechazar todas las reseñas del usuario
            Resena.objects.filter(usuario=resena.usuario).update(
                estado='rechazada'
            )
        
        resena.save()
        
        return Response({
            'mensaje': 'Reseña rechazada.',
            'estado': 'rechazada'
        })


class AlertaViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestionar alertas.
    
    GET /api/alertas/ - Listar alertas activas
    POST /api/alertas/ - Crear alerta (admin)
    GET /api/alertas/{id}/ - Detalle de alerta
    DELETE /api/alertas/{id}/ - Eliminar alerta (admin)
    """
    serializer_class = AlertaSerializer
    
    def get_queryset(self):
        """Filtra alertas activas."""
        return Alerta.objects.filter(
            fecha_expiracion__gt=timezone.now()
        ).order_by('-creado_en')
    
    def get_permissions(self):
        """Admin para crear/eliminar, lectura pública."""
        if self.action in ['create', 'destroy', 'update', 'partial_update']:
            permission_classes = [IsAdminUser]
        else:
            permission_classes = [AllowAny]
        return [permission() for permission in permission_classes]
    
    def create(self, request, *args, **kwargs):
        """Crea una alerta y registra el admin que la creó."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        alerta = serializer.save(creado_por=request.user)
        
        return Response(
            AlertaSerializer(alerta).data,
            status=status.HTTP_201_CREATED
        )


# ==================== ANALYTICS ====================
class AnalyticsViewSet(viewsets.ViewSet):
    """
    ViewSet para analítica de lugares turísticos.
    
    GET /api/analytics/top-lugares/ - Top 10 lugares más buscados (admin)
    """
    permission_classes = [IsAdminUser]
    
    @action(detail=False, methods=['get'])
    def top_lugares(self, request):
        """
        Retorna el top 10 de lugares más buscados/visitados.
        GET /api/analytics/top-lugares/?dias=30
        """
        dias = request.query_params.get('dias', 30)
        fecha_inicio = timezone.now() - timedelta(days=int(dias))
        
        # Contar búsquedas por lugar
        top_lugares = RegistroBusqueda.objects.filter(
            creado_en__gte=fecha_inicio,
            lugar_visitado__isnull=False
        ).values('lugar_visitado').annotate(
            total_visitas=Count('lugar_visitado')
        ).order_by('-total_visitas')[:10]
        
        resultados = []
        for item in top_lugares:
            lugar = Lugar.objects.get(id=item['lugar_visitado'])
            resenas = lugar.resenas.filter(estado='aprobada')
            puntuacion = 0
            if resenas.exists():
                puntuacion = round(
                    sum(r.puntuacion for r in resenas) / resenas.count(),
                    2
                )
            
            resultados.append({
                'lugar_id': str(lugar.id),
                'lugar_nombre': lugar.nombre,
                'total_visitas': item['total_visitas'],
                'puntuacion_promedio': puntuacion,
                'resenias_count': resenas.count()
            })
        
        return Response({
            'periodo_dias': int(dias),
            'fecha_inicio': fecha_inicio,
            'total_resultados': len(resultados),
            'datos': resultados
        })
