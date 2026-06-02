"""Casos de uso para Favoritos."""
from abc import ABC
from uuid import UUID
from typing import List, Optional
from ..entities import Favorito
from ..repositories import FavoritoRepository


class AgregarFavoritoUseCase(ABC):
    """Caso de uso: Agregar un lugar a favoritos."""
    
    def __init__(self, repository: FavoritoRepository):
        self.repository = repository
    
    def execute(self, usuario_id: UUID, lugar_id: UUID) -> Favorito:
        """Agrega un lugar a favoritos."""
        if self.repository.existe(usuario_id, lugar_id):
            raise ValueError("Este lugar ya está en favoritos")
        
        from datetime import datetime
        from uuid import uuid4
        
        favorito = Favorito(
            id=uuid4(),
            usuario_id=usuario_id,
            lugar_id=lugar_id,
            creado_en=datetime.now()
        )
        return self.repository.crear(favorito)


class QuitarFavoritoUseCase(ABC):
    """Caso de uso: Quitar un lugar de favoritos."""
    
    def __init__(self, repository: FavoritoRepository):
        self.repository = repository
    
    def execute(self, usuario_id: UUID, lugar_id: UUID) -> bool:
        """Quita un lugar de favoritos."""
        return self.repository.eliminar_por_usuario_lugar(usuario_id, lugar_id)


class ListarFavoritosUseCase(ABC):
    """Caso de uso: Listar favoritos de un usuario."""
    
    def __init__(self, repository: FavoritoRepository):
        self.repository = repository
    
    def execute(self, usuario_id: UUID) -> List[Favorito]:
        """Lista todos los favoritos de un usuario."""
        return self.repository.obtener_por_usuario(usuario_id)


class ToggleFavoritoUseCase(ABC):
    """Caso de uso: Alternar favorito (agregar si no existe, quitar si existe)."""
    
    def __init__(self, repository: FavoritoRepository):
        self.repository = repository
    
    def execute(self, usuario_id: UUID, lugar_id: UUID) -> dict:
        """Alterna el estado de un favorito."""
        existe = self.repository.existe(usuario_id, lugar_id)
        
        if existe:
            self.repository.eliminar_por_usuario_lugar(usuario_id, lugar_id)
            return {"es_favorito": False}
        else:
            from datetime import datetime
            from uuid import uuid4
            
            favorito = Favorito(
                id=uuid4(),
                usuario_id=usuario_id,
                lugar_id=lugar_id,
                creado_en=datetime.now()
            )
            self.repository.crear(favorito)
            return {"es_favorito": True}
