"""DTOs - Data Transfer Objects para requests y responses."""
from .lugar_dto import LugarCreateDTO, LugarResponseDTO, LugarDetailResponseDTO
from .resena_dto import ResenaCreateDTO, ResenaResponseDTO
from .alerta_dto import AlertaCreateDTO, AlertaResponseDTO
from .favorito_dto import FavoritoToggleDTO, FavoritoResponseDTO

__all__ = [
    'LugarCreateDTO',
    'LugarResponseDTO',
    'LugarDetailResponseDTO',
    'ResenaCreateDTO',
    'ResenaResponseDTO',
    'AlertaCreateDTO',
    'AlertaResponseDTO',
    'FavoritoToggleDTO',
    'FavoritoResponseDTO',
]
