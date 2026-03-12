"""
Módulo del modelo Post.

Este módulo define la clase Post, que representa un post en la aplicación,
con atributos para autor, texto, etiquetas y fecha.
"""

class Post:
    """
    Clase que representa un post.

    Esta clase es un modelo de datos simple para almacenar información de un post,
    incluyendo el autor, el contenido, las etiquetas y la fecha de creación.

    Atributos:
    - autor (str): El autor del post.
    - text (str): El contenido textual del post.
    - tags (list): Una lista de etiquetas asociadas al post.
    - date (datetime): La fecha y hora de creación del post.
    """

    def __init__(self, autor, text, tags, date):
        """
        Inicializa un objeto Post.

        Parámetros:
        - autor (str): El autor del post.
        - text (str): El contenido textual del post.
        - tags (list): Una lista de etiquetas para el post.
        - date (datetime): La fecha y hora de creación del post.
        """
        # Asignar el autor del post
        self.autor = autor
        # Asignar el contenido textual del post
        self.text = text
        # Asignar las etiquetas del post
        self.tags = tags
        # Asignar la fecha de creación del post
        self.date = date