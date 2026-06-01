# 🏨 Marketplace Turístico - Backend API

Backend desarrollado en **Django 6.0.5** con **Django REST Framework** para la aplicación "Marketplace Turístico".

## 📋 Tabla de Contenidos
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Base de Datos](#base-de-datos)
- [Estructura de Proyectos](#estructura-de-proyectos)
- [Endpoints de API](#endpoints-de-api)
- [Autenticación](#autenticación)
- [Modelos de Datos](#modelos-de-datos)

## 🚀 Instalación

### Prerequisitos
- Python 3.8+
- pip
- virtualenv

### Pasos

1. **Crear y activar virtual environment:**
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
source venv/bin/activate     # Linux/Mac
```

2. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

3. **Aplicar migraciones:**
```bash
python manage.py makemigrations
python manage.py migrate
```

4. **Crear superuser:**
```bash
python manage.py createsuperuser
```

5. **Iniciar servidor de desarrollo:**
```bash
python manage.py runserver
```

El servidor estará disponible en `http://127.0.0.1:8000`

## ⚙️ Configuración

### ALLOWED_HOSTS
Actualmente configurado para desarrollo local. En producción, actualizar `mysite/settings.py`:

```python
ALLOWED_HOSTS = ['tudominio.com', 'www.tudominio.com']
```

### CORS
Los siguientes orígenes están permitidos:
- `http://localhost:4200` (Angular dev)
- `http://localhost:3000`
- `http://127.0.0.1:4200`
- `http://127.0.0.1:3000`

## 🗄️ Base de Datos

**Sistema**: SQLite (desarrollo) / PostgreSQL (producción recomendado)

### Modelos principales:

1. **Lugar** - Lugares turísticos
2. **Imagen** - Galería de imágenes de lugares
3. **Favorito** - Lugares guardados por usuario
4. **Reseña** - Comentarios y puntuaciones
5. **Alerta** - Avisos de emergencia
6. **RegistroBusqueda** - Analítica de búsquedas

## 📁 Estructura de Proyecto

```
lugares_turisticos/
├── mysite/                  # Configuración principal
│   ├── settings.py         # Configuración de Django
│   ├── urls.py             # URLs principales
│   └── wsgi.py             # WSGI config
├── lugares/                 # App principal
│   ├── models.py           # Modelos de datos
│   ├── serializers.py      # Serializers de DRF
│   ├── views.py            # ViewSets de API
│   ├── urls.py             # URLs de la app
│   ├── admin.py            # Admin interface
│   └── permissions.py      # Permisos personalizados
├── usuarios/               # App de usuarios (futura)
├── manage.py               # Django management
├── requirements.txt        # Dependencias
└── db.sqlite3             # Base de datos (desarrollo)
```

## 🔌 Endpoints de API

### Base URL
```
http://localhost:8000/api/
```

### 📍 Lugares Turísticos

#### Listar lugares
```
GET /api/lugares/
```
**Parámetros query:**
- `page`: Número de página (default: 1)
- `page_size`: Resultados por página (default: 12)
- `search`: Buscar por nombre, descripción o zona
- `ordering`: Ordenar por campo (ej: `-creado_en`)

**Respuesta (200):**
```json
{
  "count": 24,
  "next": "http://localhost:8000/api/lugares/?page=2",
  "previous": null,
  "results": [
    {
      "id": "uuid",
      "nombre": "Cueva de las Lechuzas",
      "categoria": "cuevas",
      "zona": "Huancayo",
      "imagen_portada": "http://...",
      "precio_entrada": "25.00",
      "puntuacion_promedio": 4.5,
      "total_resenas": 8
    }
  ]
}
```

#### Detalle del lugar
```
GET /api/lugares/{id}/
```

**Respuesta (200):**
```json
{
  "id": "uuid",
  "nombre": "Cueva de las Lechuzas",
  "descripcion": "Una cueva mística...",
  "categoria": "cuevas",
  "zona": "Huancayo",
  "latitud": "-12.065",
  "longitud": "-75.210",
  "horario_apertura": "08:00:00",
  "horario_cierre": "17:00:00",
  "precio_entrada": "25.00",
  "activo": true,
  "imagenes": [
    {
      "id": "uuid",
      "imagen": "http://localhost:8000/media/...",
      "es_portada": true,
      "creado_en": "2026-06-01T10:30:00Z"
    }
  ],
  "alertas_activas": [],
  "resenas": [],
  "es_favorito": false,
  "puntuacion_promedio": 0,
  "creado_en": "2026-06-01T10:30:00Z",
  "actualizado_en": "2026-06-01T10:30:00Z"
}
```

#### Crear lugar (Admin)
```
POST /api/lugares/
Content-Type: application/json
Authorization: Token <token>

{
  "nombre": "Nuevo Lugar",
  "descripcion": "Descripción...",
  "categoria": "naturaleza",
  "zona": "Zona 1",
  "latitud": "-12.065",
  "longitud": "-75.210",
  "horario_apertura": "08:00:00",
  "horario_cierre": "18:00:00",
  "precio_entrada": "30.00"
}
```

**Respuesta (201):**
```json
{
  "id": "uuid",
  "nombre": "Nuevo Lugar",
  ...
}
```

#### Buscar lugares
```
GET /api/lugares/search/?q=Cueva
```

**Respuesta (200):**
```json
{
  "cantidad": 3,
  "resultados": [...]
}
```

#### Filtrar por categoría
```
GET /api/lugares/filter/?categoria=cataratas
```

**Categorías disponibles:**
- `naturaleza`
- `cataratas`
- `cuevas`
- `miradores`
- `gastronomia`

#### Ocultar lugar (Admin)
```
PATCH /api/lugares/{id}/ocultar/
Authorization: Token <token>
```

#### Mostrar lugar (Admin)
```
PATCH /api/lugares/{id}/mostrar/
Authorization: Token <token>
```

---

### ❤️ Favoritos

#### Listar mis favoritos
```
GET /api/favoritos/
Authorization: Token <token>
```

#### Agregar favorito
```
POST /api/favoritos/
Authorization: Token <token>

{
  "lugar": "uuid"
}
```

#### Alternar favorito
```
POST /api/favoritos/toggle/?lugar_id=uuid
Authorization: Token <token>
```

#### Eliminar favorito
```
DELETE /api/favoritos/{id}/
Authorization: Token <token>
```

---

### ⭐ Reseñas

#### Listar reseñas aprobadas
```
GET /api/resenas/
```

#### Crear reseña
```
POST /api/resenas/
Authorization: Token <token>

{
  "lugar": "uuid",
  "comentario": "Excelente lugar, muy recomendado!",
  "puntuacion": 5
}
```

**Validaciones:**
- Comentario: 10-500 caracteres
- Puntuación: 1-5 estrellas
- Solo un usuario puede reseñar un lugar

#### Reseñas pendientes (Admin)
```
GET /api/resenas/pendientes/
Authorization: Token <token>
```

#### Aprobar reseña (Admin)
```
PATCH /api/resenas/{id}/aprobar/
Authorization: Token <token>
```

#### Rechazar reseña (Admin)
```
PATCH /api/resenas/{id}/rechazar/
Authorization: Token <token>

{
  "banear": false
}
```

---

### 🚨 Alertas

#### Listar alertas activas
```
GET /api/alertas/
```

#### Crear alerta (Admin)
```
POST /api/alertas/
Authorization: Token <token>

{
  "lugar": "uuid",
  "mensaje": "Acceso restringido por lluvias",
  "nivel": "precaucion",
  "fecha_expiracion": "2026-06-02T18:00:00Z"
}
```

**Niveles disponibles:**
- `informativo` (Azul)
- `precaucion` (Amarillo)
- `peligro` (Rojo)

#### Eliminar alerta (Admin)
```
DELETE /api/alertas/{id}/
Authorization: Token <token>
```

---

### 📊 Analítica (Admin)

#### Top 10 lugares más buscados
```
GET /api/analytics/top-lugares/?dias=30
Authorization: Token <token>
```

**Parámetros:**
- `dias`: Período en días (default: 30)

**Respuesta (200):**
```json
{
  "periodo_dias": 30,
  "fecha_inicio": "2026-05-02T...",
  "total_resultados": 10,
  "datos": [
    {
      "lugar_id": "uuid",
      "lugar_nombre": "Cueva de las Lechuzas",
      "total_visitas": 45,
      "puntuacion_promedio": 4.5,
      "resenias_count": 8
    }
  ]
}
```

---

## 🔐 Autenticación

### Token Authentication

1. **Obtener token** (mediante Django admin o endpoint personalizado)
2. **Usar en requests:**
```bash
curl -H "Authorization: Token your-token-here" http://localhost:8000/api/lugares/
```

### Headers requeridos
```
Authorization: Token <token>
Content-Type: application/json
```

---

## 📦 Modelos de Datos

### Lugar
```python
{
  id: UUID,
  nombre: String(255),
  descripcion: Text,
  categoria: Choice(['naturaleza', 'cataratas', 'cuevas', 'miradores', 'gastronomia']),
  latitud: Decimal(9,6),
  longitud: Decimal(9,6),
  zona: String(255),
  horario_apertura: Time,
  horario_cierre: Time,
  precio_entrada: Decimal(10,2),
  activo: Boolean,
  creado_en: DateTime,
  actualizado_en: DateTime
}
```

### Imagen
```python
{
  id: UUID,
  lugar: ForeignKey(Lugar),
  imagen: ImageField,
  es_portada: Boolean,
  creado_en: DateTime
}
```

### Favorito
```python
{
  id: UUID,
  usuario: ForeignKey(User),
  lugar: ForeignKey(Lugar),
  creado_en: DateTime
}
```

### Reseña
```python
{
  id: UUID,
  usuario: ForeignKey(User),
  lugar: ForeignKey(Lugar),
  comentario: Text(10-500 chars),
  puntuacion: Integer(1-5),
  estado: Choice(['pendiente', 'aprobada', 'rechazada']),
  usuario_baneado: Boolean,
  creado_en: DateTime,
  actualizado_en: DateTime
}
```

### Alerta
```python
{
  id: UUID,
  lugar: ForeignKey(Lugar),
  mensaje: Text,
  nivel: Choice(['informativo', 'precaucion', 'peligro']),
  fecha_inicio: DateTime,
  fecha_expiracion: DateTime,
  creado_por: ForeignKey(User),
  creado_en: DateTime
}
```

---

## 📝 Admin Panel

Acceso en: `http://localhost:8000/admin/`

**Usuario:** admin  
**Contraseña:** (La que configuraste al crear el superuser)

Desde aquí puedes:
- Gestionar lugares, imágenes, reseñas
- Aprobar/rechazar reseñas
- Crear y gestionar alertas
- Ver analítica de búsquedas

---

## 🛠️ Desarrollo

### Crear migraciones
```bash
python manage.py makemigrations
```

### Aplicar migraciones
```bash
python manage.py migrate
```

### Crear apps adicionales
```bash
python manage.py startapp nombre_app
```

### Shell interactivo de Django
```bash
python manage.py shell
```

---

## 📄 Dependencias

Ver `requirements.txt` para la lista completa:
- Django 6.0.5
- djangorestframework 3.14.0
- django-cors-headers 4.3.1
- Pillow (para manejo de imágenes)
- python-dateutil

---

## 📞 Soporte

Para problemas o preguntas, contacta al equipo de desarrollo.
