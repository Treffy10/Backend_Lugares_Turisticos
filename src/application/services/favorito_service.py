"""Servicio de aplicación para Favoritos."""
from typing import List
from uuid import UUID
from ...domain.repositories import FavoritoRepository
from ...domain.use_cases import (
    AgregarFavoritoUseCase, QuitarFavoritoUseCase, ListarFavoritosUseCase,
    ToggleFavoritoUseCase
)


class FavoritoService:
    """Servicio que coordina los casos de uso de Favoritos."""
    
    def __init__(self, favorito_repository: FavoritoRepository):
        self.agregar_favorito = AgregarFavoritoUseCase(favorito_repository)
        self.quitar_favorito = QuitarFavoritoUseCase(favorito_repository)
        self.listar_favoritos = ListarFavoritosUseCase(favorito_repository)
        self.toggle_favorito = ToggleFavoritoUseCase(favorito_repository)
