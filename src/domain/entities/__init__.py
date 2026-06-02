"""Entidades del dominio - Lógica de negocio pura, independiente de frameworks."""
from .lugar import Lugar
from .resena import Resena
from .alerta import Alerta
from .favorito import Favorito
from .imagen import Imagen
from .registro_busqueda import RegistroBusqueda

__all__ = [
    'Lugar',
    'Resena',
    'Alerta',
    'Favorito',
    'Imagen',
    'RegistroBusqueda',
]
