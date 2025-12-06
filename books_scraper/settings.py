"""
Configuraciones de Scrapy para el proyecto books_scraper

Por simplicidad, este archivo contiene solo configuraciones consideradas importantes o
comúnmente usadas. Puede encontrar más configuraciones consultando la documentación:

    https://docs.scrapy.org/en/latest/topics/settings.html
    https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
    https://docs.scrapy.org/en/latest/topics/spider-middleware.html
"""

BOT_NAME = "books_scraper"

SPIDER_MODULES   = ["books_scraper.spiders"]
NEWSPIDER_MODULE = "books_scraper.spiders"


# Scrapea responsablemente identificándote (y a tu sitio web) en el user-agent
USER_AGENT = "books_scraper (+https://github.com/yourusername/books_scraper)"

# Obedecer reglas de robots.txt
ROBOTSTXT_OBEY = True

# Configurar máximo de solicitudes concurrentes realizadas por Scrapy (default: 16)
CONCURRENT_REQUESTS = 1

# Configurar un retraso para solicitudes al mismo sitio web (default: 0)
# Ver https://docs.scrapy.org/en/latest/topics/settings.html#download-delay
# Ver también configuraciones de autothrottle y documentación
DOWNLOAD_DELAY = 2
# La configuración de retraso de descarga honrará solo uno de:
#CONCURRENT_REQUESTS_PER_DOMAIN = 16
#CONCURRENT_REQUESTS_PER_IP = 16

# Deshabilitar cookies (habilitado por defecto)
#COOKIES_ENABLED = False

# Deshabilitar Consola Telnet (habilitado por defecto)
#TELNETCONSOLE_ENABLED = False

# Sobreescribir los cabezales de solicitud por defecto:
DEFAULT_REQUEST_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "es-ES,es;q=0.9,en;q=0.8",
}

# Habilitar o deshabilitar middlewares de spider
# Ver https://docs.scrapy.org/en/latest/topics/spider-middleware.html
#SPIDER_MIDDLEWARES = {
#    "books_scraper.middlewares.BooksScraperSpiderMiddleware": 543,
#}

# Habilitar o deshabilitar middlewares de descarga
# Ver https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#DOWNLOADER_MIDDLEWARES = {
#    "books_scraper.middlewares.BooksScraperDownloaderMiddleware": 543,
#}

# Habilitar o deshabilitar extensiones
# Ver https://docs.scrapy.org/en/latest/topics/extensions.html
#EXTENSIONS = {
#    "scrapy.extensions.telnet.TelnetConsole": None,
#}

# Configurar pipelines de items
# Ver https://docs.scrapy.org/en/latest/topics/item-pipeline.html
ITEM_PIPELINES = {
    "books_scraper.pipelines.BooksPipeline": 300,
}

# Habilitar y configurar la extensión AutoThrottle (deshabilitada por defecto)
# Ver https://docs.scrapy.org/en/latest/topics/autothrottle.html
#AUTOTHROTTLE_ENABLED = True
# El retraso de descarga inicial
#AUTOTHROTTLE_START_DELAY = 5
# El retraso de descarga máximo a establecer en caso de altas latencias
#AUTOTHROTTLE_MAX_DELAY = 60
# El número promedio de solicitudes que Scrapy debería enviar en paralelo a
# cada servidor remoto
#AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
# Habilitar mostrar estadísticas de throttle para cada respuesta recibida:
#AUTOTHROTTLE_DEBUG = False

# Habilitar y configurar caché HTTP (deshabilitado por defecto)
# Ver https://docs.scrapy.org/en/latest/topics/downloader-middleware.html#httpcache-middleware-settings
#HTTPCACHE_ENABLED = True
#HTTPCACHE_EXPIRATION_SECS = 0
#HTTPCACHE_DIR = "httpcache"
#HTTPCACHE_IGNORE_HTTP_CODES = []
#HTTPCACHE_STORAGE = "scrapy.extensions.httpcache.FilesystemCacheStorage"

# Establecer configuraciones cuyo valor por defecto está obsoleto a un valor a prueba de futuro
REQUEST_FINGERPRINTER_IMPLEMENTATION = "2.7"
TWISTED_REACTOR      = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"
FEED_EXPORT_ENCODING = "utf-8"

# Configuración de Logging
LOG_LEVEL      = "INFO"
LOG_FILE       = "logs/books_scraper.log"
LOG_FORMAT     = "%(asctime)s [%(name)s] %(levelname)s: %(message)s"
LOG_DATEFORMAT = "%Y-%m-%d %H:%M:%S"

# Configuración de Base de Datos
DATABASE_PATH = "books.db"
