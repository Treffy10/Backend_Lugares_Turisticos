"""Servicio de aplicación para Alertas."""
from typing import List
from uuid import UUID
from ...domain.repositories import AlertaRepository
from ...domain.use_cases import (
    CrearAlertaUseCase, ListarAlertasActivasUseCase, EliminarAlertaUseCase
)


class AlertaService:
    """Servicio que coordina los casos de uso de Alertas."""
    
    def __init__(self, alerta_repository: AlertaRepository):
        self.crear_alerta = CrearAlertaUseCase(alerta_repository)
        self.listar_alertas = ListarAlertasActivasUseCase(alerta_repository)
        self.eliminar_alerta = EliminarAlertaUseCase(alerta_repository)
