"""
Módulo de conexión a MongoDB.

Este módulo proporciona una clase para gestionar la conexión a la base de datos MongoDB
de manera singleton, asegurando una única instancia de cliente y base de datos.
"""

from pymongo import MongoClient  # Importar el cliente de MongoDB para conexiones

class MongoConnection:
    """
    Clase para manejar la conexión a MongoDB.

    Utiliza un patrón singleton para mantener una única instancia de cliente y base de datos,
    evitando múltiples conexiones innecesarias.
    """
    _client = None  # Variable de clase para el cliente MongoDB
    _db = None  # Variable de clase para la base de datos

    @classmethod
    def get_database(cls):
        """
        Obtiene la instancia de la base de datos.

        Si no existe, inicializa el cliente MongoDB y selecciona la base de datos 'infosistemas'.
        Utiliza autenticación con usuario 'admin' y contraseña 'ADMINPASS'.

        Retorna:
        - Database: Instancia de la base de datos MongoDB.
        """
        # Verificar si la base de datos ya está inicializada
        if cls._db is None:
            # Definir la URI de conexión con autenticación
            uri = "mongodb://admin:ADMINPASS@192.168.0.108:27017/?authSource=admin"
            # Crear el cliente MongoDB con la URI
            cls._client = MongoClient(uri)
            # Seleccionar la base de datos 'infosistemas'
            cls._db = cls._client["infosistemas"]
        # Retornar la instancia de la base de datos
        return cls._db

    @classmethod
    def get_collection(cls, name):
        """
        Obtiene una colección de la base de datos.

        Parámetros:
        - name (str): Nombre de la colección a obtener.

        Retorna:
        - Collection: Instancia de la colección MongoDB.
        """
        # Obtener la base de datos usando el método get_database
        db = cls.get_database()
        # Retornar la colección especificada
        return db[name]