"""Servicio de aplicación para Reseñas."""
from typing import List
from uuid import UUID
from ...domain.repositories import ResenaRepository
from ...domain.use_cases import (
    CrearResenaUseCase, ObtenerResenaUseCase, ListarResenasUseCase,
    ListarResenasPendientesUseCase, AprobarResenaUseCase, RechazarResenaUseCase
)


class ResenaService:
    """Servicio que coordina los casos de uso de Reseñas."""
    
    def __init__(self, resena_repository: ResenaRepository):
        self.crear_resena = CrearResenaUseCase(resena_repository)
        self.obtener_resena = ObtenerResenaUseCase(resena_repository)
        self.listar_resenas = ListarResenasUseCase(resena_repository)
        self.listar_pendientes = ListarResenasPendientesUseCase(resena_repository)
        self.aprobar_resena = AprobarResenaUseCase(resena_repository)
        self.rechazar_resena = RechazarResenaUseCase(resena_repository)
