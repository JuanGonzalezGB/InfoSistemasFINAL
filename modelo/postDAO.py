"""
Módulo del DAO para posts.

Este módulo define la clase PostDAO, que proporciona métodos para realizar
operaciones CRUD en la colección de posts en MongoDB.
"""

from bson import ObjectId  # Importar ObjectId para manejar IDs de MongoDB

class PostDAO:
    """
    Clase DAO (Data Access Object) para posts.

    Esta clase encapsula las operaciones de base de datos para posts,
    proporcionando métodos para crear, leer, actualizar y eliminar posts
    en la colección de MongoDB.
    """

    def __init__(self, collection):
        """
        Inicializa el DAO con una colección de MongoDB.

        Parámetros:
        - collection: La colección de MongoDB donde se almacenan los posts.
        """
        # Asignar la colección de MongoDB
        self.collection = collection

    # CREATE
    def create(self, post):
        """
        Crea un nuevo post en la base de datos.

        Parámetros:
        - post (Post): Instancia del objeto Post a insertar.

        Retorna:
        - str: El ID del post insertado como cadena.
        """
        # Convertir el objeto post a un diccionario
        data = post.__dict__
        # Insertar el documento en la colección
        result = self.collection.insert_one(data)
        # Retornar el ID insertado como cadena
        return str(result.inserted_id)

    # READ ONE
    def find_by_id(self, post_id):
        """
        Encuentra un post por su ID.

        Parámetros:
        - post_id (str): ID del post a buscar.

        Retorna:
        - dict or None: El documento del post si se encuentra, None en caso contrario.
        """
        # Buscar el documento por ID
        return self.collection.find_one({"_id": ObjectId(post_id)})

    # READ ALL
    def find_all(self):
        """
        Encuentra todos los posts, ordenados por ID descendente.

        Retorna:
        - list: Lista de documentos de posts.
        """
        # Obtener todos los documentos ordenados por ID descendente
        return list(self.collection.find().sort("_id", -1))

    # READ PAGINATED
    def find_paginated(self, page=1, limit=5):
        """
        Encuentra posts de manera paginada, ordenados por ID descendente.

        Parámetros:
        - page (int): Número de página (por defecto 1).
        - limit (int): Número de posts por página (por defecto 5).

        Retorna:
        - list: Lista de documentos de posts para la página especificada.
        """
        # Calcular el número de documentos a saltar
        skip = (page - 1) * limit
        # Crear el cursor con orden descendente, skip y limit
        cursor = (
            self.collection
            .find()
            .sort("_id", -1)
            .skip(skip)
            .limit(limit)
        )
        # Convertir el cursor a lista
        return list(cursor)

    def update_fields(self, post_id, update_data: dict):
        """
        Actualiza campos específicos de un post.

        Parámetros:
        - post_id (str): ID del post a actualizar.
        - update_data (dict): Diccionario con los campos a actualizar.

        Retorna:
        - int: Número de documentos modificados (0 o 1).
        """
        try:
            # Intentar actualizar el documento con los campos especificados
            result = self.collection.update_one(
                {"_id": ObjectId(post_id)},
                {"$set": update_data}
            )
            # Retornar el número de documentos modificados
            return result.modified_count
        except Exception:
            # En caso de error, retornar 0
            return 0

    # DELETE
    def delete(self, post_id):
        """
        Elimina un post por su ID.

        Parámetros:
        - post_id (str): ID del post a eliminar.

        Retorna:
        - int: Número de documentos eliminados (0 o 1).
        """
        # Eliminar el documento por ID
        result = self.collection.delete_one({"_id": ObjectId(post_id)})
        # Retornar el número de documentos eliminados
        return result.deleted_count

    # COUNT
    def count(self):
        """
        Cuenta el total de posts en la colección.

        Retorna:
        - int: Número total de documentos en la colección.
        """
        # Contar todos los documentos en la colección
        return self.collection.count_documents({})