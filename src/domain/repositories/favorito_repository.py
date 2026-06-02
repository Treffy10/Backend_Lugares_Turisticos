"""Interfaz del Repositorio de Favoritos."""
from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from ..entities import Favorito


class FavoritoRepository(ABC):
    """Interfaz que define las operaciones de acceso a datos para Favoritos."""
    
    @abstractmethod
    def crear(self, favorito: Favorito) -> Favorito:
        """Crea un nuevo favorito."""
        pass
    
    @abstractmethod
    def obtener_por_id(self, favorito_id: UUID) -> Optional[Favorito]:
        """Obtiene un favorito por su ID."""
        pass
    
    @abstractmethod
    def obtener_por_usuario(self, usuario_id: UUID) -> List[Favorito]:
        """Obtiene todos los favoritos de un usuario."""
        pass
    
    @abstractmethod
    def obtener_favorito(self, usuario_id: UUID, lugar_id: UUID) -> Optional[Favorito]:
        """Obtiene el favorito de un usuario para un lugar específico."""
        pass
    
    @abstractmethod
    def existe(self, usuario_id: UUID, lugar_id: UUID) -> bool:
        """Verifica si existe un favorito."""
        pass
    
    @abstractmethod
    def eliminar(self, favorito_id: UUID) -> bool:
        """Elimina un favorito."""
        pass
    
    @abstractmethod
    def eliminar_por_usuario_lugar(self, usuario_id: UUID, lugar_id: UUID) -> bool:
        """Elimina el favorito de un usuario para un lugar específico."""
        pass
