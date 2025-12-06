"""
Defina aquí los modelos para sus elementos scrapeados

Ver documentación en:
https://docs.scrapy.org/en/latest/topics/items.html
"""

import scrapy
from datetime import datetime


class BookItem(scrapy.Item):
    """
    Clase Item que representa un libro con todos sus atributos
    """
    # Información básica del libro
    titulo         = scrapy.Field()
    precio         = scrapy.Field()
    disponibilidad = scrapy.Field()
    rating         = scrapy.Field()
    url_imagen     = scrapy.Field()

    # Información detallada
    descripcion = scrapy.Field()
    upc         = scrapy.Field()
    categoria   = scrapy.Field()

    # Metadata
    fecha_extraccion = scrapy.Field()
