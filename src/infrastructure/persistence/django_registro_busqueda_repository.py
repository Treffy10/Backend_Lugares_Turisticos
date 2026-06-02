"""Repositorio de Registros de Búsqueda implementado con Django ORM."""
from typing import List, Optional
from uuid import UUID
from ...domain.entities import RegistroBusqueda
from ...domain.repositories import RegistroBusquedaRepository
from ..persistence.adapters import RegistroBusquedaAdapter


class DjangoRegistroBusquedaRepository(RegistroBusquedaRepository):
    """Implementación del repositorio de Registros de Búsqueda usando Django ORM."""
    
    def __init__(self, django_registro_busqueda_model):
        self.RegistroModel = django_registro_busqueda_model
    
    def crear(self, registro: RegistroBusqueda) -> RegistroBusqueda:
        """Crea un nuevo registro de búsqueda."""
        django_registro = self.RegistroModel(
            usuario_id=registro.usuario_id,
            termino_busqueda=registro.termino_busqueda,
            categoria_filtro=registro.categoria_filtro,
            lugares_encontrados=registro.lugares_encontrados,
            lugar_visitado_id=registro.lugar_visitado_id,
            creado_en=registro.creado_en,
        )
        django_registro.save()
        return RegistroBusquedaAdapter.from_django_model(django_registro)
    
    def obtener_por_id(self, registro_id: UUID) -> Optional[RegistroBusqueda]:
        """Obtiene un registro de búsqueda por su ID."""
        try:
            django_registro = self.RegistroModel.objects.get(id=registro_id)
            return RegistroBusquedaAdapter.from_django_model(django_registro)
        except self.RegistroModel.DoesNotExist:
            return None
    
    def obtener_por_usuario(self, usuario_id: UUID) -> List[RegistroBusqueda]:
        """Obtiene todos los registros de búsqueda de un usuario."""
        query = self.RegistroModel.objects.filter(usuario_id=usuario_id).order_by('-creado_en')
        return [RegistroBusquedaAdapter.from_django_model(r) for r in query]
