"""
Spider para scrapear información de libros de books.toscrape.com
"""

import scrapy
from datetime import datetime
from books_scraper.items import BookItem
import logging


class BooksSpider(scrapy.Spider):
    """
    Spider para scrapear información de libros de books.toscrape.com
    Extrae datos de las primeras 3 páginas solamente
    """
    name            = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls      = ["https://books.toscrape.com/catalogue/page-1.html"]

    # Limitar a las primeras 3 páginas
    max_pages    = 3
    current_page = 1

    def __init__(self, *args, **kwargs):
        super(BooksSpider, self).__init__(*args, **kwargs)
        self.logger.info(f"Iniciando spider {self.name} - se scraparán {self.max_pages} páginas")

    def parse(self, response):
        """
        Procesa la página del catálogo y extrae enlaces de libros

        Args:
            response: Objeto de respuesta Scrapy

        Yields:
            Request: Solicitud a página de detalle de libro
            Request: Solicitud a siguiente página del catálogo (si está dentro del límite)
        """
        try:
            # Extraer todos los enlaces de libros de la página actual
            book_links = response.css('article.product_pod h3 a::attr(href)').getall()

            self.logger.info(f"Se encontraron {len(book_links)} libros en la página {self.current_page}")

            # Seguir cada enlace de libro para obtener información detallada
            for link in book_links:
                # Convertir URL relativa a absoluta
                book_url = response.urljoin(link)
                yield scrapy.Request(
                    book_url,
                    callback=self.parse_book,
                    errback=self.handle_error
                )

            # Verificar si debemos continuar a la siguiente página
            if self.current_page < self.max_pages:
                next_page = response.css('li.next a::attr(href)').get()
                if next_page:
                    self.current_page += 1
                    next_page_url = response.urljoin(next_page)
                    self.logger.info(f"Moviendo a la página {self.current_page}: {next_page_url}")
                    yield scrapy.Request(
                        next_page_url,
                        callback=self.parse,
                        errback=self.handle_error
                    )
                else:
                    self.logger.warning("No se encontró enlace a la siguiente página")
            else:
                self.logger.info(f"Se alcanzó el límite máximo de páginas ({self.max_pages})")

        except Exception as e:
            self.logger.error(f"Error procesando página del catálogo: {e}")

    def parse_book(self, response):
        """
        Procesa página de libro individual y extrae todos los detalles

        Args:
            response: Objeto de respuesta Scrapy

        Yields:
            BookItem: Item de libro scrapeado
        """
        try:
            item = BookItem()

            # Extraer información básica
            item['titulo'] = response.css('div.product_main h1::text').get()

            # Extraer precio (remover símbolo de moneda)
            price_text = response.css('p.price_color::text').get()
            if price_text:
                item['precio'] = float(price_text.replace('£', '').strip())

            # Extraer disponibilidad
            availability_text      = response.css('p.availability::text').getall()
            item['disponibilidad'] = ' '.join([text.strip() for text in availability_text if text.strip()])

            # Extraer calificación (convertir texto a número)
            rating_class = response.css('p.star-rating::attr(class)').get()
            rating_map = {
                'One': 1,
                'Two': 2,
                'Three': 3,
                'Four': 4,
                'Five': 5
            }
            if rating_class:
                rating_text    = rating_class.replace('star-rating', '').strip()
                item['rating'] = rating_map.get(rating_text, 0)

            # Extraer URL de imagen
            image_url = response.css('div.item.active img::attr(src)').get()
            if image_url:
                item['url_imagen'] = response.urljoin(image_url)

            # Extraer descripción
            description         = response.css('article.product_page > p::text').get()
            item['descripcion'] = description.strip() if description else None

            # Extraer información del producto de la tabla
            product_info = {}
            rows         = response.css('table.table.table-striped tr')
            for row in rows:
                key   = row.css('th::text').get()
                value = row.css('td::text').get()
                if key and value:
                    product_info[key.strip()] = value.strip()

            item['upc'] = product_info.get('UPC', None)

            # Extraer categoría (breadcrumb)
            breadcrumbs = response.css('ul.breadcrumb li a::text').getall()
            if len(breadcrumbs) >= 3:
                item['categoria'] = breadcrumbs[2].strip()

            # Agregar timestamp de extracción
            item['fecha_extraccion'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            self.logger.info(f"Libro scrapeado exitosamente: {item['titulo']}")

            yield item

        except Exception as e:
            self.logger.error(f"Error procesando página de libro {response.url}: {e}")

    def handle_error(self, failure):
        """
        Manejar errores de solicitud

        Args:
            failure: Objeto Failure de Twisted
        """
        self.logger.error(f"Solicitud fallida: {failure.request.url}")
        self.logger.error(f"Error: {failure.value}")
