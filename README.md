# API de Productos - Flask + MySQL

Aplicación Flask con CRUD completo para gestionar productos. Utiliza MySQL como base de datos y proporciona documentación automática con Swagger/OpenAPI.

## Características

- ✅ CRUD completo de productos (Crear, Leer, Actualizar, Eliminar)
- ✅ Base de datos MySQL con SQLAlchemy ORM
- ✅ Documentación automática con Swagger/OpenAPI 3.0
- ✅ Validación robusta de datos
- ✅ Manejo de errores integral
- ✅ API RESTful bien diseñada
- ✅ Historial automático de creación y actualización
- ✅ Virtual environment preconfigurado

## Requisitos

- Python 3.8 o superior
- MySQL 5.7 o superior
- pip (gestor de paquetes de Python)

## Instalación Rápida

### 1. Crear el virtual environment

```bash
python -m venv .venv
```

### 2. Activar el virtual environment

**Windows (PowerShell):**
```powershell
.\.venv\bin\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
.venv\bin\Activate.bat
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Crear la base de datos

```sql
CREATE DATABASE sem07_db;
```

### 5. Configurar variables de entorno

Edita el archivo `.env`:
```env
DB_USER=root
DB_PASSWORD=tu_contraseña
DB_HOST=localhost
DB_PORT=3306
DB_NAME=sem07_db
FLASK_ENV=development
FLASK_DEBUG=True
```

### 6. Ejecutar la aplicación

**Directamente:**
```bash
python app.py
```

**Con script Windows:**
```bash
start.bat
```

**Con script Linux/macOS:**
```bash
bash start.sh
```

## Acceso a la Aplicación

| Recurso | URL |
|---------|-----|
| API Base | http://localhost:5000 |
| Swagger UI | http://localhost:5000/docs |
| HTML Docs | http://localhost:5000/test_api.html |
| Health Check | http://localhost:5000/health |

## Estructura del Proyecto

```
backend/
├── .venv/              # Virtual environment
├── app.py              # Aplicación principal
├── config.py           # Configuración
├── models.py           # Modelos ORM
├── swagger.json        # Documentación OpenAPI
├── requirements.txt    # Dependencias
├── .env                # Variables de entorno
├── .gitignore          # Archivos ignorados
├── start.bat           # Script Windows
├── start.sh            # Script Linux/macOS
├── test_api.html       # Documentación HTML
└── README.md           # Este archivo
```

## Dependencias

```
Flask==3.0.0                 # Framework web
Flask-SQLAlchemy==3.1.1      # ORM
PyMySQL==1.1.0               # Driver MySQL
python-dotenv==1.0.0         # Variables de entorno
```

## API Endpoints

### Base URL
```
http://localhost:5000/api/productos
```

### GET /api/productos/
Obtiene todos los productos

**Ejemplo:**
```bash
curl http://localhost:5000/api/productos/
```

### GET /api/productos/{id}
Obtiene un producto por ID

**Ejemplo:**
```bash
curl http://localhost:5000/api/productos/1
```

### POST /api/productos/
Crea un nuevo producto

**Ejemplo:**
```bash
curl -X POST http://localhost:5000/api/productos/ \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Laptop",
    "descripcion": "Laptop de alto rendimiento",
    "precio": 999.99,
    "stock": 10
  }'
```

### PUT /api/productos/{id}
Actualiza un producto

**Ejemplo:**
```bash
curl -X PUT http://localhost:5000/api/productos/1 \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Laptop Pro",
    "precio": 1299.99,
    "stock": 8
  }'
```

### DELETE /api/productos/{id}
Elimina un producto

**Ejemplo:**
```bash
curl -X DELETE http://localhost:5000/api/productos/1
```

### GET /health
Verifica el estado de la API

**Ejemplo:**
```bash
curl http://localhost:5000/health
```

## Modelo de Datos

| Campo | Tipo | Restricciones | Descripción |
|-------|------|---|-------------|
| id | INTEGER | PK, AUTO_INCREMENT | ID único |
| nombre | VARCHAR(100) | NOT NULL, UNIQUE | Nombre del producto |
| descripcion | TEXT | NULLABLE | Descripción |
| precio | FLOAT | NOT NULL | Precio del producto |
| stock | INTEGER | NOT NULL, DEFAULT 0 | Cantidad en stock |
| fecha_creacion | DATETIME | DEFAULT NOW | Fecha de creación |
| fecha_actualizacion | DATETIME | DEFAULT NOW ON UPDATE | Última actualización |

## Validaciones

- ✓ El nombre es obligatorio y único
- ✓ El precio debe ser un número positivo (≥ 0)
- ✓ El stock debe ser un número entero no negativo (≥ 0)
- ✓ La descripción es opcional
- ✓ Todos los datos son validados antes de guardarse

## Códigos de Estado HTTP

| Código | Descripción |
|--------|-------------|
| 200 | OK - Operación exitosa |
| 201 | Created - Recurso creado |
| 400 | Bad Request - Datos inválidos |
| 404 | Not Found - Recurso no encontrado |
| 409 | Conflict - Nombre duplicado |
| 500 | Internal Server Error - Error del servidor |

## Manejo de Errores

Todos los errores retornan JSON:
```json
{
    "error": "Descripción del error"
}
```

## Solución de Problemas

### Error: "No module named 'flask'"
```bash
pip install -r requirements.txt
```

### Error: "Can't connect to MySQL"
1. Verifica que MySQL está ejecutándose
2. Revisa las credenciales en `.env`
3. Crea la base de datos: `CREATE DATABASE productos_db;`

### Error: "Port 5000 already in use"
Cambia el puerto en la última línea de `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

## Tecnologías

- **Backend:** Flask 3.0.0
- **ORM:** SQLAlchemy 2.0
- **BD:** MySQL 5.7+
- **API Docs:** Swagger/OpenAPI 3.0
- **Python:** 3.8+

## Notas de Seguridad

- 🔒 No versionar el archivo `.env`
- 🔒 Usar HTTPS en producción
- 🔒 Implementar autenticación (JWT, OAuth)
- 🔒 Validar todas las entradas de usuario
- 🔒 Usar variables de entorno del servidor en producción

## Licencia

MIT

## Autor

Creado como proyecto de ICC - Semestre 2026-1
