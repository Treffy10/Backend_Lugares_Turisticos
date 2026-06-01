from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Crear router para registrar viewsets
router = DefaultRouter()
router.register(r'lugares', views.LugarViewSet, basename='lugar')
router.register(r'imagenes', views.ImagenViewSet, basename='imagen')
router.register(r'favoritos', views.FavoritoViewSet, basename='favorito')
router.register(r'resenas', views.ResenaViewSet, basename='resena')
router.register(r'alertas', views.AlertaViewSet, basename='alerta')
router.register(r'analytics', views.AnalyticsViewSet, basename='analytics')

app_name = 'lugares'

urlpatterns = [
    path('', include(router.urls)),
]
