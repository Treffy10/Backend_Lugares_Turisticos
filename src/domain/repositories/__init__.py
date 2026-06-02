"""Interfaces de repositorios - Contratos para acceso a datos."""
from .lugar_repository import LugarRepository
from .resena_repository import ResenaRepository
from .alerta_repository import AlertaRepository
from .favorito_repository import FavoritoRepository
from .imagen_repository import ImagenRepository
from .registro_busqueda_repository import RegistroBusquedaRepository

__all__ = [
    'LugarRepository',
    'ResenaRepository',
    'AlertaRepository',
    'FavoritoRepository',
    'ImagenRepository',
    'RegistroBusquedaRepository',
]
