from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
import uuid

# ==================== CATEGORÍAS ====================
CATEGORIA_CHOICES = [
    ('naturaleza', 'Naturaleza'),
    ('cataratas', 'Cataratas'),
    ('cuevas', 'Cuevas'),
    ('miradores', 'Miradores'),
    ('gastronomia', 'Gastronomía'),
]

# ==================== NIVELES DE ALERTA ====================
NIVEL_ALERTA_CHOICES = [
    ('informativo', 'Informativo'),
    ('precaucion', 'Precaución'),
    ('peligro', 'Peligro'),
]

# ==================== ESTADO DE RESEÑA ====================
ESTADO_RESENA_CHOICES = [
    ('pendiente', 'Pendiente'),
    ('aprobada', 'Aprobada'),
    ('rechazada', 'Rechazada'),
]


# ==================== MODELO: LUGAR ====================
class Lugar(models.Model):
    """
    Modelo que representa un lugar turístico en la plataforma.
    Almacena información de atractivos, coordenadas, horarios y precios.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Información básica
    nombre = models.CharField(max_length=255, unique=True)
    descripcion = models.TextField()
    categoria = models.CharField(max_length=20, choices=CATEGORIA_CHOICES)
    
    # Ubicación
    latitud = models.DecimalField(max_digits=9, decimal_places=6)
    longitud = models.DecimalField(max_digits=9, decimal_places=6)
    zona = models.CharField(max_length=255)
    
    # Información práctica
    horario_apertura = models.TimeField(null=True, blank=True)
    horario_cierre = models.TimeField(null=True, blank=True)
    precio_entrada = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        null=True, 
        blank=True
    )
    
    # Estado
    activo = models.BooleanField(default=True, db_index=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-creado_en']
        indexes = [
            models.Index(fields=['categoria']),
            models.Index(fields=['activo']),
            models.Index(fields=['nombre']),
        ]
    
    def __str__(self):
        return self.nombre


# ==================== MODELO: IMAGEN ====================
class Imagen(models.Model):
    """
    Almacena las imágenes de los lugares turísticos.
    Una imagen está asociada a un lugar específico.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    lugar = models.ForeignKey(
        Lugar, 
        on_delete=models.CASCADE, 
        related_name='imagenes'
    )
    imagen = models.ImageField(upload_to='lugares/%Y/%m/%d/')
    es_portada = models.BooleanField(default=False)
    creado_en = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-es_portada', '-creado_en']
    
    def __str__(self):
        return f"Imagen de {self.lugar.nombre}"


# ==================== MODELO: FAVORITO ====================
class Favorito(models.Model):
    """
    Almacena los lugares guardados como favoritos por los usuarios.
    Permite a los turistas marcar lugares de interés.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    usuario = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='favoritos'
    )
    lugar = models.ForeignKey(
        Lugar, 
        on_delete=models.CASCADE, 
        related_name='favoritos'
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('usuario', 'lugar')
        verbose_name_plural = 'Favoritos'
    
    def __str__(self):
        return f"{self.usuario.username} - {self.lugar.nombre}"


# ==================== MODELO: RESEÑA ====================
class Resena(models.Model):
    """
    Almacena las reseñas y comentarios de usuarios sobre los lugares.
    Incluye sistema de puntuación por estrellas y moderación.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    usuario = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='resenas'
    )
    lugar = models.ForeignKey(
        Lugar, 
        on_delete=models.CASCADE, 
        related_name='resenas'
    )
    
    # Contenido
    comentario = models.TextField(
        validators=[
            MinValueValidator(10),  # Mínimo 10 caracteres
            MaxValueValidator(500),  # Máximo 500 caracteres
        ]
    )
    puntuacion = models.IntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )
    
    # Moderación
    estado = models.CharField(
        max_length=20,
        choices=ESTADO_RESENA_CHOICES,
        default='pendiente'
    )
    usuario_baneado = models.BooleanField(default=False)
    
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-creado_en']
        unique_together = ('usuario', 'lugar')  # Una reseña por usuario por lugar
        indexes = [
            models.Index(fields=['estado']),
            models.Index(fields=['lugar']),
        ]
    
    def __str__(self):
        return f"Reseña de {self.usuario.username} - {self.lugar.nombre}"


# ==================== MODELO: ALERTA ====================
class Alerta(models.Model):
    """
    Almacena las alertas y avisos de emergencia publicados en lugares.
    Permite informar sobre cambios climáticos, cierres temporales, etc.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    lugar = models.ForeignKey(
        Lugar, 
        on_delete=models.CASCADE, 
        related_name='alertas'
    )
    
    # Contenido
    mensaje = models.TextField()
    nivel = models.CharField(
        max_length=20,
        choices=NIVEL_ALERTA_CHOICES
    )
    
    # Control de tiempo
    fecha_inicio = models.DateTimeField(auto_now_add=True)
    fecha_expiracion = models.DateTimeField()
    
    # Admin
    creado_por = models.ForeignKey(
        User, 
        on_delete=models.PROTECT,
        related_name='alertas_creadas'
    )
    creado_en = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-fecha_inicio']
        indexes = [
            models.Index(fields=['lugar']),
            models.Index(fields=['fecha_expiracion']),
        ]
    
    def __str__(self):
        return f"Alerta [{self.nivel}] - {self.lugar.nombre}"
    
    @property
    def activa(self):
        """Verifica si la alerta sigue vigente."""
        return timezone.now() < self.fecha_expiracion


# ==================== MODELO: REGISTRO DE BÚSQUEDA ====================
class RegistroBusqueda(models.Model):
    """
    Almacena un registro de todas las búsquedas y filtros realizados.
    Utilizado para generar analítica y reportes.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    usuario = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='registros_busqueda'
    )
    
    # Búsqueda
    termino_busqueda = models.CharField(max_length=255, blank=True)
    categoria_filtro = models.CharField(
        max_length=20,
        choices=CATEGORIA_CHOICES,
        blank=True
    )
    
    # Resultado
    lugares_encontrados = models.IntegerField(default=0)
    lugar_visitado = models.ForeignKey(
        Lugar,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='visto_en_busquedas'
    )
    
    creado_en = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-creado_en']
        indexes = [
            models.Index(fields=['lugar_visitado']),
            models.Index(fields=['creado_en']),
        ]
    
    def __str__(self):
        return f"Búsqueda - {self.termino_busqueda or self.categoria_filtro}"
