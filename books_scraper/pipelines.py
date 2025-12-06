"""
Defina sus pipelines de items aquí

No olvide agregar su pipeline a la configuración ITEM_PIPELINES
Ver: https://docs.scrapy.org/en/latest/topics/item-pipeline.html
"""

import logging
from datetime import datetime
from books_scraper.items import BookItem
from database.db_handler import DatabaseHandler


class BooksPipeline:
    """
    Pipeline para procesar y almacenar items de libros scrapeados
    """

    def __init__(self, db_path):
        """
        Inicializa el pipeline

        Args:
            db_path: Ruta a la base de datos SQLite
        """
        self.db_path = db_path
        self.db_handler = None
        self.logger = logging.getLogger(__name__)
        self.stats = {
            'processed': 0,
            'saved': 0,
            'duplicates': 0,
            'errors': 0
        }

    @classmethod
    def from_crawler(cls, crawler):
        """
        Método de fábrica para crear pipeline desde el crawler

        Args:
            crawler: Objeto crawler de Scrapy

        Returns:
            BooksPipeline: Instancia del Pipeline
        """
        db_path = crawler.settings.get('DATABASE_PATH', 'books.db')
        return cls(db_path)

    def open_spider(self, spider):
        """
        Llamado cuando el spider se abre

        Args:
            spider: Instancia del Spider
        """
        self.logger.info(f"Abriendo pipeline para el spider: {spider.name}")
        try:
            self.db_handler = DatabaseHandler(self.db_path)
            self.logger.info(f"Base de datos inicializada en: {self.db_path}")
        except Exception as e:
            self.logger.error(f"Error inicializando base de datos: {e}")
            raise

    def close_spider(self, spider):
        """
        Llamado cuando el spider se cierra

        Args:
            spider: Instancia del Spider
        """
        self.logger.info(f"Cerrando pipeline para el spider: {spider.name}")
        self.logger.info("Estadísticas del pipeline:")
        self.logger.info(f"  - Items procesados: {self.stats['processed']}")
        self.logger.info(f"  - Items guardados: {self.stats['saved']}")
        self.logger.info(f"  - Duplicados omitidos: {self.stats['duplicates']}")
        self.logger.info(f"  - Errores: {self.stats['errors']}")

        # Obtener estadísticas de la base de datos
        if self.db_handler:
            total, unique = self.db_handler.get_stats()
            self.logger.info("Estadísticas de la base de datos:")
            self.logger.info(f"  - Total de libros en base de datos: {total}")
            self.logger.info(f"  - UPCs únicos: {unique}")

    def process_item(self, item, spider):
        """
        Procesa cada item scrapeado

        Args:
            item: Item scrapeado
            spider: Instancia del Spider

        Returns:
            BookItem: Item procesado
        """
        self.stats['processed'] += 1

        try:
            # Validar item
            if not isinstance(item, BookItem):
                self.logger.warning(f"Tipo de item inválido: {type(item)}")
                self.stats['errors'] += 1
                return item

            # Verificar campos requeridos
            if not item.get('titulo'):
                self.logger.warning("Item falto de campo requerido 'titulo'")
                self.stats['errors'] += 1
                return item

            # Verificar duplicados usando UPC
            upc = item.get('upc')
            if upc and self.db_handler.check_duplicate(upc):
                self.logger.info(f"Omitiendo libro duplicado: {item['titulo']} (UPC: {upc})")
                self.stats['duplicates'] += 1
                return item

            # Preparar datos para base de datos
            book_data = {
                'titulo': item.get('titulo'),
                'precio': item.get('precio'),
                'disponibilidad': item.get('disponibilidad'),
                'rating': item.get('rating'),
                'url_imagen': item.get('url_imagen'),
                'descripcion': item.get('descripcion'),
                'upc': item.get('upc'),
                'categoria': item.get('categoria'),
                'fecha_extraccion': item.get('fecha_extraccion')
            }

            # Insertar en base de datos
            book_id = self.db_handler.insert_book(book_data)

            if book_id:
                self.stats['saved'] += 1
                self.logger.info(f"Libro guardado: {item['titulo']} (ID: {book_id})")
            else:
                self.stats['errors'] += 1
                self.logger.error(f"Fallo al guardar libro: {item['titulo']}")

            return item

        except Exception as e:
            self.stats['errors'] += 1
            self.logger.error(f"Error procesando item: {e}")
            return item
