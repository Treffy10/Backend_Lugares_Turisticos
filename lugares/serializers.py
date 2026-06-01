from rest_framework import serializers
from django.contrib.auth.models import User
from .models import (
    Lugar, Imagen, Favorito, Resena, Alerta, RegistroBusqueda,
    CATEGORIA_CHOICES, NIVEL_ALERTA_CHOICES, ESTADO_RESENA_CHOICES
)


# ==================== SERIALIZERS SIMPLES ====================
class ImagenSerializer(serializers.ModelSerializer):
    """Serializer para imágenes de lugares."""
    
    class Meta:
        model = Imagen
        fields = ['id', 'imagen', 'es_portada', 'creado_en']
        read_only_fields = ['id', 'creado_en']


class UserSerializer(serializers.ModelSerializer):
    """Serializer básico para usuarios."""
    
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']
        read_only_fields = ['id']


# ==================== SERIALIZERS DE LUGAR ====================
class LugarListSerializer(serializers.ModelSerializer):
    """
    Serializer para listar lugares.
    Incluye información básica e imagen de portada.
    """
    imagen_portada = serializers.SerializerMethodField()
    puntuacion_promedio = serializers.SerializerMethodField()
    total_resenas = serializers.SerializerMethodField()
    
    class Meta:
        model = Lugar
        fields = [
            'id', 'nombre', 'categoria', 'zona', 'imagen_portada',
            'precio_entrada', 'puntuacion_promedio', 'total_resenas'
        ]
    
    def get_imagen_portada(self, obj):
        """Obtiene la URL de la imagen de portada."""
        imagen = obj.imagenes.filter(es_portada=True).first()
        if imagen:
            request = self.context.get('request')
            return request.build_absolute_uri(imagen.imagen.url) if request else imagen.imagen.url
        return None
    
    def get_puntuacion_promedio(self, obj):
        """Calcula la puntuación promedio de las reseñas aprobadas."""
        resenas = obj.resenas.filter(estado='aprobada')
        if resenas.exists():
            total = sum(r.puntuacion for r in resenas)
            return round(total / resenas.count(), 2)
        return 0
    
    def get_total_resenas(self, obj):
        """Cuenta el total de reseñas aprobadas."""
        return obj.resenas.filter(estado='aprobada').count()


class LugarDetailSerializer(serializers.ModelSerializer):
    """
    Serializer detallado para un lugar específico.
    Incluye imágenes, alertas, reseñas y favoritos.
    """
    imagenes = ImagenSerializer(many=True, read_only=True)
    alertas_activas = serializers.SerializerMethodField()
    resenas = serializers.SerializerMethodField()
    es_favorito = serializers.SerializerMethodField()
    puntuacion_promedio = serializers.SerializerMethodField()
    
    class Meta:
        model = Lugar
        fields = [
            'id', 'nombre', 'descripcion', 'categoria', 'zona',
            'latitud', 'longitud', 'horario_apertura', 'horario_cierre',
            'precio_entrada', 'activo', 'imagenes', 'alertas_activas',
            'resenas', 'es_favorito', 'puntuacion_promedio',
            'creado_en', 'actualizado_en'
        ]
        read_only_fields = ['id', 'creado_en', 'actualizado_en']
    
    def get_alertas_activas(self, obj):
        """Obtiene las alertas vigentes del lugar."""
        alertas = obj.alertas.filter(fecha_expiracion__gt=serializers.timezone.now())
        return AlertaSerializer(alertas, many=True).data
    
    def get_resenas(self, obj):
        """Obtiene las reseñas aprobadas del lugar."""
        resenas = obj.resenas.filter(estado='aprobada')
        return ResenaListSerializer(resenas, many=True).data
    
    def get_es_favorito(self, obj):
        """Verifica si el lugar es favorito del usuario actual."""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.favoritos.filter(usuario=request.user).exists()
        return False
    
    def get_puntuacion_promedio(self, obj):
        """Calcula la puntuación promedio."""
        resenas = obj.resenas.filter(estado='aprobada')
        if resenas.exists():
            total = sum(r.puntuacion for r in resenas)
            return round(total / resenas.count(), 2)
        return 0


class LugarCreateUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer para crear y actualizar lugares.
    Solo administradores pueden usar este serializer.
    """
    
    class Meta:
        model = Lugar
        fields = [
            'nombre', 'descripcion', 'categoria', 'zona',
            'latitud', 'longitud', 'horario_apertura', 'horario_cierre',
            'precio_entrada'
        ]
    
    def validate_categoria(self, value):
        """Valida que la categoría sea válida."""
        valid_categories = dict(CATEGORIA_CHOICES)
        if value not in valid_categories:
            raise serializers.ValidationError("Categoría inválida.")
        return value


# ==================== SERIALIZERS DE FAVORITO ====================
class FavoritoSerializer(serializers.ModelSerializer):
    """Serializer para favoritos."""
    lugar = LugarListSerializer(read_only=True)
    
    class Meta:
        model = Favorito
        fields = ['id', 'lugar', 'creado_en']
        read_only_fields = ['id', 'creado_en']


# ==================== SERIALIZERS DE RESEÑA ====================
class ResenaListSerializer(serializers.ModelSerializer):
    """Serializer para listar reseñas."""
    usuario = UserSerializer(read_only=True)
    
    class Meta:
        model = Resena
        fields = [
            'id', 'usuario', 'comentario', 'puntuacion',
            'estado', 'creado_en'
        ]
        read_only_fields = ['id', 'estado', 'creado_en']


class ResenaCreateSerializer(serializers.ModelSerializer):
    """
    Serializer para crear reseñas.
    Solo usuarios autenticados pueden crear reseñas.
    """
    
    class Meta:
        model = Resena
        fields = ['lugar', 'comentario', 'puntuacion']
    
    def validate_comentario(self, value):
        """Valida la longitud del comentario (10-500 caracteres)."""
        if len(value) < 10:
            raise serializers.ValidationError(
                "El comentario debe tener al menos 10 caracteres."
            )
        if len(value) > 500:
            raise serializers.ValidationError(
                "El comentario no puede exceder 500 caracteres."
            )
        return value
    
    def validate_puntuacion(self, value):
        """Valida que la puntuación esté entre 1 y 5."""
        if value < 1 or value > 5:
            raise serializers.ValidationError(
                "La puntuación debe estar entre 1 y 5 estrellas."
            )
        return value


class ResenaAprobacionSerializer(serializers.ModelSerializer):
    """Serializer para aprobar/rechazar reseñas (admin)."""
    
    class Meta:
        model = Resena
        fields = ['id', 'estado', 'usuario_baneado']


# ==================== SERIALIZERS DE ALERTA ====================
class AlertaSerializer(serializers.ModelSerializer):
    """Serializer para alertas."""
    
    class Meta:
        model = Alerta
        fields = [
            'id', 'lugar', 'mensaje', 'nivel', 'fecha_expiracion',
            'creado_en'
        ]
        read_only_fields = ['id', 'fecha_inicio', 'creado_en']
    
    def validate_nivel(self, value):
        """Valida que el nivel sea válido."""
        valid_levels = dict(NIVEL_ALERTA_CHOICES)
        if value not in valid_levels:
            raise serializers.ValidationError("Nivel de alerta inválido.")
        return value


# ==================== SERIALIZERS DE ANALÍTICA ====================
class TopLugaresSerializer(serializers.Serializer):
    """Serializer para el ranking de lugares más buscados."""
    lugar_id = serializers.UUIDField()
    lugar_nombre = serializers.CharField()
    total_busquedas = serializers.IntegerField()
    total_visitas = serializers.IntegerField()
    puntuacion_promedio = serializers.FloatField()


# ==================== SERIALIZERS DE BÚSQUEDA ====================
class RegistroBusquedaSerializer(serializers.ModelSerializer):
    """Serializer para registrar búsquedas (uso interno)."""
    
    class Meta:
        model = RegistroBusqueda
        fields = [
            'termino_busqueda', 'categoria_filtro',
            'lugares_encontrados', 'lugar_visitado'
        ]
