"""Repositorio de Reseñas implementado con Django ORM."""
from typing import List, Optional
from uuid import UUID
from django.db.models import Avg
from ...domain.entities import Resena
from ...domain.repositories import ResenaRepository
from ..persistence.adapters import ResenaAdapter


class DjangoResenaRepository(ResenaRepository):
    """Implementación del repositorio de Reseñas usando Django ORM."""
    
    def __init__(self, django_resena_model):
        self.ResenaModel = django_resena_model
    
    def crear(self, resena: Resena) -> Resena:
        """Crea una nueva reseña."""
        django_resena = ResenaAdapter.to_django_model(resena, self.ResenaModel)
        django_resena.save()
        return ResenaAdapter.from_django_model(django_resena)
    
    def obtener_por_id(self, resena_id: UUID) -> Optional[Resena]:
        """Obtiene una reseña por su ID."""
        try:
            django_resena = self.ResenaModel.objects.get(id=resena_id)
            return ResenaAdapter.from_django_model(django_resena)
        except self.ResenaModel.DoesNotExist:
            return None
    
    def obtener_por_lugar(self, lugar_id: UUID, solo_aprobadas: bool = True) -> List[Resena]:
        """Obtiene todas las reseñas de un lugar."""
        query = self.ResenaModel.objects.filter(lugar_id=lugar_id)
        
        if solo_aprobadas:
            query = query.filter(estado='aprobada')
        
        return [ResenaAdapter.from_django_model(r) for r in query.order_by('-creado_en')]
    
    def obtener_por_usuario_lugar(self, usuario_id: UUID, lugar_id: UUID) -> Optional[Resena]:
        """Obtiene la reseña de un usuario para un lugar específico."""
        try:
            django_resena = self.ResenaModel.objects.get(usuario_id=usuario_id, lugar_id=lugar_id)
            return ResenaAdapter.from_django_model(django_resena)
        except self.ResenaModel.DoesNotExist:
            return None
    
    def obtener_pendientes(self) -> List[Resena]:
        """Obtiene todas las reseñas pendientes de aprobación."""
        query = self.ResenaModel.objects.filter(estado='pendiente').order_by('creado_en')
        return [ResenaAdapter.from_django_model(r) for r in query]
    
    def actualizar(self, resena: Resena) -> Resena:
        """Actualiza una reseña existente."""
        django_resena = self.ResenaModel.objects.get(id=resena.id)
        
        django_resena.comentario = resena.comentario
        django_resena.puntuacion = resena.puntuacion
        django_resena.estado = resena.estado
        django_resena.usuario_baneado = resena.usuario_baneado
        django_resena.actualizado_en = resena.actualizado_en
        
        django_resena.save()
        return ResenaAdapter.from_django_model(django_resena)
    
    def eliminar(self, resena_id: UUID) -> bool:
        """Elimina una reseña."""
        try:
            self.ResenaModel.objects.get(id=resena_id).delete()
            return True
        except self.ResenaModel.DoesNotExist:
            return False
    
    def obtener_puntuacion_promedio(self, lugar_id: UUID) -> float:
        """Calcula la puntuación promedio de un lugar."""
        resultado = self.ResenaModel.objects.filter(
            lugar_id=lugar_id,
            estado='aprobada'
        ).aggregate(promedio=Avg('puntuacion'))
        
        return resultado['promedio'] or 0
    
    def contar_aprobadas(self, lugar_id: UUID) -> int:
        """Cuenta las reseñas aprobadas de un lugar."""
        return self.ResenaModel.objects.filter(
            lugar_id=lugar_id,
            estado='aprobada'
        ).count()
