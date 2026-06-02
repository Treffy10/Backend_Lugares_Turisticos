"""Casos de uso - Encapsulan la lógica de negocio."""
from .lugar_use_cases import (
    CrearLugarUseCase,
    ObtenerLugarUseCase,
    ListarLugaresUseCase,
    BuscarLugaresUseCase,
    FiltrarLugaresUseCase,
    ActualizarLugarUseCase,
    EliminarLugarUseCase,
    OcultarLugarUseCase,
    MostrarLugarUseCase,
    ObtenerTopLugaresUseCase,
)
from .resena_use_cases import (
    CrearResenaUseCase,
    ObtenerResenaUseCase,
    ListarResenasUseCase,
    ListarResenasPendientesUseCase,
    AprobarResenaUseCase,
    RechazarResenaUseCase,
)
from .favorito_use_cases import (
    AgregarFavoritoUseCase,
    QuitarFavoritoUseCase,
    ListarFavoritosUseCase,
    ToggleFavoritoUseCase,
)
from .alerta_use_cases import (
    CrearAlertaUseCase,
    ListarAlertasActivasUseCase,
    EliminarAlertaUseCase,
)

__all__ = [
    # Lugar
    'CrearLugarUseCase',
    'ObtenerLugarUseCase',
    'ListarLugaresUseCase',
    'BuscarLugaresUseCase',
    'FiltrarLugaresUseCase',
    'ActualizarLugarUseCase',
    'EliminarLugarUseCase',
    'OcultarLugarUseCase',
    'MostrarLugarUseCase',
    'ObtenerTopLugaresUseCase',
    # Reseña
    'CrearResenaUseCase',
    'ObtenerResenaUseCase',
    'ListarResenasUseCase',
    'ListarResenasPendientesUseCase',
    'AprobarResenaUseCase',
    'RechazarResenaUseCase',
    # Favorito
    'AgregarFavoritoUseCase',
    'QuitarFavoritoUseCase',
    'ListarFavoritosUseCase',
    'ToggleFavoritoUseCase',
    # Alerta
    'CrearAlertaUseCase',
    'ListarAlertasActivasUseCase',
    'EliminarAlertaUseCase',
]
