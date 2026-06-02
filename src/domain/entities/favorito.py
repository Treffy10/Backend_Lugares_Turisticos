"""Entidad Favorito - Representa un lugar guardado como favorito."""
from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class Favorito:
    """Entidad que representa un lugar guardado como favorito por un usuario."""
    
    id: UUID
    usuario_id: UUID
    lugar_id: UUID
    creado_en: datetime
    
    def __post_init__(self):
        """Validaciones de negocio después de inicializar."""
        if not self.usuario_id or not self.lugar_id:
            raise ValueError("El usuario_id y lugar_id son requeridos")
