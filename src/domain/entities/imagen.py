"""Entidad Imagen - Representa una imagen de un lugar."""
from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class Imagen:
    """Entidad que representa una imagen de un lugar turístico."""
    
    id: UUID
    lugar_id: UUID
    imagen_url: str
    es_portada: bool
    creado_en: datetime
    
    def __post_init__(self):
        """Validaciones de negocio después de inicializar."""
        if not self.imagen_url:
            raise ValueError("La URL de la imagen es requerida")
