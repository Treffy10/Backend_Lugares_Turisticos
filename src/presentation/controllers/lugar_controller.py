"""Controladores limpios - Ejemplo de refactorización."""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from rest_framework.pagination import PageNumberPagination

from ...application.services import LugarService
from ...application.dto import LugarResponseDTO, LugarDetailResponseDTO
from ...infrastructure.config.container import get_container


class LugarPagination(PageNumberPagination):
    """Paginación personalizada para lugares."""
    page_size = 12
    page_size_query_param = 'page_size'
    max_page_size = 100


class LugarController(viewsets.ModelViewSet):
    """
    Controlador limpio para Lugares.
    
    Este es un EJEMPLO de cómo refactorizar los ViewSets actuales
    para usar Clean Architecture. No interfiere con el código existente.
    """
    
    pagination_class = LugarPagination
    permission_classes = [AllowAny]
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Inyectar el servicio
        self.lugar_service: LugarService = get_container().get_lugar_service()
    
    def list(self, request, *args, **kwargs):
        """GET /api/v2/lugares/ - Listar lugares."""
        pagina = int(request.query_params.get('page', 1))
        page_size = int(request.query_params.get('page_size', 12))
        
        lugares, total = self.lugar_service.listar_lugares.execute(pagina, page_size)
        
        return Response({
            'count': total,
            'next': f'?page={pagina + 1}' if pagina * page_size < total else None,
            'previous': f'?page={pagina - 1}' if pagina > 1 else None,
            'results': [self._lugar_to_response(l) for l in lugares]
        })
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """GET /api/v2/lugares/search/?q=term - Buscar lugares."""
        termino = request.query_params.get('q', '')
        pagina = int(request.query_params.get('page', 1))
        
        if not termino:
            return Response({'results': [], 'mensaje': 'No encontramos el paraíso que buscas...'})
        
        usuario_id = request.user.id if request.user.is_authenticated else None
        lugares, total = self.lugar_service.buscar_lugares.execute(termino, usuario_id, pagina)
        
        return Response({
            'count': total,
            'results': [self._lugar_to_response(l) for l in lugares]
        })
    
    @action(detail=False, methods=['get'])
    def filter(self, request):
        """GET /api/v2/lugares/filter/?categoria=playa - Filtrar lugares."""
        categoria = request.query_params.get('categoria', '')
        pagina = int(request.query_params.get('page', 1))
        
        usuario_id = request.user.id if request.user.is_authenticated else None
        lugares, total = self.lugar_service.filtrar_lugares.execute(categoria, usuario_id, pagina)
        
        return Response({
            'count': total,
            'results': [self._lugar_to_response(l) for l in lugares]
        })
    
    def _lugar_to_response(self, lugar_entity) -> dict:
        """Convierte una entidad Lugar a respuesta JSON."""
        return {
            'id': str(lugar_entity.id),
            'nombre': lugar_entity.nombre,
            'categoria': lugar_entity.categoria,
            'zona': lugar_entity.zona,
            'precio_entrada': lugar_entity.precio_entrada,
            'activo': lugar_entity.activo,
        }
