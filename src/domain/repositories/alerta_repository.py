"""Interfaz del Repositorio de Alertas."""
from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from ..entities import Alerta


class AlertaRepository(ABC):
    """Interfaz que define las operaciones de acceso a datos para Alertas."""
    
    @abstractmethod
    def crear(self, alerta: Alerta) -> Alerta:
        """Crea una nueva alerta."""
        pass
    
    @abstractmethod
    def obtener_por_id(self, alerta_id: UUID) -> Optional[Alerta]:
        """Obtiene una alerta por su ID."""
        pass
    
    @abstractmethod
    def obtener_activas(self) -> List[Alerta]:
        """Obtiene todas las alertas activas."""
        pass
    
    @abstractmethod
    def obtener_por_lugar(self, lugar_id: UUID) -> List[Alerta]:
        """Obtiene todas las alertas de un lugar."""
        pass
    
    @abstractmethod
    def obtener_activas_por_lugar(self, lugar_id: UUID) -> List[Alerta]:
        """Obtiene todas las alertas activas de un lugar."""
        pass
    
    @abstractmethod
    def eliminar(self, alerta_id: UUID) -> bool:
        """Elimina una alerta."""
        pass
