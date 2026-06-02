"""DTOs para Reseñas."""
from dataclasses import dataclass
from uuid import UUID


@dataclass
class ResenaCreateDTO:
    """DTO para crear una reseña."""
    comentario: str
    puntuacion: int


@dataclass
class ResenaResponseDTO:
    """DTO para la respuesta de una reseña."""
    id: UUID
    usuario_id: UUID
    lugar_id: UUID
    comentario: str
    puntuacion: int
    estado: str
    usuario_baneado: bool
    creado_en: str
