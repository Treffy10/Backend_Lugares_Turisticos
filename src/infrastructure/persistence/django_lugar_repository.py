"""Repositorio de Lugares implementado con Django ORM."""
from typing import List, Optional, Tuple
from uuid import UUID
from datetime import datetime, timedelta
from django.db.models import Q, Avg, Count
from ...domain.entities import Lugar
from ...domain.repositories import LugarRepository
from ..persistence.adapters import LugarAdapter
# Los modelos Django se importarán en tiempo de ejecución para evitar dependencias circulares


class DjangoLugarRepository(LugarRepository):
    """Implementación del repositorio de Lugares usando Django ORM."""
    
    def __init__(self, django_lugar_model, django_resena_model, django_registro_busqueda_model):
        self.LugarModel = django_lugar_model
        self.ResenaModel = django_resena_model
        self.RegistroBusquedaModel = django_registro_busqueda_model
    
    def crear(self, lugar: Lugar) -> Lugar:
        """Crea un nuevo lugar."""
        django_lugar = LugarAdapter.to_django_model(lugar, self.LugarModel)
        django_lugar.save()
        return LugarAdapter.from_django_model(django_lugar)
    
    def obtener_por_id(self, lugar_id: UUID) -> Optional[Lugar]:
        """Obtiene un lugar por su ID."""
        try:
            django_lugar = self.LugarModel.objects.get(id=lugar_id)
            return LugarAdapter.from_django_model(django_lugar)
        except self.LugarModel.DoesNotExist:
            return None
    
    def obtener_todos(self, pagina: int = 1, items_por_pagina: int = 12) -> Tuple[List[Lugar], int]:
        """Obtiene todos los lugares activos con paginación."""
        query = self.LugarModel.objects.filter(activo=True).order_by('-creado_en')
        total = query.count()
        
        inicio = (pagina - 1) * items_por_pagina
        fin = inicio + items_por_pagina
        
        lugares = [LugarAdapter.from_django_model(lugar) for lugar in query[inicio:fin]]
        return lugares, total
    
    def buscar(self, termino: str, pagina: int = 1, items_por_pagina: int = 12) -> Tuple[List[Lugar], int]:
        """Busca lugares por nombre, descripción o zona."""
        query = self.LugarModel.objects.filter(
            Q(activo=True) & 
            (Q(nombre__icontains=termino) | Q(descripcion__icontains=termino) | Q(zona__icontains=termino))
        ).order_by('-creado_en')
        
        total = query.count()
        
        inicio = (pagina - 1) * items_por_pagina
        fin = inicio + items_por_pagina
        
        lugares = [LugarAdapter.from_django_model(lugar) for lugar in query[inicio:fin]]
        return lugares, total
    
    def filtrar_por_categoria(self, categoria: str, pagina: int = 1, items_por_pagina: int = 12) -> Tuple[List[Lugar], int]:
        """Filtra lugares por categoría."""
        query = self.LugarModel.objects.filter(activo=True, categoria=categoria).order_by('-creado_en')
        total = query.count()
        
        inicio = (pagina - 1) * items_por_pagina
        fin = inicio + items_por_pagina
        
        lugares = [LugarAdapter.from_django_model(lugar) for lugar in query[inicio:fin]]
        return lugares, total
    
    def actualizar(self, lugar: Lugar) -> Lugar:
        """Actualiza un lugar existente."""
        django_lugar = self.LugarModel.objects.get(id=lugar.id)
        
        django_lugar.nombre = lugar.nombre
        django_lugar.descripcion = lugar.descripcion
        django_lugar.categoria = lugar.categoria
        django_lugar.latitud = lugar.latitud
        django_lugar.longitud = lugar.longitud
        django_lugar.zona = lugar.zona
        django_lugar.horario_apertura = lugar.horario_apertura
        django_lugar.horario_cierre = lugar.horario_cierre
        django_lugar.precio_entrada = lugar.precio_entrada
        django_lugar.activo = lugar.activo
        django_lugar.actualizado_en = lugar.actualizado_en
        
        django_lugar.save()
        return LugarAdapter.from_django_model(django_lugar)
    
    def eliminar(self, lugar_id: UUID) -> bool:
        """Elimina un lugar."""
        try:
            self.LugarModel.objects.get(id=lugar_id).delete()
            return True
        except self.LugarModel.DoesNotExist:
            return False
    
    def ocultar(self, lugar_id: UUID) -> Lugar:
        """Oculta un lugar (baja lógica)."""
        django_lugar = self.LugarModel.objects.get(id=lugar_id)
        django_lugar.activo = False
        django_lugar.actualizado_en = datetime.now()
        django_lugar.save()
        return LugarAdapter.from_django_model(django_lugar)
    
    def mostrar(self, lugar_id: UUID) -> Lugar:
        """Muestra un lugar (alta lógica)."""
        django_lugar = self.LugarModel.objects.get(id=lugar_id)
        django_lugar.activo = True
        django_lugar.actualizado_en = datetime.now()
        django_lugar.save()
        return LugarAdapter.from_django_model(django_lugar)
    
    def obtener_con_puntuacion(self, lugar_id: UUID) -> Optional[dict]:
        """Obtiene un lugar con su puntuación promedio calculada."""
        try:
            lugar_dict = self.LugarModel.objects.filter(id=lugar_id).values(
                'id', 'nombre', 'descripcion', 'categoria', 'latitud', 'longitud',
                'zona', 'horario_apertura', 'horario_cierre', 'precio_entrada',
                'activo', 'creado_en', 'actualizado_en'
            ).first()
            
            if not lugar_dict:
                return None
            
            # Calcular puntuación promedio y contar reseñas
            stats = self.ResenaModel.objects.filter(
                lugar_id=lugar_id,
                estado='aprobada'
            ).aggregate(
                puntuacion_promedio=Avg('puntuacion'),
                total_resenas=Count('id')
            )
            
            lugar_dict['puntuacion_promedio'] = stats['puntuacion_promedio'] or 0
            lugar_dict['total_resenas'] = stats['total_resenas'] or 0
            
            return lugar_dict
        except self.LugarModel.DoesNotExist:
            return None
    
    def obtener_top_lugares(self, dias: int = 30, limite: int = 10) -> List[dict]:
        """Obtiene los top N lugares más buscados en los últimos N días."""
        fecha_limite = datetime.now() - timedelta(days=dias)
        
        top_lugares = self.RegistroBusquedaModel.objects.filter(
            creado_en__gte=fecha_limite
        ).values('lugar_visitado_id').annotate(
            total_visitas=Count('id')
        ).order_by('-total_visitas')[:limite]
        
        resultado = []
        for item in top_lugares:
            if item['lugar_visitado_id']:
                lugar_dict = self.obtener_con_puntuacion(item['lugar_visitado_id'])
                if lugar_dict:
                    lugar_dict['total_visitas'] = item['total_visitas']
                    resultado.append(lugar_dict)
        
        return resultado
