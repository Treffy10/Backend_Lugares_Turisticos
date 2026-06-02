"""Casos de uso para Reseñas."""
from abc import ABC
from uuid import UUID
from typing import List, Optional
from ..entities import Resena
from ..repositories import ResenaRepository


class CrearResenaUseCase(ABC):
    """Caso de uso: Crear una nueva reseña."""
    
    def __init__(self, repository: ResenaRepository):
        self.repository = repository
    
    def execute(self, resena: Resena) -> Resena:
        """Crea una nueva reseña."""
        # Validar que no exista una reseña del usuario para este lugar
        existente = self.repository.obtener_por_usuario_lugar(resena.usuario_id, resena.lugar_id)
        if existente:
            raise ValueError("El usuario ya tiene una reseña para este lugar")
        
        return self.repository.crear(resena)


class ObtenerResenaUseCase(ABC):
    """Caso de uso: Obtener una reseña por ID."""
    
    def __init__(self, repository: ResenaRepository):
        self.repository = repository
    
    def execute(self, resena_id: UUID) -> Optional[Resena]:
        """Obtiene una reseña por su ID."""
        return self.repository.obtener_por_id(resena_id)


class ListarResenasUseCase(ABC):
    """Caso de uso: Listar reseñas de un lugar."""
    
    def __init__(self, repository: ResenaRepository):
        self.repository = repository
    
    def execute(self, lugar_id: UUID, solo_aprobadas: bool = True) -> List[Resena]:
        """Lista las reseñas de un lugar."""
        return self.repository.obtener_por_lugar(lugar_id, solo_aprobadas)


class ListarResenasPendientesUseCase(ABC):
    """Caso de uso: Listar reseñas pendientes de aprobación."""
    
    def __init__(self, repository: ResenaRepository):
        self.repository = repository
    
    def execute(self) -> List[Resena]:
        """Lista todas las reseñas pendientes."""
        return self.repository.obtener_pendientes()


class AprobarResenaUseCase(ABC):
    """Caso de uso: Aprobar una reseña."""
    
    def __init__(self, repository: ResenaRepository):
        self.repository = repository
    
    def execute(self, resena_id: UUID) -> Resena:
        """Aprueba una reseña."""
        resena = self.repository.obtener_por_id(resena_id)
        if not resena:
            raise ValueError("Reseña no encontrada")
        
        resena.aprobar()
        return self.repository.actualizar(resena)


class RechazarResenaUseCase(ABC):
    """Caso de uso: Rechazar una reseña."""
    
    def __init__(self, repository: ResenaRepository):
        self.repository = repository
    
    def execute(self, resena_id: UUID, banear_usuario: bool = False) -> Resena:
        """Rechaza una reseña."""
        resena = self.repository.obtener_por_id(resena_id)
        if not resena:
            raise ValueError("Reseña no encontrada")
        
        resena.rechazar()
        if banear_usuario:
            resena.banear_usuario()
        
        return self.repository.actualizar(resena)
