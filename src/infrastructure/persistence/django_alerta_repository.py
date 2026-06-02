"""Repositorio de Alertas implementado con Django ORM."""
from typing import List, Optional
from uuid import UUID
from datetime import datetime
from ...domain.entities import Alerta
from ...domain.repositories import AlertaRepository
from ..persistence.adapters import AlertaAdapter


class DjangoAlertaRepository(AlertaRepository):
    """Implementación del repositorio de Alertas usando Django ORM."""
    
    def __init__(self, django_alerta_model):
        self.AlertaModel = django_alerta_model
    
    def crear(self, alerta: Alerta) -> Alerta:
        """Crea una nueva alerta."""
        django_alerta = AlertaAdapter.to_django_model(alerta, self.AlertaModel)
        django_alerta.save()
        return AlertaAdapter.from_django_model(django_alerta)
    
    def obtener_por_id(self, alerta_id: UUID) -> Optional[Alerta]:
        """Obtiene una alerta por su ID."""
        try:
            django_alerta = self.AlertaModel.objects.get(id=alerta_id)
            return AlertaAdapter.from_django_model(django_alerta)
        except self.AlertaModel.DoesNotExist:
            return None
    
    def obtener_activas(self) -> List[Alerta]:
        """Obtiene todas las alertas activas."""
        ahora = datetime.now()
        query = self.AlertaModel.objects.filter(fecha_expiracion__gt=ahora).order_by('-creado_en')
        return [AlertaAdapter.from_django_model(a) for a in query]
    
    def obtener_por_lugar(self, lugar_id: UUID) -> List[Alerta]:
        """Obtiene todas las alertas de un lugar."""
        query = self.AlertaModel.objects.filter(lugar_id=lugar_id).order_by('-creado_en')
        return [AlertaAdapter.from_django_model(a) for a in query]
    
    def obtener_activas_por_lugar(self, lugar_id: UUID) -> List[Alerta]:
        """Obtiene todas las alertas activas de un lugar."""
        ahora = datetime.now()
        query = self.AlertaModel.objects.filter(
            lugar_id=lugar_id,
            fecha_expiracion__gt=ahora
        ).order_by('-creado_en')
        return [AlertaAdapter.from_django_model(a) for a in query]
    
    def eliminar(self, alerta_id: UUID) -> bool:
        """Elimina una alerta."""
        try:
            self.AlertaModel.objects.get(id=alerta_id).delete()
            return True
        except self.AlertaModel.DoesNotExist:
            return False
