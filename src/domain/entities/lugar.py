"""Entidad Lugar - Representa un lugar turístico en el dominio."""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from uuid import UUID


@dataclass
class Lugar:
    """
    Entidad que representa un lugar turístico.
    
    Esta es una entidad pura de dominio, sin dependencias de frameworks.
    """
    id: UUID
    nombre: str
    descripcion: str
    categoria: str  # Choices: playa, montaña, ciudad, parque, otro
    latitud: float
    longitud: float
    zona: str
    horario_apertura: str
    horario_cierre: str
    precio_entrada: float
    activo: bool
    creado_en: datetime
    actualizado_en: datetime
    
    def __post_init__(self):
        """Validaciones de negocio después de inicializar."""
        self._validar_nombre()
        self._validar_precio()
        self._validar_horarios()
        self._validar_categoria()
        self._validar_coordenadas()
    
    def _validar_nombre(self):
        """El nombre debe tener entre 3 y 200 caracteres."""
        if not self.nombre or len(self.nombre) < 3 or len(self.nombre) > 200:
            raise ValueError("El nombre debe tener entre 3 y 200 caracteres")
    
    def _validar_precio(self):
        """El precio debe ser no negativo."""
        if self.precio_entrada < 0:
            raise ValueError("El precio de entrada no puede ser negativo")
    
    def _validar_horarios(self):
        """Los horarios deben tener formato válido."""
        try:
            datetime.strptime(self.horario_apertura, "%H:%M")
            datetime.strptime(self.horario_cierre, "%H:%M")
        except ValueError:
            raise ValueError("Los horarios deben estar en formato HH:MM")
    
    def _validar_categoria(self):
        """La categoría debe ser una de las permitidas."""
        categorias_validas = {"playa", "montaña", "ciudad", "parque", "otro"}
        if self.categoria not in categorias_validas:
            raise ValueError(f"Categoría inválida. Debe ser una de: {categorias_validas}")
    
    def _validar_coordenadas(self):
        """Las coordenadas deben estar en rangos válidos."""
        if not (-90 <= self.latitud <= 90):
            raise ValueError("La latitud debe estar entre -90 y 90")
        if not (-180 <= self.longitud <= 180):
            raise ValueError("La longitud debe estar entre -180 y 180")
    
    def ocultar(self):
        """Oculta el lugar (baja lógica)."""
        self.activo = False
        self.actualizado_en = datetime.now()
    
    def mostrar(self):
        """Muestra el lugar (alta lógica)."""
        self.activo = True
        self.actualizado_en = datetime.now()
    
    def actualizar_precio(self, nuevo_precio: float):
        """Actualiza el precio del lugar."""
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo")
        self.precio_entrada = nuevo_precio
        self.actualizado_en = datetime.now()
