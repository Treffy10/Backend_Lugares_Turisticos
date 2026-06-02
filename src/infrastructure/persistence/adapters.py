"""Adaptador - Convierte modelos Django a entidades de dominio."""
from uuid import UUID
from datetime import datetime
from ...domain.entities import Lugar, Resena, Alerta, Favorito, Imagen, RegistroBusqueda


class LugarAdapter:
    """Convierte modelo Django Lugar a entidad de dominio."""
    
    @staticmethod
    def from_django_model(django_lugar) -> Lugar:
        """Convierte un modelo Django a entidad de dominio."""
        return Lugar(
            id=django_lugar.id,
            nombre=django_lugar.nombre,
            descripcion=django_lugar.descripcion,
            categoria=django_lugar.categoria,
            latitud=float(django_lugar.latitud),
            longitud=float(django_lugar.longitud),
            zona=django_lugar.zona,
            horario_apertura=django_lugar.horario_apertura,
            horario_cierre=django_lugar.horario_cierre,
            precio_entrada=float(django_lugar.precio_entrada),
            activo=django_lugar.activo,
            creado_en=django_lugar.creado_en,
            actualizado_en=django_lugar.actualizado_en,
        )
    
    @staticmethod
    def to_django_model(lugar: Lugar, DjangoLugar):
        """Convierte una entidad de dominio a modelo Django."""
        return DjangoLugar(
            id=lugar.id,
            nombre=lugar.nombre,
            descripcion=lugar.descripcion,
            categoria=lugar.categoria,
            latitud=lugar.latitud,
            longitud=lugar.longitud,
            zona=lugar.zona,
            horario_apertura=lugar.horario_apertura,
            horario_cierre=lugar.horario_cierre,
            precio_entrada=lugar.precio_entrada,
            activo=lugar.activo,
            creado_en=lugar.creado_en,
            actualizado_en=lugar.actualizado_en,
        )


class ResenaAdapter:
    """Convierte modelo Django Resena a entidad de dominio."""
    
    @staticmethod
    def from_django_model(django_resena) -> Resena:
        """Convierte un modelo Django a entidad de dominio."""
        return Resena(
            id=django_resena.id,
            usuario_id=django_resena.usuario_id,
            lugar_id=django_resena.lugar_id,
            comentario=django_resena.comentario,
            puntuacion=django_resena.puntuacion,
            estado=django_resena.estado,
            usuario_baneado=django_resena.usuario_baneado,
            creado_en=django_resena.creado_en,
            actualizado_en=django_resena.actualizado_en,
        )
    
    @staticmethod
    def to_django_model(resena: Resena, DjangoResena):
        """Convierte una entidad de dominio a modelo Django."""
        return DjangoResena(
            id=resena.id,
            usuario_id=resena.usuario_id,
            lugar_id=resena.lugar_id,
            comentario=resena.comentario,
            puntuacion=resena.puntuacion,
            estado=resena.estado,
            usuario_baneado=resena.usuario_baneado,
            creado_en=resena.creado_en,
            actualizado_en=resena.actualizado_en,
        )


class AlertaAdapter:
    """Convierte modelo Django Alerta a entidad de dominio."""
    
    @staticmethod
    def from_django_model(django_alerta) -> Alerta:
        """Convierte un modelo Django a entidad de dominio."""
        return Alerta(
            id=django_alerta.id,
            lugar_id=django_alerta.lugar_id,
            mensaje=django_alerta.mensaje,
            nivel=django_alerta.nivel,
            fecha_inicio=django_alerta.fecha_inicio,
            fecha_expiracion=django_alerta.fecha_expiracion,
            creado_por=django_alerta.creado_por_id,
            creado_en=django_alerta.creado_en,
        )
    
    @staticmethod
    def to_django_model(alerta: Alerta, DjangoAlerta):
        """Convierte una entidad de dominio a modelo Django."""
        return DjangoAlerta(
            id=alerta.id,
            lugar_id=alerta.lugar_id,
            mensaje=alerta.mensaje,
            nivel=alerta.nivel,
            fecha_inicio=alerta.fecha_inicio,
            fecha_expiracion=alerta.fecha_expiracion,
            creado_por_id=alerta.creado_por,
            creado_en=alerta.creado_en,
        )


class FavoritoAdapter:
    """Convierte modelo Django Favorito a entidad de dominio."""
    
    @staticmethod
    def from_django_model(django_favorito) -> Favorito:
        """Convierte un modelo Django a entidad de dominio."""
        return Favorito(
            id=django_favorito.id,
            usuario_id=django_favorito.usuario_id,
            lugar_id=django_favorito.lugar_id,
            creado_en=django_favorito.creado_en,
        )
    
    @staticmethod
    def to_django_model(favorito: Favorito, DjangoFavorito):
        """Convierte una entidad de dominio a modelo Django."""
        return DjangoFavorito(
            id=favorito.id,
            usuario_id=favorito.usuario_id,
            lugar_id=favorito.lugar_id,
            creado_en=favorito.creado_en,
        )


class ImagenAdapter:
    """Convierte modelo Django Imagen a entidad de dominio."""
    
    @staticmethod
    def from_django_model(django_imagen) -> Imagen:
        """Convierte un modelo Django a entidad de dominio."""
        return Imagen(
            id=django_imagen.id,
            lugar_id=django_imagen.lugar_id,
            imagen_url=django_imagen.imagen.url if django_imagen.imagen else "",
            es_portada=django_imagen.es_portada,
            creado_en=django_imagen.creado_en,
        )


class RegistroBusquedaAdapter:
    """Convierte modelo Django RegistroBusqueda a entidad de dominio."""
    
    @staticmethod
    def from_django_model(django_registro) -> RegistroBusqueda:
        """Convierte un modelo Django a entidad de dominio."""
        return RegistroBusqueda(
            id=django_registro.id,
            usuario_id=django_registro.usuario_id,
            termino_busqueda=django_registro.termino_busqueda,
            categoria_filtro=django_registro.categoria_filtro,
            lugares_encontrados=django_registro.lugares_encontrados,
            lugar_visitado_id=django_registro.lugar_visitado_id,
            creado_en=django_registro.creado_en,
        )
