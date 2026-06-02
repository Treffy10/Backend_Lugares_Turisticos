"""DTOs para Favoritos."""
from dataclasses import dataclass
from uuid import UUID


@dataclass
class FavoritoToggleDTO:
    """DTO para alternar un favorito."""
    lugar_id: UUID


@dataclass
class FavoritoResponseDTO:
    """DTO para la respuesta de un favorito."""
    es_favorito: bool
