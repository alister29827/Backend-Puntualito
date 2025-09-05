# 🕐 Sistema de Control de Asistencia "Puntualito"

Sistema de gestión de asistencia laboral desarrollado con FastAPI, diseñado para el registro y seguimiento de horarios de entrada y salida de empleados.

## 📋 Tabla de Contenidos

- [Características](#-características)
- [Stack Tecnológico](#-stack-tecnológico)
- [Arquitectura del Proyecto](#-arquitectura-del-proyecto)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Instalación](#-instalación)
- [Uso](#-uso)
- [API Endpoints](#-api-endpoints)
- [Modelos de Datos](#-modelos-de-datos)
- [Configuración](#-configuración)
- [Desarrollo](#-desarrollo)

## ✨ Características

- ✅ **Registro de Asistencia**: Control de entradas y salidas
- ✅ **Gestión de Usuarios**: Sistema de autenticación
- ✅ **Cálculo Automático**: Horas trabajadas por día/semana/mes
- ✅ **Grupos de Trabajo**: Diferentes reglas para grupos de 25h y 48h semanales
- ✅ **Ajustes de Almuerzo**: Registro de tiempo de descanso
- ✅ **Reportes**: Generación de reportes diarios, semanales y mensuales
- ✅ **API RESTful**: Interfaz completa para integración frontend
- ✅ **Documentación Automática**: Swagger UI integrado

## 🛠 Stack Tecnológico

### Backend Core
- **FastAPI** - Framework web asíncrono basado en Starlette y Pydantic
  - Auto-generación de documentación OpenAPI/Swagger
  - Validación automática de tipos con Python Type Hints
  - Soporte nativo para async/await
  - Inyección de dependencias integrada
  
- **SQLAlchemy** - ORM (Object-Relational Mapping) potente y flexible
  - Core Engine para conexiones de base de datos
  - Declarative Base para definición de modelos
  - Session management para transacciones
  - Query Builder expresivo y type-safe
  
- **Pydantic** - Validación de datos usando Python type annotations
  - Serialización/deserialización automática
  - Validación de entrada y salida de datos
  - Generación automática de esquemas JSON
  
- **SQLite** - Base de datos relacional embebida
  - No requiere servidor separado
  - ACID compliant
  - Ideal para desarrollo y aplicaciones pequeñas/medianas
  
- **Uvicorn** - Servidor ASGI de alto rendimiento
  - Basado en uvloop (implementación rápida del event loop)
  - Soporte para WebSockets y HTTP/2
  - Hot reloading para desarrollo

### Herramientas de Desarrollo
- **Virtual Environment (venv)** - Aislamiento completo de dependencias
- **Type Hints** - Tipado estático para mejor IDE support y debugging
- **PyInstaller** - Compilación a ejecutables standalone

## 🏗 Arquitectura del Proyecto

El proyecto implementa una **Arquitectura en Capas (Layered Architecture)** con separación clara de responsabilidades siguiendo el patrón **MVC adaptado para APIs**:

```
┌─────────────────────────────────────────────────────────────┐
│                 🌐 API LAYER (Presentación)                 │
├─────────────────────────────────────────────────────────────┤
│ main.py                                                     │
│ ├── FastAPI app instance                                    │
│ ├── CORS middleware configuration                           │
│ ├── Dependency injection setup                              │
│ ├── Route handlers (@app.get, @app.post)                   │
│ ├── Request/Response models                                 │
│ └── Error handling (HTTPException)                         │
└─────────────────────────────────────────────────────────────┘
                            ↕️
┌─────────────────────────────────────────────────────────────┐
│            🔧 BUSINESS LOGIC LAYER (Lógica de Negocio)      │
├─────────────────────────────────────────────────────────────┤
│ crud.py                          │ schemas.py              │
│ ├── CRUD operations              │ ├── Pydantic models    │
│ ├── Business rules               │ ├── Data validation    │
│ ├── Data transformation          │ ├── Serialization      │
│ ├── User management              │ └── Type conversion    │
│ ├── Attendance calculations      │                        │
│ └── Report generation            │                        │
└─────────────────────────────────────────────────────────────┘
                            ↕️
┌─────────────────────────────────────────────────────────────┐
│              🗃️ DATA LAYER (Acceso a Datos)                │
├─────────────────────────────────────────────────────────────┤
│ models.py                        │ database.py            │
│ ├── SQLAlchemy Base              │ ├── Engine creation    │
│ ├── Table definitions            │ ├── SessionLocal       │
│ ├── Relationships (ForeignKey)   │ ├── Connection config  │
│ ├── Column constraints           │ └── Database init      │
│ └── Model methods                │                        │
└─────────────────────────────────────────────────────────────┘
                            ↕️
┌─────────────────────────────────────────────────────────────┐
│                    💾 DATABASE (SQLite)                     │
│ ├── users table                                            │
│ ├── attendances table                                      │
│ └── adjustments table                                      │
└─────────────────────────────────────────────────────────────┘
```

### Principios de Diseño Implementados

#### 🎯 **Separation of Concerns (SoC)**
- **Presentación**: `main.py` maneja HTTP requests/responses únicamente
- **Lógica**: `crud.py` contiene toda la lógica de negocio
- **Datos**: `models.py` define la estructura, `database.py` la configuración
- **Validación**: `schemas.py` centraliza reglas de validación

#### 🔄 **Dependency Injection (DI)**
```python
# FastAPI inyecta automáticamente la sesión de BD
def get_user_schedule(user_code: str, db: Session = Depends(get_db)):
    # db es inyectada automáticamente por FastAPI
```

#### 🌐 **RESTful API Design**
- **Recursos como sustantivos**: `/users`, `/attendance`
- **Verbos HTTP semánticamente correctos**: GET para consultar, POST para crear
- **Códigos de estado HTTP apropiados**: 200 (OK), 404 (Not Found), 401 (Unauthorized)
- **URLs jerárquicas**: `/attendance/status/{user_code}`

#### ⚠️ **Error Handling Strategy**
```python
# Manejo consistente de errores
if not user:
    raise HTTPException(status_code=404, detail="Usuario no encontrado")
```

#### 📊 **Single Responsibility Principle (SRP)**
- Cada función tiene una única responsabilidad
- Cada clase modela una entidad específica
- Cada archivo agrupa funcionalidades relacionadas

## 📁 Estructura del Proyecto

```
backend/
├── 📁 app/
│   ├── 📄 main.py              # 🌐 API endpoints y configuración
│   ├── 📄 models.py            # 🗃️ Modelos de base de datos
│   ├── 📄 schemas.py           # 📋 Esquemas Pydantic
│   ├── 📄 crud.py              # 🔧 Operaciones CRUD
│   ├── 📄 database.py          # 🔌 Configuración de BD
│   ├── 📄 requirements.txt     # 📦 Dependencias
│   └── 📄 puntualito.db       # 💾 Base de datos SQLite
├── 📁 virtual39/               # 🐍 Entorno virtual Python
├── 📄 main.exe                 # 📦 Ejecutable compilado
└── 📄 README.md               # 📖 Documentación
```

## 🚀 Instalación

### Prerrequisitos
- Python 3.9 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar el repositorio**
   ```bash
   git clone <repository-url>
   cd backend
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv virtual39
   ```

3. **Activar entorno virtual**
   ```bash
   # Windows
   virtual39\Scripts\activate
   
   # Linux/Mac
   source virtual39/bin/activate
   ```

4. **Instalar dependencias**
   ```bash
   pip install -r app/requirements.txt
   ```

5. **Navegar al directorio de la aplicación**
   ```bash
   cd app
   ```

## 🎯 Uso

### Ejecutar el Servidor

```bash
# Desde el directorio app/
python main.py
```

El servidor estará disponible en: `http://localhost:8000`

### Documentación de la API

FastAPI genera documentación automática accesible en:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🔌 API Endpoints

### Autenticación
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/login/` | Autenticación de usuarios |

### Gestión de Asistencia
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/attendance/` | Registrar entrada/salida |
| `GET` | `/attendance/status/{user_code}` | Verificar último estado |
| `GET` | `/horario/{user_code}` | Consultar historial completo |

### Gestión de Usuarios
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/trabajadores` | Lista de todos los empleados |
| `GET` | `/admin/notas` | Ver todas las notas de empleados |

### Ajustes y Reportes
| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/ajuste_almuerzo/` | Registrar ajustes de almuerzo |
| `GET` | `/reporte/diario` | Descargar reporte diario |
| `GET` | `/reporte/semanal` | Descargar reporte semanal |
| `GET` | `/reporte/mensual` | Descargar reporte mensual |

### Ejemplo de Requests

**Registro de Asistencia:**
```json
POST /attendance/
{
  "user_code": "10003",
  "timestamp": "2025-08-05T08:00:00",
  "ip": "192.168.1.100",
  "type": "entrada",
  "note": "Llegada puntual"
}
```

**Login:**
```json
POST /login/
{
  "username": "Alixter",
  "password": "Alixter29"
}
```

## 🗃️ Modelos de Datos

### Usuario (User)
```python
- id: Integer (PK)
- username: String (único)
- code: String (único)
- password: String
- full_name: String
```

### Asistencia (Attendance)
```python
- id: Integer (PK)
- user_id: Integer (FK)
- timestamp: DateTime
- type: String ('entrada' o 'salida')
- note: String (opcional)
```

### Ajuste (Adjustment)
```python
- id: Integer (PK)
- user_id: Integer (FK)
- fecha: String (YYYY-MM-DD)
- minutos: Integer
- motivo: String
```

## ⚙️ Configuración

### Usuarios Predefinidos

El sistema inicializa automáticamente con los siguientes usuarios:

| Usuario | Código | Contraseña | Grupo |
|---------|--------|------------|-------|
| Cielo | 10002 | Cielo01 | 25h |
| Alixter | 10003 | Alixter29 | 48h |
| Tania | 10004 | Tania17 | 48h |
| Carlos | 10005 | Carlos88 | 48h |
| Juan | 10006 | Juan64 | 48h |
| Jenny | 10007 | Jenny42 | 48h |
| Adrian | 10008 | Adrian93 | 48h |
| Wilder | 10009 | Wilder77 | 48h |
| Franklyn | 10010 | Franklyn58 | 25h |

### Reglas de Negocio

- **Grupo 25h**: Cielo y Franklyn (sin descuento de almuerzo)
- **Grupo 48h**: Resto de empleados (1 hora de descuento diario)

## 👨‍💻 Desarrollo

### Análisis Detallado de Cada Componente

#### 📄 **main.py** - Controlador Principal (API Layer)

**Responsabilidades:**
- Configuración de la aplicación FastAPI
- Definición de middleware (CORS)
- Registro de rutas y endpoints
- Manejo de requests HTTP
- Serialización de responses

**Componentes clave:**
```python
# 1. Inicialización de la aplicación
app = FastAPI()
database.init_db()  # Inicializa BD al startup

# 2. Configuración de CORS para frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # Permite requests desde cualquier origen
    allow_credentials=True,      # Permite cookies/auth headers
    allow_methods=["*"],         # Permite todos los métodos HTTP
    allow_headers=["*"],         # Permite todos los headers
)

# 3. Event handlers
@app.on_event("startup")
def create_test_users():         # Seed data al inicio
    # Crea usuarios de prueba automáticamente

# 4. Dependency injection
def get_db():                    # Factory para sesiones de BD
    db = database.SessionLocal()
    try:
        yield db                 # Yield permite cleanup automático
    finally:
        db.close()

# 5. Route handlers con validación automática
@app.post("/attendance/")
def register_attendance(
    request: AttendanceRequest,  # Pydantic valida automáticamente
    db: Session = Depends(get_db)  # FastAPI inyecta la sesión
):
```

**Patrones implementados:**
- **Factory Pattern**: `get_db()` crea sesiones de BD
- **Decorator Pattern**: `@app.get`, `@app.post` para routing
- **Dependency Injection**: Automática con `Depends()`

---

#### 📄 **models.py** - Modelos de Datos (Data Layer)

**Responsabilidades:**
- Definir estructura de tablas SQL
- Establecer relaciones entre entidades
- Configurar constraints y validaciones de BD
- Mapear objetos Python ↔ Registros SQL

**Estructura técnica:**
```python
# 1. Base declarativa (Metaclass pattern)
Base = declarative_base()  # Todas las clases heredan de aquí

# 2. Definición de modelos con SQLAlchemy
class User(Base):
    __tablename__ = 'users'    # Nombre de tabla en BD
    
    # Columnas con tipos y constraints
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    code = Column(String, unique=True, index=True, nullable=False)
    
    # Relaciones (Foreign Keys)
    attendances = relationship('Attendance', back_populates='user')
    #                         ↑                ↑
    #                    Clase destino    Campo en clase destino

# 3. Relaciones bidireccionales
class Attendance(Base):
    user_id = Column(Integer, ForeignKey('users.id'))  # FK reference
    user = relationship('User', back_populates='attendances')
```

**Características avanzadas:**
- **Lazy Loading**: Relaciones se cargan bajo demanda
- **Cascade Operations**: Cambios se propagan automáticamente
- **Index Optimization**: Campos frecuentemente consultados tienen índices

---

#### 📄 **schemas.py** - Validación y Serialización (Business Logic)

**Responsabilidades:**
- Validar datos de entrada (request validation)
- Serializar datos de salida (response formatting)
- Definir contratos de API
- Type checking en tiempo de ejecución

**Pydantic Models:**
```python
class AttendanceRequest(BaseModel):
    user_code: str                    # Campo requerido
    timestamp: datetime               # Auto-parsing de ISO strings
    ip: str                          # Validación de formato IP
    note: Optional[str] = None       # Campo opcional con default
    type: str                        # Enum constraint implícito
    
    class Config:
        # Configuraciones avanzadas
        from_attributes = True        # Permite conversión desde ORM
        json_encoders = {            # Custom JSON serialization
            datetime: lambda v: v.isoformat()
        }
```

**Ventajas de Pydantic:**
- **Auto-validation**: Tipos incorrectos lanzan errores automáticamente
- **JSON Schema**: Genera documentación OpenAPI automática
- **IDE Support**: Type hints mejoran autocompletado
- **Performance**: Validación compilada en C (cuando está disponible)

---

#### 📄 **crud.py** - Lógica de Negocio (Business Logic)

**Responsabilidades:**
- Implementar operaciones CRUD (Create, Read, Update, Delete)
- Encapsular lógica de negocio específica
- Abstraer complejidad de consultas SQL
- Manejar transacciones de BD

**Patrones implementados:**
```python
# 1. Repository Pattern
def get_user_by_code(db: Session, code: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.code == code).first()
    #      ↑            ↑              ↑                         ↑
    #   Session   Modelo SQLAlchemy  Filter clause        Execution

# 2. Transaction Management
def create_attendance(db: Session, user_id: int, attendance: schemas.AttendanceCreate):
    db_attendance = models.Attendance(...)  # Create instance
    db.add(db_attendance)                   # Add to session
    db.commit()                             # Commit transaction
    db.refresh(db_attendance)               # Refresh with BD data
    return db_attendance                    # Return updated object

# 3. Query Builder Pattern
def get_adjustments_by_user_and_date(db: Session, user_id: int, date: str):
    return db.query(models.Adjustment).filter(
        models.Adjustment.user_id == user_id,    # Multiple filters
        models.Adjustment.fecha == date
    ).all()  # Execute query
```

**Ventajas del patrón:**
- **Testability**: Lógica separada del framework web
- **Reusability**: Funciones reutilizables desde diferentes endpoints
- **Maintainability**: Cambios de BD centralizados

---

#### 📄 **database.py** - Configuración de Datos (Infrastructure)

**Responsabilidades:**
- Configurar conexión a base de datos
- Crear engine SQLAlchemy
- Configurar sesiones
- Inicializar esquema de BD

**Configuración técnica:**
```python
# 1. Database URL (SQLite en este caso)
SQLALCHEMY_DATABASE_URL = "sqlite:///./puntualito.db"
#                          ↑        ↑      ↑
#                      Protocol  Relative path  Filename

# 2. Engine creation con configuraciones específicas
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}  # SQLite specific
    # Otras opciones: pool_size, max_overflow, echo=True para debug
)

# 3. Session factory (Factory Pattern)
SessionLocal = sessionmaker(
    autocommit=False,    # Transacciones manuales para control
    autoflush=False,     # No auto-flush para mejor performance
    bind=engine          # Bind to specific engine
)

# 4. Schema initialization
def init_db():
    Base.metadata.create_all(bind=engine)  # DDL generation
    # Crea todas las tablas definidas en models.py
```

---

### Flujo de Datos Detallado

```python
# 1. REQUEST LLEGA AL SERVIDOR
📱 Cliente → 🌐 FastAPI

# 2. MIDDLEWARE PROCESSING
🔄 CORS Check → ✅ Request Validation (Pydantic)

# 3. DEPENDENCY INJECTION
🔌 get_db() → 📊 SessionLocal() → 💾 Database Connection

# 4. BUSINESS LOGIC
🔧 crud.get_user_by_code() → 🗃️ SQLAlchemy Query → 💾 SQL Execution

# 5. RESPONSE SERIALIZATION
📊 Database Result → 🔄 Pydantic Model → 📱 JSON Response
```

### Configuraciones Avanzadas

#### **Environment Management**
```python
# Para producción, usar variables de entorno:
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./puntualito.db")
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
```

#### **Logging Configuration**
```python
import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)
```

#### **Error Handling Middleware**
```python
@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError):
    return JSONResponse(
        status_code=400,
        content={"detail": f"Valor inválido: {str(exc)}"}
    )
```

### Flujo de Datos

```
📱 Cliente (Frontend)
    ↕️ HTTP/HTTPS Request
🌐 FastAPI (main.py)
    ↕️ Dependency Injection
🔧 CRUD Operations (crud.py)
    ↕️ SQLAlchemy ORM
💾 SQLite Database
```

### Comandos Útiles

```bash
# Activar entorno virtual
virtual39\Scripts\activate

# Ejecutar servidor de desarrollo con hot-reload
python main.py
# O alternativamente:
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Instalar nueva dependencia
pip install <package-name>
pip freeze > requirements.txt

# Generar ejecutable standalone
pyinstaller --onefile main.py

# Debug con logs detallados
uvicorn main:app --log-level debug

# Verificar instalación de dependencias
pip check

# Ejecutar con configuración específica
python main.py --host 127.0.0.1 --port 5000
```

## 🔧 Mejores Prácticas Implementadas

### 📊 **Database Best Practices**

#### **1. Connection Pooling & Session Management**
```python
# ✅ Correcto: Uso de context manager implícito
def get_db():
    db = database.SessionLocal()
    try:
        yield db    # Context manager automático
    finally:
        db.close()  # Cleanup garantizado

# ❌ Incorrecto: Sesiones no cerradas
def bad_example():
    db = database.SessionLocal()
    return db.query(models.User).all()  # ¡Session leak!
```

#### **2. Query Optimization**
```python
# ✅ Eager Loading para relaciones
user_with_attendances = db.query(models.User).options(
    joinedload(models.User.attendances)
).filter(models.User.code == user_code).first()

# ✅ Índices en campos frecuentemente consultados
code = Column(String, unique=True, index=True)  # Index para búsquedas rápidas
```

#### **3. Transaction Safety**
```python
# ✅ Manejo de excepciones en transacciones
try:
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
except IntegrityError:
    db.rollback()  # Rollback automático en error
    raise HTTPException(status_code=400, detail="Registro duplicado")
```

---

### 🌐 **API Design Best Practices**

#### **1. RESTful Resource Naming**
```python
# ✅ Buenos ejemplos:
GET    /trabajadores              # Lista de recursos
GET    /horario/{user_code}       # Recurso específico
POST   /attendance/               # Crear nuevo recurso
GET    /attendance/status/{code}  # Sub-recurso específico

# ❌ Malos ejemplos:
GET    /get_all_workers          # Verbo en URL
POST   /create_new_attendance    # Redundante
GET    /user-data-by-code        # Inconsistente
```

#### **2. HTTP Status Codes Semánticamente Correctos**
```python
# ✅ Códigos apropiados
return user_data                    # 200 OK (implicit)
raise HTTPException(404, "Not found")  # 404 para recursos no encontrados
raise HTTPException(401, "Unauthorized")  # 401 para auth fallida
raise HTTPException(400, "Bad request")   # 400 para datos inválidos
```

#### **3. Response Consistency**
```python
# ✅ Estructura consistente de respuestas
{
    "usuario": "Juan Carlos",
    "grupo": "48h",
    "horas_semana": 48,
    "total_horas_trabajadas": 45.5,
    "historial": [...]
}

# ✅ Error responses también consistentes
{
    "detail": "Usuario no encontrado",
    "error_code": "USER_NOT_FOUND",
    "timestamp": "2025-08-05T10:30:00Z"
}
```

---

### 🔒 **Security Best Practices**

#### **1. Input Validation con Pydantic**
```python
class AttendanceRequest(BaseModel):
    user_code: str = Field(..., min_length=5, max_length=10)  # Length validation
    timestamp: datetime                                        # Type validation
    ip: str = Field(..., regex=r'^(\d{1,3}\.){3}\d{1,3}$')   # IP format validation
    type: str = Field(..., regex=r'^(entrada|salida)$')       # Enum validation
    note: Optional[str] = Field(None, max_length=500)         # Optional with limits
```

#### **2. SQL Injection Prevention**
```python
# ✅ SQLAlchemy ORM previene automáticamente SQL injection
user = db.query(models.User).filter(models.User.code == user_code).first()

# ✅ Incluso con raw SQL, usar parámetros:
db.execute("SELECT * FROM users WHERE code = :code", {"code": user_code})
```

#### **3. CORS Configuration**
```python
# ✅ Para producción, especificar origins exactos:
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://mi-app.com"],  # Específicos
    allow_credentials=True,
    allow_methods=["GET", "POST"],      # Solo métodos necesarios
    allow_headers=["*"],
)
```

---

### 📈 **Performance Optimization**

#### **1. Database Query Optimization**
```python
# ✅ Paginación para grandes datasets
def get_attendances_paginated(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Attendance).offset(skip).limit(limit).all()

# ✅ Select específico en lugar de SELECT *
db.query(models.User.id, models.User.username).filter(...)
```

#### **2. Response Caching**
```python
from functools import lru_cache

@lru_cache(maxsize=128)
def get_user_config(user_code: str):
    # Cache para configuraciones que no cambian frecuentemente
    return {"grupo": "25h" if user_code in ["10002", "10010"] else "48h"}
```

#### **3. Async Support (para futuras mejoras)**
```python
# 🔄 Migración futura a async:
@app.get("/users")
async def get_users(db: AsyncSession = Depends(get_async_db)):
    result = await db.execute(select(models.User))
    return result.scalars().all()
```

---

### 🧪 **Testing Strategy (Recomendado para implementar)**

#### **1. Unit Tests Structure**
```python
# tests/test_crud.py
def test_get_user_by_code():
    # Arrange
    db = SessionLocal()
    user_data = {"username": "test", "code": "12345", ...}
    
    # Act
    user = crud.create_user(db, schemas.UserCreate(**user_data))
    found_user = crud.get_user_by_code(db, "12345")
    
    # Assert
    assert found_user.username == "test"
    assert found_user.code == "12345"
```

#### **2. Integration Tests**
```python
# tests/test_api.py
def test_register_attendance():
    response = client.post("/attendance/", json={
        "user_code": "10003",
        "timestamp": "2025-08-05T08:00:00",
        "ip": "192.168.1.1",
        "type": "entrada"
    })
    assert response.status_code == 200
    assert response.json()["type"] == "entrada"
```

---

### 📊 **Monitoring & Logging (Para implementar)**

#### **1. Structured Logging**
```python
import structlog

logger = structlog.get_logger()

@app.post("/attendance/")
def register_attendance(request: AttendanceRequest):
    logger.info(
        "attendance_registered",
        user_code=request.user_code,
        type=request.type,
        timestamp=request.timestamp,
        ip=request.ip
    )
```

#### **2. Health Checks**
```python
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow(),
        "version": "1.0.0",
        "database": "connected"  # Test DB connection
    }
```

## 🔄 Posibles Mejoras

### Seguridad
- [ ] Implementar autenticación JWT
- [ ] Hashear contraseñas con bcrypt
- [ ] Rate limiting para endpoints

### Funcionalidad
- [ ] Sistema de roles y permisos
- [ ] Notificaciones en tiempo real
- [ ] Dashboard de administración

### Infraestructura
- [ ] Migración a PostgreSQL
- [ ] Dockerización
- [ ] Tests unitarios y de integración
- [ ] CI/CD pipeline
- [ ] Logging estructurado
- [ ] Monitoreo y métricas

## 📄 Licencia

Este proyecto es privado y confidencial.

---

**Desarrollado con ❤️ usando FastAPI y Python**
