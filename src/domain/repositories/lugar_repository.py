"""Interfaz del Repositorio de Lugares - Define el contrato para acceso a datos."""
from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from ..entities import Lugar


class LugarRepository(ABC):
    """Interfaz que define las operaciones de acceso a datos para Lugares."""
    
    @abstractmethod
    def crear(self, lugar: Lugar) -> Lugar:
        """Crea un nuevo lugar."""
        pass
    
    @abstractmethod
    def obtener_por_id(self, lugar_id: UUID) -> Optional[Lugar]:
        """Obtiene un lugar por su ID."""
        pass
    
    @abstractmethod
    def obtener_todos(self, pagina: int = 1, items_por_pagina: int = 12) -> tuple[List[Lugar], int]:
        """Obtiene todos los lugares activos con paginación."""
        pass
    
    @abstractmethod
    def buscar(self, termino: str, pagina: int = 1, items_por_pagina: int = 12) -> tuple[List[Lugar], int]:
        """Busca lugares por nombre, descripción o zona."""
        pass
    
    @abstractmethod
    def filtrar_por_categoria(self, categoria: str, pagina: int = 1, items_por_pagina: int = 12) -> tuple[List[Lugar], int]:
        """Filtra lugares por categoría."""
        pass
    
    @abstractmethod
    def actualizar(self, lugar: Lugar) -> Lugar:
        """Actualiza un lugar existente."""
        pass
    
    @abstractmethod
    def eliminar(self, lugar_id: UUID) -> bool:
        """Elimina un lugar."""
        pass
    
    @abstractmethod
    def ocultar(self, lugar_id: UUID) -> Lugar:
        """Oculta un lugar (baja lógica)."""
        pass
    
    @abstractmethod
    def mostrar(self, lugar_id: UUID) -> Lugar:
        """Muestra un lugar (alta lógica)."""
        pass
    
    @abstractmethod
    def obtener_con_puntuacion(self, lugar_id: UUID) -> Optional[dict]:
        """Obtiene un lugar con su puntuación promedio calculada."""
        pass
    
    @abstractmethod
    def obtener_top_lugares(self, dias: int = 30, limite: int = 10) -> List[dict]:
        """Obtiene los top N lugares más buscados en los últimos N días."""
        pass
