"""Repositorio de Favoritos implementado con Django ORM."""
from typing import List, Optional
from uuid import UUID
from ...domain.entities import Favorito
from ...domain.repositories import FavoritoRepository
from ..persistence.adapters import FavoritoAdapter


class DjangoFavoritoRepository(FavoritoRepository):
    """Implementación del repositorio de Favoritos usando Django ORM."""
    
    def __init__(self, django_favorito_model):
        self.FavoritoModel = django_favorito_model
    
    def crear(self, favorito: Favorito) -> Favorito:
        """Crea un nuevo favorito."""
        django_favorito = FavoritoAdapter.to_django_model(favorito, self.FavoritoModel)
        django_favorito.save()
        return FavoritoAdapter.from_django_model(django_favorito)
    
    def obtener_por_id(self, favorito_id: UUID) -> Optional[Favorito]:
        """Obtiene un favorito por su ID."""
        try:
            django_favorito = self.FavoritoModel.objects.get(id=favorito_id)
            return FavoritoAdapter.from_django_model(django_favorito)
        except self.FavoritoModel.DoesNotExist:
            return None
    
    def obtener_por_usuario(self, usuario_id: UUID) -> List[Favorito]:
        """Obtiene todos los favoritos de un usuario."""
        query = self.FavoritoModel.objects.filter(usuario_id=usuario_id).order_by('-creado_en')
        return [FavoritoAdapter.from_django_model(f) for f in query]
    
    def obtener_favorito(self, usuario_id: UUID, lugar_id: UUID) -> Optional[Favorito]:
        """Obtiene el favorito de un usuario para un lugar específico."""
        try:
            django_favorito = self.FavoritoModel.objects.get(usuario_id=usuario_id, lugar_id=lugar_id)
            return FavoritoAdapter.from_django_model(django_favorito)
        except self.FavoritoModel.DoesNotExist:
            return None
    
    def existe(self, usuario_id: UUID, lugar_id: UUID) -> bool:
        """Verifica si existe un favorito."""
        return self.FavoritoModel.objects.filter(usuario_id=usuario_id, lugar_id=lugar_id).exists()
    
    def eliminar(self, favorito_id: UUID) -> bool:
        """Elimina un favorito."""
        try:
            self.FavoritoModel.objects.get(id=favorito_id).delete()
            return True
        except self.FavoritoModel.DoesNotExist:
            return False
    
    def eliminar_por_usuario_lugar(self, usuario_id: UUID, lugar_id: UUID) -> bool:
        """Elimina el favorito de un usuario para un lugar específico."""
        resultado = self.FavoritoModel.objects.filter(
            usuario_id=usuario_id,
            lugar_id=lugar_id
        ).delete()
        return resultado[0] > 0  # Retorna True si se eliminó algo
