"""Interfaz del Repositorio de Reseñas."""
from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from ..entities import Resena


class ResenaRepository(ABC):
    """Interfaz que define las operaciones de acceso a datos para Reseñas."""
    
    @abstractmethod
    def crear(self, resena: Resena) -> Resena:
        """Crea una nueva reseña."""
        pass
    
    @abstractmethod
    def obtener_por_id(self, resena_id: UUID) -> Optional[Resena]:
        """Obtiene una reseña por su ID."""
        pass
    
    @abstractmethod
    def obtener_por_lugar(self, lugar_id: UUID, solo_aprobadas: bool = True) -> List[Resena]:
        """Obtiene todas las reseñas de un lugar."""
        pass
    
    @abstractmethod
    def obtener_por_usuario_lugar(self, usuario_id: UUID, lugar_id: UUID) -> Optional[Resena]:
        """Obtiene la reseña de un usuario para un lugar específico."""
        pass
    
    @abstractmethod
    def obtener_pendientes(self) -> List[Resena]:
        """Obtiene todas las reseñas pendientes de aprobación."""
        pass
    
    @abstractmethod
    def actualizar(self, resena: Resena) -> Resena:
        """Actualiza una reseña existente."""
        pass
    
    @abstractmethod
    def eliminar(self, resena_id: UUID) -> bool:
        """Elimina una reseña."""
        pass
    
    @abstractmethod
    def obtener_puntuacion_promedio(self, lugar_id: UUID) -> float:
        """Calcula la puntuación promedio de un lugar."""
        pass
    
    @abstractmethod
    def contar_aprobadas(self, lugar_id: UUID) -> int:
        """Cuenta las reseñas aprobadas de un lugar."""
        pass
