"""Entidad RegistroBusqueda - Registra búsquedas de usuarios para analítica."""
from dataclasses import dataclass
from datetime import datetime
from uuid import UUID
from typing import Optional


@dataclass
class RegistroBusqueda:
    """Entidad para registrar búsquedas de usuarios con fines de analítica."""
    
    id: UUID
    usuario_id: Optional[UUID]
    termino_busqueda: str
    categoria_filtro: Optional[str]
    lugares_encontrados: int
    lugar_visitado_id: Optional[UUID]
    creado_en: datetime
    
    def __post_init__(self):
        """Validaciones de negocio después de inicializar."""
        if not self.termino_busqueda:
            raise ValueError("El término de búsqueda es requerido")
        if self.lugares_encontrados < 0:
            raise ValueError("La cantidad de lugares encontrados no puede ser negativa")
