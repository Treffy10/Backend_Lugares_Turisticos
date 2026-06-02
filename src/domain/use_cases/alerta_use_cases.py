"""Casos de uso para Alertas."""
from abc import ABC
from uuid import UUID
from typing import List, Optional
from datetime import datetime
from ..entities import Alerta
from ..repositories import AlertaRepository


class CrearAlertaUseCase(ABC):
    """Caso de uso: Crear una nueva alerta."""
    
    def __init__(self, repository: AlertaRepository):
        self.repository = repository
    
    def execute(self, alerta: Alerta) -> Alerta:
        """Crea una nueva alerta."""
        if not alerta.esta_activa():
            raise ValueError("La alerta ya ha expirado")
        return self.repository.crear(alerta)


class ListarAlertasActivasUseCase(ABC):
    """Caso de uso: Listar todas las alertas activas."""
    
    def __init__(self, repository: AlertaRepository):
        self.repository = repository
    
    def execute(self) -> List[Alerta]:
        """Lista todas las alertas activas."""
        alertas = self.repository.obtener_activas()
        return [a for a in alertas if a.esta_activa()]


class EliminarAlertaUseCase(ABC):
    """Caso de uso: Eliminar una alerta."""
    
    def __init__(self, repository: AlertaRepository):
        self.repository = repository
    
    def execute(self, alerta_id: UUID) -> bool:
        """Elimina una alerta."""
        return self.repository.eliminar(alerta_id)
