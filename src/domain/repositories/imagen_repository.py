"""Interfaz del Repositorio de Imágenes."""
from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from ..entities import Imagen


class ImagenRepository(ABC):
    """Interfaz que define las operaciones de acceso a datos para Imágenes."""
    
    @abstractmethod
    def crear(self, imagen: Imagen) -> Imagen:
        """Crea una nueva imagen."""
        pass
    
    @abstractmethod
    def obtener_por_id(self, imagen_id: UUID) -> Optional[Imagen]:
        """Obtiene una imagen por su ID."""
        pass
    
    @abstractmethod
    def obtener_por_lugar(self, lugar_id: UUID) -> List[Imagen]:
        """Obtiene todas las imágenes de un lugar."""
        pass
    
    @abstractmethod
    def obtener_portada(self, lugar_id: UUID) -> Optional[Imagen]:
        """Obtiene la imagen de portada de un lugar."""
        pass
    
    @abstractmethod
    def eliminar(self, imagen_id: UUID) -> bool:
        """Elimina una imagen."""
        pass
