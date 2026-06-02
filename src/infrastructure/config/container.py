"""Contenedor de inyección de dependencias."""
from ...application.services import (
    LugarService, ResenaService, FavoritoService, AlertaService
)
from ...infrastructure.persistence import (
    DjangoLugarRepository, DjangoResenaRepository, DjangoFavoritoRepository,
    DjangoAlertaRepository, DjangoRegistroBusquedaRepository
)


class Container:
    """Contenedor de dependencias para inyección."""
    
    def __init__(self, django_models):
        """
        Inicializa el contenedor con los modelos Django.
        
        Args:
            django_models: dict con los modelos Django
                - 'Lugar': modelo Lugar
                - 'Resena': modelo Resena
                - 'Alerta': modelo Alerta
                - 'Favorito': modelo Favorito
                - 'RegistroBusqueda': modelo RegistroBusqueda
        """
        self.models = django_models
        self._repositories = {}
        self._services = {}
    
    def get_lugar_repository(self) -> DjangoLugarRepository:
        """Obtiene el repositorio de Lugares."""
        if 'lugar_repo' not in self._repositories:
            self._repositories['lugar_repo'] = DjangoLugarRepository(
                self.models['Lugar'],
                self.models['Resena'],
                self.models['RegistroBusqueda']
            )
        return self._repositories['lugar_repo']
    
    def get_resena_repository(self) -> DjangoResenaRepository:
        """Obtiene el repositorio de Reseñas."""
        if 'resena_repo' not in self._repositories:
            self._repositories['resena_repo'] = DjangoResenaRepository(self.models['Resena'])
        return self._repositories['resena_repo']
    
    def get_favorito_repository(self) -> DjangoFavoritoRepository:
        """Obtiene el repositorio de Favoritos."""
        if 'favorito_repo' not in self._repositories:
            self._repositories['favorito_repo'] = DjangoFavoritoRepository(self.models['Favorito'])
        return self._repositories['favorito_repo']
    
    def get_alerta_repository(self) -> DjangoAlertaRepository:
        """Obtiene el repositorio de Alertas."""
        if 'alerta_repo' not in self._repositories:
            self._repositories['alerta_repo'] = DjangoAlertaRepository(self.models['Alerta'])
        return self._repositories['alerta_repo']
    
    def get_registro_busqueda_repository(self) -> DjangoRegistroBusquedaRepository:
        """Obtiene el repositorio de Registros de Búsqueda."""
        if 'registro_repo' not in self._repositories:
            self._repositories['registro_repo'] = DjangoRegistroBusquedaRepository(
                self.models['RegistroBusqueda']
            )
        return self._repositories['registro_repo']
    
    def get_lugar_service(self) -> LugarService:
        """Obtiene el servicio de Lugares."""
        if 'lugar_service' not in self._services:
            self._services['lugar_service'] = LugarService(
                self.get_lugar_repository(),
                self.get_registro_busqueda_repository()
            )
        return self._services['lugar_service']
    
    def get_resena_service(self) -> ResenaService:
        """Obtiene el servicio de Reseñas."""
        if 'resena_service' not in self._services:
            self._services['resena_service'] = ResenaService(self.get_resena_repository())
        return self._services['resena_service']
    
    def get_favorito_service(self) -> FavoritoService:
        """Obtiene el servicio de Favoritos."""
        if 'favorito_service' not in self._services:
            self._services['favorito_service'] = FavoritoService(self.get_favorito_repository())
        return self._services['favorito_service']
    
    def get_alerta_service(self) -> AlertaService:
        """Obtiene el servicio de Alertas."""
        if 'alerta_service' not in self._services:
            self._services['alerta_service'] = AlertaService(self.get_alerta_repository())
        return self._services['alerta_service']


# Instancia global del contenedor (inicializada en el archivo de configuración de Django)
_container: Container = None


def get_container() -> Container:
    """Obtiene la instancia global del contenedor."""
    global _container
    if _container is None:
        raise RuntimeError("Container no ha sido inicializado. Llama a initialize_container() primero.")
    return _container


def initialize_container(django_models):
    """Inicializa el contenedor global."""
    global _container
    _container = Container(django_models)
