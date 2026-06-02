"""Entidad Reseña - Representa una reseña de un lugar turístico."""
from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class Resena:
    """Entidad que representa una reseña de un lugar turístico."""
    
    id: UUID
    usuario_id: UUID
    lugar_id: UUID
    comentario: str
    puntuacion: int
    estado: str  # pendiente, aprobada, rechazada
    usuario_baneado: bool
    creado_en: datetime
    actualizado_en: datetime
    
    def __post_init__(self):
        """Validaciones de negocio después de inicializar."""
        self._validar_puntuacion()
        self._validar_comentario()
        self._validar_estado()
    
    def _validar_puntuacion(self):
        """La puntuación debe estar entre 1 y 5."""
        if not (1 <= self.puntuacion <= 5):
            raise ValueError("La puntuación debe estar entre 1 y 5 estrellas")
    
    def _validar_comentario(self):
        """El comentario debe tener entre 10 y 500 caracteres."""
        if len(self.comentario) < 10 or len(self.comentario) > 500:
            raise ValueError("El comentario debe tener entre 10 y 500 caracteres")
    
    def _validar_estado(self):
        """El estado debe ser uno de los permitidos."""
        estados_validos = {"pendiente", "aprobada", "rechazada"}
        if self.estado not in estados_validos:
            raise ValueError(f"Estado inválido. Debe ser uno de: {estados_validos}")
    
    def aprobar(self):
        """Aprueba la reseña."""
        self.estado = "aprobada"
        self.actualizado_en = datetime.now()
    
    def rechazar(self):
        """Rechaza la reseña."""
        self.estado = "rechazada"
        self.actualizado_en = datetime.now()
    
    def banear_usuario(self):
        """Marca al usuario como baneado."""
        self.usuario_baneado = True
        self.actualizado_en = datetime.now()
