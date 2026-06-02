"""Servicio de aplicación para Lugares."""
from typing import List, Tuple, Optional
from uuid import UUID
from ...domain.repositories import LugarRepository, RegistroBusquedaRepository
from ...domain.use_cases import (
    CrearLugarUseCase, ObtenerLugarUseCase, ListarLugaresUseCase,
    BuscarLugaresUseCase, FiltrarLugaresUseCase, ActualizarLugarUseCase,
    EliminarLugarUseCase, OcultarLugarUseCase, MostrarLugarUseCase,
    ObtenerTopLugaresUseCase
)
from ..dto import LugarCreateDTO, LugarResponseDTO


class LugarService:
    """Servicio que coordina los casos de uso de Lugares."""
    
    def __init__(self, lugar_repository: LugarRepository, 
                 registro_busqueda_repository: RegistroBusquedaRepository):
        self.crear_lugar = CrearLugarUseCase(lugar_repository)
        self.obtener_lugar = ObtenerLugarUseCase(lugar_repository)
        self.listar_lugares = ListarLugaresUseCase(lugar_repository)
        self.buscar_lugares = BuscarLugaresUseCase(lugar_repository, registro_busqueda_repository)
        self.filtrar_lugares = FiltrarLugaresUseCase(lugar_repository, registro_busqueda_repository)
        self.actualizar_lugar = ActualizarLugarUseCase(lugar_repository)
        self.eliminar_lugar = EliminarLugarUseCase(lugar_repository)
        self.ocultar_lugar = OcultarLugarUseCase(lugar_repository)
        self.mostrar_lugar = MostrarLugarUseCase(lugar_repository)
        self.obtener_top_lugares = ObtenerTopLugaresUseCase(lugar_repository)
