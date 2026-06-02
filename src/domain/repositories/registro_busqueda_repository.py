"""Interfaz del Repositorio de Registros de Búsqueda."""
from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from ..entities import RegistroBusqueda


class RegistroBusquedaRepository(ABC):
    """Interfaz que define las operaciones de acceso a datos para Registros de Búsqueda."""
    
    @abstractmethod
    def crear(self, registro: RegistroBusqueda) -> RegistroBusqueda:
        """Crea un nuevo registro de búsqueda."""
        pass
    
    @abstractmethod
    def obtener_por_id(self, registro_id: UUID) -> Optional[RegistroBusqueda]:
        """Obtiene un registro de búsqueda por su ID."""
        pass
    
    @abstractmethod
    def obtener_por_usuario(self, usuario_id: UUID) -> List[RegistroBusqueda]:
        """Obtiene todos los registros de búsqueda de un usuario."""
        pass
