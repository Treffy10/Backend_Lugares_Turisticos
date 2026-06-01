from django.contrib import admin
from .models import Lugar, Imagen, Favorito, Resena, Alerta, RegistroBusqueda


@admin.register(Lugar)
class LugarAdmin(admin.ModelAdmin):
    """Admin para gestionar lugares turísticos."""
    list_display = ('nombre', 'categoria', 'zona', 'activo', 'creado_en')
    list_filter = ('categoria', 'activo', 'creado_en')
    search_fields = ('nombre', 'zona', 'descripcion')
    readonly_fields = ('id', 'creado_en', 'actualizado_en')
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('id', 'nombre', 'descripcion', 'categoria', 'zona')
        }),
        ('Ubicación', {
            'fields': ('latitud', 'longitud')
        }),
        ('Información Práctica', {
            'fields': ('horario_apertura', 'horario_cierre', 'precio_entrada')
        }),
        ('Estado', {
            'fields': ('activo', 'creado_en', 'actualizado_en')
        }),
    )


@admin.register(Imagen)
class ImagenAdmin(admin.ModelAdmin):
    """Admin para gestionar imágenes."""
    list_display = ('lugar', 'es_portada', 'creado_en')
    list_filter = ('es_portada', 'creado_en')
    search_fields = ('lugar__nombre',)
    readonly_fields = ('id', 'creado_en')


@admin.register(Favorito)
class FavoritoAdmin(admin.ModelAdmin):
    """Admin para gestionar favoritos."""
    list_display = ('usuario', 'lugar', 'creado_en')
    list_filter = ('creado_en',)
    search_fields = ('usuario__username', 'lugar__nombre')
    readonly_fields = ('id', 'creado_en')


@admin.register(Resena)
class ResenaAdmin(admin.ModelAdmin):
    """Admin para gestionar reseñas."""
    list_display = ('usuario', 'lugar', 'puntuacion', 'estado', 'creado_en')
    list_filter = ('estado', 'puntuacion', 'creado_en')
    search_fields = ('usuario__username', 'lugar__nombre', 'comentario')
    readonly_fields = ('id', 'creado_en', 'actualizado_en')
    
    fieldsets = (
        ('Información', {
            'fields': ('id', 'usuario', 'lugar')
        }),
        ('Contenido', {
            'fields': ('comentario', 'puntuacion')
        }),
        ('Moderación', {
            'fields': ('estado', 'usuario_baneado')
        }),
        ('Fechas', {
            'fields': ('creado_en', 'actualizado_en')
        }),
    )
    
    actions = ['aprobar_resenas', 'rechazar_resenas']
    
    def aprobar_resenas(self, request, queryset):
        """Acción para aprobar reseñas seleccionadas."""
        updated = queryset.update(estado='aprobada')
        self.message_user(request, f'{updated} reseña(s) aprobada(s).')
    
    def rechazar_resenas(self, request, queryset):
        """Acción para rechazar reseñas seleccionadas."""
        updated = queryset.update(estado='rechazada')
        self.message_user(request, f'{updated} reseña(s) rechazada(s).')


@admin.register(Alerta)
class AlertaAdmin(admin.ModelAdmin):
    """Admin para gestionar alertas."""
    list_display = ('lugar', 'nivel', 'fecha_expiracion', 'activa')
    list_filter = ('nivel', 'fecha_inicio', 'fecha_expiracion')
    search_fields = ('lugar__nombre', 'mensaje')
    readonly_fields = ('id', 'fecha_inicio', 'creado_en')
    
    fieldsets = (
        ('Información', {
            'fields': ('id', 'lugar', 'nivel')
        }),
        ('Contenido', {
            'fields': ('mensaje',)
        }),
        ('Tiempo', {
            'fields': ('fecha_inicio', 'fecha_expiracion')
        }),
        ('Admin', {
            'fields': ('creado_por', 'creado_en')
        }),
    )


@admin.register(RegistroBusqueda)
class RegistroBusquedaAdmin(admin.ModelAdmin):
    """Admin para ver registros de búsqueda."""
    list_display = ('usuario', 'termino_busqueda', 'categoria_filtro', 'lugar_visitado', 'creado_en')
    list_filter = ('categoria_filtro', 'creado_en')
    search_fields = ('usuario__username', 'termino_busqueda', 'lugar_visitado__nombre')
    readonly_fields = ('id', 'creado_en')
