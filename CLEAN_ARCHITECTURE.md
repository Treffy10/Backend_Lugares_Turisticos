# Clean Architecture - Documentación

Este proyecto ha sido refactorizado siguiendo los principios de **Clean Architecture** (Robert C. Martin), logrando un código desacoplado, testeable y mantenible.

## 🏗️ Estructura de Capas

### 1. Domain (src/domain/)
**Responsabilidad**: Lógica de negocio pura, independiente de frameworks

- **entities/**: Entidades de dominio (Lugar, Resena, Alerta, etc.)
  - Sin dependencias externas
  - Contienen validaciones de negocio
  - Son la representación pura de los conceptos del negocio

- **repositories/**: Interfaces de repositorios (contratos)
  - Definen cómo se debe acceder a los datos
  - SIN implementación concreta
  - Permiten intercambiar implementaciones

- **use_cases/**: Casos de uso (lógica de aplicación)
  - Cada caso de uso = una acción específica del negocio
  - Usan repositorios inyectados
  - Desacoplados de framework

### 2. Application (src/application/)
**Responsabilidad**: Orquestación de la lógica de aplicación

- **dto/**: Data Transfer Objects
  - Objetos para transferencia de datos entre capas
  - Validación de entrada/salida
  - Serialización agnóstica

- **services/**: Servicios de aplicación
  - Coordinan múltiples casos de uso
  - Orquestan la lógica de aplicación
  - Inyectan dependencias en casos de uso

### 3. Infrastructure (src/infrastructure/)
**Responsabilidad**: Implementaciones concretas

- **persistence/**: Implementaciones de repositorios
  - `adapters.py`: Mapea modelos Django ↔ entidades de dominio
  - `django_*_repository.py`: Implementan interfaces con Django ORM
  - Pueden ser reemplazadas sin afectar el dominio

- **config/**: Configuración
  - `container.py`: Inyección de dependencias
  - Factory pattern para instanciar servicios

### 4. Presentation (src/presentation/)
**Responsabilidad**: Interfaz HTTP (Controllers/ViewSets)

- **controllers/**: Controladores limpios
  - Manejan requests HTTP
  - Delegan a servicios (NO a repositorios directamente)
  - Desacoplados de la lógica de negocio

## 📊 Flujo de Datos

```
HTTP Request
    ↓
Presentation (Controller)
    ↓
Application (Service)
    ↓
Domain (Use Case)
    ↓
Infrastructure (Repository)
    ↓
Database
```

## 🔌 Cómo Usar la Nueva Arquitectura

### Ejemplo: Crear un lugar

```python
from src.infrastructure.config.container import get_container

# Obtener el servicio
container = get_container()
lugar_service = container.get_lugar_service()

# Crear una entidad de dominio
from src.domain.entities import Lugar
from uuid import uuid4
from datetime import datetime

lugar = Lugar(
    id=uuid4(),
    nombre="Playa Paraíso",
    descripcion="Una hermosa playa",
    categoria="playa",
    latitud=-12.345,
    longitud=-45.678,
    zona="Lima",
    horario_apertura="08:00",
    horario_cierre="18:00",
    precio_entrada=10.0,
    activo=True,
    creado_en=datetime.now(),
    actualizado_en=datetime.now()
)

# Usar el caso de uso (a través del servicio)
lugar_creado = lugar_service.crear_lugar.execute(lugar)
```

### Ejemplo: Buscar lugares

```python
container = get_container()
lugar_service = container.get_lugar_service()

# La búsqueda registra automáticamente en analítica
usuario_id = uuid4()  # O None si es anónimo
lugares, total = lugar_service.buscar_lugares.execute(
    termino="playa",
    usuario_id=usuario_id,
    pagina=1,
    items_por_pagina=12
)
```

## ✅ Ventajas de Clean Architecture

1. **Independencia de Framework**: Cambiar Django → fastapi → flask sin tocar la lógica
2. **Testabilidad**: Casos de uso sin dependencias externas = fácil mockear
3. **Mantenibilidad**: Código organizado por responsabilidad
4. **Escalabilidad**: Nuevas features sin afectar código existente
5. **Reutilización**: Servicios y casos de uso reutilizables

## 🚀 Migración Gradual

El código antiguo (`lugares/models.py`, `views.py`, `serializers.py`) **sigue funcionando**.

La nueva arquitectura puede coexistir en paralelo:
1. Nuevas features → usar Clean Architecture
2. Features antiguas → refactorizar gradualmente
3. Cuando todo está migrado → eliminar código antiguo

## 📝 Archivo de Inicialización

En `mysite/settings.py` o en el punto de entrada, inicializar el contenedor:

```python
from src.infrastructure.config.container import initialize_container
from lugares.models import Lugar, Resena, Alerta, Favorito, RegistroBusqueda

django_models = {
    'Lugar': Lugar,
    'Resena': Resena,
    'Alerta': Alerta,
    'Favorito': Favorito,
    'RegistroBusqueda': RegistroBusqueda,
}

initialize_container(django_models)
```

## 🧪 Testing

```python
# Test unitario de un caso de uso (sin necesidad de BD)

from src.domain.use_cases import CrearLugarUseCase
from src.domain.repositories import LugarRepository
from unittest.mock import Mock

# Mock del repositorio
mock_repo = Mock(spec=LugarRepository)
mock_repo.crear.return_value = lugar_entity

# Test del caso de uso
use_case = CrearLugarUseCase(mock_repo)
resultado = use_case.execute(lugar_entity)

assert resultado.nombre == "Playa Paraíso"
```

## 📚 Referencias

- Clean Architecture: Robert C. Martin
- Domain-Driven Design: Eric Evans
- Dependency Injection Patterns
- Repository Pattern
- Adapter Pattern

---

**Última actualización**: 02/06/2026
