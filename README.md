# 📚 Web Scraping Libros - Scrapy

Proyecto completo de web scraping en Python para extraer información de libros desde [books.toscrape.com](https://books.toscrape.com) utilizando Scrapy.

## 🎯 Características

- ✅ Extracción de información de las **primeras 3 páginas** del catálogo
- ✅ Almacenamiento en base de datos **SQLite**
- ✅ **Detección de duplicados** basada en UPC
- ✅ **Rate limiting** con delays entre requests (2 segundos)
- ✅ **Logging completo** (info, warnings, errores)
- ✅ **Manejo robusto de errores**
- ✅ Código modular y bien documentado

## 📋 Requisitos Técnicos

- Python 3.10 o superior
- Scrapy 2.11.0 o superior

## 📦 Instalación

### 1. Clonar o descargar el proyecto

```bash
git clone https://github.com/tenshi98/WebScrapingLibros-Scrapy.git
cd WebScrapingLibros-Scrapy
```

### 2. Crear entorno virtual (recomendado)

```bash
python3 -m venv venv
source venv/bin/activate  # En Linux/Mac
# o
venv\Scripts\activate  # En Windows
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

## ⚙️ Configuración

El proyecto viene preconfigurado con las siguientes opciones en `books_scraper/settings.py`:

| Configuración | Valor | Descripción |
|--------------|-------|-------------|
| `DOWNLOAD_DELAY` | 2 segundos | Tiempo de espera entre requests |
| `CONCURRENT_REQUESTS` | 1 | Número de requests concurrentes |
| `ROBOTSTXT_OBEY` | True | Respeta robots.txt |
| `LOG_LEVEL` | INFO | Nivel de logging |
| `LOG_FILE` | logs/books_scraper.log | Archivo de logs |
| `DATABASE_PATH` | books.db | Ruta de la base de datos SQLite |

### Modificar configuraciones

Edita el archivo `books_scraper/settings.py` para ajustar:

```python
# Cambiar delay entre requests
DOWNLOAD_DELAY = 3  # 3 segundos

# Cambiar ruta de la base de datos
DATABASE_PATH = "mi_base_datos.db"

# Cambiar nivel de logging
LOG_LEVEL = "DEBUG"  # DEBUG, INFO, WARNING, ERROR
```

## 🚀 Ejecución

### Ejecutar el spider

```bash
scrapy crawl books
```

### Ejecutar con output adicional

```bash
# Ver más detalles en consola
scrapy crawl books -L DEBUG

# Exportar a JSON (además de SQLite)
scrapy crawl books -o output.json

# Exportar a CSV
scrapy crawl books -o output.csv
```

## 💾 Esquema de Base de Datos

La base de datos SQLite se crea automáticamente con el siguiente esquema:

```sql
CREATE TABLE libros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    precio DECIMAL(10,2),
    disponibilidad TEXT,
    rating INTEGER,
    url_imagen TEXT,
    descripcion TEXT,
    upc TEXT,
    categoria TEXT,
    fecha_extraccion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Consultar la base de datos

```bash
# Abrir SQLite
sqlite3 books.db

# Consultas de ejemplo
SELECT COUNT(*) FROM libros;
SELECT titulo, precio, rating FROM libros ORDER BY rating DESC LIMIT 10;
SELECT categoria, COUNT(*) as total FROM libros GROUP BY categoria;
```

## 📁 Estructura del Proyecto

```
WebScrapingLibros-Scrapy/
├── books_scraper/              # Paquete principal de Scrapy
│   ├── __init__.py
│   ├── items.py               # Definición de items (BookItem)
│   ├── middlewares.py         # Middlewares personalizados
│   ├── pipelines.py           # Pipeline de procesamiento y almacenamiento
│   ├── settings.py            # Configuración de Scrapy
│   └── spiders/
│       ├── __init__.py
│       └── books_spider.py    # Spider principal
├── database/                   # Módulo de base de datos
│   ├── __init__.py
│   └── db_handler.py          # Manejador de SQLite
├── logs/                       # Directorio de logs (se crea automáticamente)
│   └── books_scraper.log      # Archivo de logs
├── scrapy.cfg                 # Configuración del proyecto Scrapy
├── requirements.txt           # Dependencias del proyecto
├── books.db                   # Base de datos SQLite (se crea al ejecutar)
└── README.md                  # Este archivo
```

## 📚 Módulos y Componentes

### 🕷️ `books_spider.py` - Spider Principal

**Responsabilidad**: Navegar por el sitio web y extraer información de libros.

**Características**:
- Limita la extracción a las primeras 3 páginas
- Extrae información básica del catálogo
- Sigue enlaces a páginas de detalle de cada libro
- Extrae información completa (descripción, UPC, categoría)
- Manejo de errores con `errback`

**Datos extraídos**:
- Título, precio, disponibilidad, rating
- URL de imagen, descripción, UPC, categoría
- Fecha y hora de extracción

### 📦 `items.py` - Definición de Items

Define la estructura de datos `BookItem` con todos los campos necesarios para almacenar información de libros.

### 🔄 `pipelines.py` - Pipeline de Procesamiento

**Responsabilidad**: Procesar y almacenar los items extraídos.

**Funcionalidades**:
- Validación de items
- Detección de duplicados por UPC
- Almacenamiento en SQLite
- Estadísticas de procesamiento
- Logging detallado

### 💾 `db_handler.py` - Manejador de Base de Datos

**Responsabilidad**: Gestionar todas las operaciones con SQLite.

**Funcionalidades**:
- Creación automática de tabla
- Context manager para conexiones seguras
- Detección de duplicados
- Inserción de registros
- Estadísticas de base de datos
- Manejo robusto de errores

### ⚙️ `settings.py` - Configuración

Contiene toda la configuración de Scrapy incluyendo:
- Rate limiting y delays
- Configuración de logging
- Activación de pipelines
- User agent y headers
- Ruta de base de datos

## 📊 Ejemplos de Uso

### Ejemplo 1: Ejecución básica

```bash
scrapy crawl books
```

**Salida esperada**:
```
[INFO] Iniciando el rastreador de libros: se rastrearán 3 páginas
[INFO] Se encontraron 20 libros en la página 1
[INFO] Libro rastreado correctamente: Una luz en el ático
[INFO] Libro guardado: Una luz en el ático (ID: 1)
...
[INFO] Estadísticas del proceso:
[INFO] - Artículos procesados: 60
[INFO] - Artículos guardados: 60
[INFO] - Duplicados omitidos: 0
[INFO] - Errores: 0
```

### Ejemplo 2: Verificar datos en SQLite

```bash
sqlite3 books.db "SELECT titulo, precio, rating FROM libros LIMIT 5;"
```

**Salida**:
```
A Light in the Attic|51.77|3
Tipping the Velvet|53.74|1
Soumission|50.10|1
Sharp Objects|47.82|4
Sapiens: A Brief History of Humankind|54.23|5
```

### Ejemplo 3: Ejecutar nuevamente (detecta duplicados)

```bash
scrapy crawl books
```

**Salida esperada**:
```
[INFO] Omitiendo libro duplicado: Una luz en el ático (UPC: a897fe39b1053632)
[INFO] Estadísticas del proceso:
[INFO] - Artículos procesados: 60
[INFO] - Artículos guardados: 0
[INFO] - Duplicados omitidos: 60
```

## 🔍 Logging

El proyecto genera logs en dos ubicaciones:

1. **Archivo**: `logs/books_scraper.log`
2. **Consola**: Salida estándar durante la ejecución

### Niveles de log:
- **INFO**: Información general de progreso
- **WARNING**: Advertencias (ej: duplicados, campos faltantes)
- **ERROR**: Errores durante la extracción o almacenamiento

### Ver logs en tiempo real:

```bash
# En otra terminal mientras se ejecuta el spider
tail -f logs/books_scraper.log
```

## 🛡️ Buenas Prácticas Implementadas

### ✅ Manejo de Errores
- Try-catch en todas las operaciones críticas
- Callbacks de error (`errback`) en requests
- Logging detallado de errores
- Rollback automático en transacciones de BD

### ✅ Rate Limiting
- Delay de 2 segundos entre requests
- Solo 1 request concurrente
- Respeto a robots.txt

### ✅ Modularización
- Separación clara de responsabilidades
- Código reutilizable
- Fácil mantenimiento y extensión

### ✅ Prevención de Duplicados
- Verificación por UPC antes de insertar
- Logging de duplicados detectados
- Estadísticas de duplicados

### ✅ Documentación
- Docstrings en todas las clases y métodos
- Comentarios explicativos
- README completo
- Type hints en funciones críticas

## 🐛 Solución de Problemas

### Error: "No module named 'scrapy'"

```bash
pip install scrapy
```

### Error: "Permission denied" al crear logs/

```bash
mkdir -p logs
chmod 755 logs
```

### La base de datos no se crea

Verifica que tienes permisos de escritura en el directorio:

```bash
ls -la books.db
# Si no existe, el spider la creará automáticamente
```

### No se extraen datos

1. Verifica tu conexión a internet
2. Comprueba que el sitio esté disponible: https://books.toscrape.com
3. Revisa los logs en `logs/books_scraper.log`

## 📝 Notas Adicionales

- El proyecto está configurado para extraer **solo las primeras 3 páginas** del catálogo
- Cada página contiene aproximadamente 20 libros
- Total esperado: ~60 libros por ejecución completa
- El tiempo de ejecución aproximado es de 4-5 minutos (debido al delay de 2 segundos)

