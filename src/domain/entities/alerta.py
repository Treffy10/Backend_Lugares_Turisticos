"""Entidad Alerta - Representa una alerta de emergencia para un lugar."""
from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class Alerta:
    """Entidad que representa una alerta de emergencia para un lugar."""
    
    id: UUID
    lugar_id: UUID
    mensaje: str
    nivel: str  # informativo, precaucion, peligro
    fecha_inicio: datetime
    fecha_expiracion: datetime
    creado_por: UUID
    creado_en: datetime
    
    def __post_init__(self):
        """Validaciones de negocio después de inicializar."""
        self._validar_nivel()
        self._validar_fechas()
        self._validar_mensaje()
    
    def _validar_nivel(self):
        """El nivel debe ser uno de los permitidos."""
        niveles_validos = {"informativo", "precaucion", "peligro"}
        if self.nivel not in niveles_validos:
            raise ValueError(f"Nivel inválido. Debe ser uno de: {niveles_validos}")
    
    def _validar_fechas(self):
        """La fecha de expiración debe ser después de la de inicio."""
        if self.fecha_expiracion <= self.fecha_inicio:
            raise ValueError("La fecha de expiración debe ser posterior a la de inicio")
    
    def _validar_mensaje(self):
        """El mensaje no debe estar vacío."""
        if not self.mensaje or len(self.mensaje.strip()) == 0:
            raise ValueError("El mensaje no puede estar vacío")
    
    def esta_activa(self) -> bool:
        """Verifica si la alerta está activa."""
        return datetime.now() < self.fecha_expiracion
