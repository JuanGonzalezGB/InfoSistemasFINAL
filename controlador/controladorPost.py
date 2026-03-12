"""
Módulo controlador para posts.

Este módulo contiene la clase PostController que maneja las operaciones CRUD
para posts en la aplicación, actuando como intermediario entre la vista y el modelo.
"""

# Importaciones necesarias
import datetime  # Para manejar fechas y horas
import logging  # Para logging de eventos
from modelo.post import Post  # Modelo de datos para posts
from modelo.postDAO import PostDAO  # DAO para operaciones en base de datos
from infraestructura.mongoConnect import MongoConnection  # Conexión a MongoDB

logger = logging.getLogger(__name__)  # Logger para este módulo

class PostController:
    """
    Controlador para manejar operaciones CRUD de posts.

    Esta clase actúa como intermediario entre la vista y el modelo,
    proporcionando métodos para crear, leer, actualizar y eliminar posts.
    Utiliza PostDAO para interactuar con la base de datos MongoDB.
    """

    def __init__(self):
        """
        Inicializa el controlador de posts.

        Obtiene la colección 'poems' de MongoDB y crea una instancia de PostDAO.
        Registra logs de depuración e información durante el proceso.
        Lanza una excepción si ocurre un error durante la inicialización.
        """
        logger.debug("Inicializando PostController...")
        try:
            collection = MongoConnection.get_collection("poems")
            self.dao = PostDAO(collection)
            logger.info("PostController inicializado correctamente.")
        except Exception:
            logger.exception("Error inicializando PostController")
            raise

    # ---------------- CREATE ----------------

    def crear_post(self, autor, texto, tags):
        """
        Crea un nuevo post.

        Parámetros:
        - autor (str): El autor del post.
        - texto (str): El contenido del post.
        - tags (list): Lista de etiquetas asociadas al post.

        Retorna:
        - tuple: (True, post_id) si se crea exitosamente, (False, error_message) si falla.
        """
        logger.debug(f"Creando post | Autor: {autor} | Tags: {tags}")
        try:
            # Crear una instancia del objeto Post con los datos proporcionados y la fecha actual
            post = Post(autor, texto, tags, datetime.datetime.utcnow())
            # Guardar el post en la base de datos usando el DAO
            post_id = self.dao.create(post)
            logger.info(f"Post creado correctamente con ID: {post_id}")
            return True, post_id
        except Exception as e:
            logger.exception("Error creando post")
            return False, str(e)

    # ---------------- READ ----------------

    def obtener_posts_paginados(self, page=1, limit=5):
        """
        Obtiene una lista paginada de posts.

        Parámetros:
        - page (int): Número de página (por defecto 1).
        - limit (int): Número de posts por página (por defecto 5).

        Retorna:
        - tuple: (True, posts, total) si exitoso, (False, error_message, 0) si falla.
        """
        try:
            # Obtener la lista de posts paginados desde el DAO
            posts = self.dao.find_paginated(page, limit)
            # Contar el total de posts en la base de datos
            total = self.dao.count()
            return True, posts, total
        except Exception as e:
            logger.exception("Error consultando posts")
            return False, str(e), 0

    # ---------------- UPDATE ----------------

    def actualizar_post(self, post_id, autor, texto, tags):
        """
        Actualiza un post existente.

        Parámetros:
        - post_id (str): ID del post a actualizar.
        - autor (str): Nuevo autor del post.
        - texto (str): Nuevo contenido del post.
        - tags (list): Nuevas etiquetas del post.

        Retorna:
        - tuple: (True, "Post actualizado") si exitoso, (False, message) si falla.
        """
        logger.debug(f"Actualizando post | ID: {post_id}")
        try:
            # Validar que autor y texto no estén vacíos
            if not autor or not texto:
                return False, "Autor y texto no pueden estar vacíos."

            # Preparar el diccionario con los campos a actualizar
            updated = self.dao.update_fields(
                post_id,
                {
                    "autor": autor,
                    "text": texto,
                    "tags": tags,
                    "date": datetime.datetime.utcnow()
                }
            )

            # Verificar si la actualización fue exitosa
            if updated:
                logger.info(f"Post actualizado correctamente | ID: {post_id}")
                return True, "Post actualizado"
            else:
                logger.warning(f"No se encontró post para actualizar | ID: {post_id}")
                return False, "No se encontró el post."

        except Exception as e:
            logger.exception("Error actualizando post")
            return False, str(e)

    # ---------------- DELETE ----------------

    def eliminar_post(self, post_id):
        """
        Elimina un post por su ID.

        Parámetros:
        - post_id (str): ID del post a eliminar.

        Retorna:
        - tuple: (True, "Post eliminado") si exitoso, (False, message) si falla.
        """
        logger.debug(f"Eliminando post | ID: {post_id}")
        try:
            # Intentar eliminar el post usando el DAO
            deleted = self.dao.delete(post_id)

            # Verificar si la eliminación fue exitosa
            if deleted:
                logger.info(f"Post eliminado correctamente | ID: {post_id}")
                return True, "Post eliminado"
            else:
                logger.warning(f"No se encontró post para eliminar | ID: {post_id}")
                return False, "No se encontró el post."

        except Exception as e:
            logger.exception("Error eliminando post")
            return False, str(e)