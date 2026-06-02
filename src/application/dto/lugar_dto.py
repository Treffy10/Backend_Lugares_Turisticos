"""DTOs para Lugares."""
from dataclasses import dataclass
from typing import Optional, List
from uuid import UUID


@dataclass
class LugarCreateDTO:
    """DTO para crear un lugar."""
    nombre: str
    descripcion: str
    categoria: str
    latitud: float
    longitud: float
    zona: str
    horario_apertura: str
    horario_cierre: str
    precio_entrada: float


@dataclass
class LugarResponseDTO:
    """DTO para la respuesta de un lugar en listado."""
    id: UUID
    nombre: str
    categoria: str
    zona: str
    precio_entrada: float
    imagen_portada: Optional[str]
    puntuacion_promedio: float
    total_resenas: int


@dataclass
class LugarDetailResponseDTO:
    """DTO para la respuesta detallada de un lugar."""
    id: UUID
    nombre: str
    descripcion: str
    categoria: str
    latitud: float
    longitud: float
    zona: str
    horario_apertura: str
    horario_cierre: str
    precio_entrada: float
    activo: bool
    creado_en: str
    actualizado_en: str
    imagenes: List[dict]
    alertas_activas: List[dict]
    resenas: List[dict]
    puntuacion_promedio: float
    total_resenas: int
    es_favorito: bool
