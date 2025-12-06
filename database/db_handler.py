"""
Manejador de base de datos SQLite para almacenar información de libros
"""

import sqlite3
import logging
from typing import Optional, Tuple
from contextlib import contextmanager


class DatabaseHandler:
    """
    Maneja todas las operaciones de base de datos SQLite para el scraper de libros
    """

    def __init__(self, db_path: str = "books.db"):
        """
        Inicializa el manejador de base de datos

        Args:
            db_path: Ruta al archivo de base de datos SQLite
        """
        self.db_path = db_path
        self.logger = logging.getLogger(__name__)
        self._create_table()

    @contextmanager
    def _get_connection(self):
        """
        Gestor de contexto para conexiones a base de datos

        Yields:
            sqlite3.Connection: Conexión a base de datos
        """
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            yield conn
            conn.commit()
        except sqlite3.Error as e:
            if conn:
                conn.rollback()
            self.logger.error(f"Error de base de datos: {e}")
            raise
        finally:
            if conn:
                conn.close()

    def _create_table(self):
        """
        Crea la tabla libros si no existe
        """
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS libros (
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
        """

        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(create_table_sql)
                self.logger.info("Tabla de base de datos 'libros' creada o ya existe")
        except sqlite3.Error as e:
            self.logger.error(f"Error creando tabla: {e}")
            raise

    def check_duplicate(self, upc: str) -> bool:
        """
        Verifica si un libro con el código UPC dado ya existe en la base de datos

        Args:
            upc: Código Universal de Producto del libro

        Returns:
            bool: True si el libro existe, False en caso contrario
        """
        if not upc:
            return False

        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT COUNT(*) FROM libros WHERE upc = ?", (upc,))
                count = cursor.fetchone()[0]

                if count > 0:
                    self.logger.warning(f"Libro duplicado encontrado con UPC: {upc}")
                    return True
                return False
        except sqlite3.Error as e:
            self.logger.error(f"Error verificando duplicado: {e}")
            return False

    def insert_book(self, book_data: dict) -> Optional[int]:
        """
        Inserta un libro en la base de datos

        Args:
            book_data: Diccionario conteniendo información del libro

        Returns:
            int: ID del libro insertado, o None si la inserción falló
        """
        insert_sql = """
        INSERT INTO libros (
            titulo, precio, disponibilidad, rating, url_imagen,
            descripcion, upc, categoria, fecha_extraccion
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """

        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(insert_sql, (
                    book_data.get('titulo'),
                    book_data.get('precio'),
                    book_data.get('disponibilidad'),
                    book_data.get('rating'),
                    book_data.get('url_imagen'),
                    book_data.get('descripcion'),
                    book_data.get('upc'),
                    book_data.get('categoria'),
                    book_data.get('fecha_extraccion')
                ))
                book_id = cursor.lastrowid
                self.logger.info(f"Libro insertado exitosamente con ID: {book_id}")
                return book_id
        except sqlite3.Error as e:
            self.logger.error(f"Error insertando libro: {e}")
            return None

    def get_stats(self) -> Tuple[int, int]:
        """
        Obtiene estadísticas de la base de datos

        Returns:
            Tuple[int, int]: (total_books, unique_upcs)
        """
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT COUNT(*) FROM libros")
                total = cursor.fetchone()[0]

                cursor.execute("SELECT COUNT(DISTINCT upc) FROM libros WHERE upc IS NOT NULL")
                unique = cursor.fetchone()[0]

                return total, unique
        except sqlite3.Error as e:
            self.logger.error(f"Error obteniendo estadísticas: {e}")
            return 0, 0
