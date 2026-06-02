"""DTOs para Alertas."""
from dataclasses import dataclass
from uuid import UUID


@dataclass
class AlertaCreateDTO:
    """DTO para crear una alerta."""
    lugar_id: UUID
    mensaje: str
    nivel: str
    fecha_expiracion: str


@dataclass
class AlertaResponseDTO:
    """DTO para la respuesta de una alerta."""
    id: UUID
    lugar_id: UUID
    mensaje: str
    nivel: str
    fecha_inicio: str
    fecha_expiracion: str
    activa: bool
