"""
Módulo de la vista principal.

Este módulo define la clase MainView, que proporciona una interfaz gráfica
de usuario (GUI) para interactuar con posts utilizando Tkinter.
Permite crear, leer, actualizar y eliminar posts de manera visual.
"""

import tkinter as tk  # Importar Tkinter para la interfaz gráfica
from tkinter import messagebox  # Importar messagebox para diálogos
from controlador.controladorPost import PostController  # Importar el controlador de posts
import logging  # Importar logging para registros

logger = logging.getLogger(__name__)  # Logger para este módulo

class MainView:
    """
    Clase de la vista principal de la aplicación.

    Esta clase crea y gestiona la interfaz gráfica de usuario para la gestión de posts,
    incluyendo formularios para entrada de datos, botones de acción, área de resultados
    y navegación paginada. Interactúa con PostController para operaciones CRUD.
    """

    def __init__(self, root):
        """
        Inicializa la vista principal.

        Parámetros:
        - root: La ventana raíz de Tkinter.
        """
        logger.debug("Inicializando MainView...")

        # Asignar la ventana raíz
        self.root = root
        self.root.geometry('480x320')
        # ---------------- SCROLL SETUP ----------------

        # Crear canvas y scrollbar para hacer la ventana scrolleable
        self.canvas = tk.Canvas(self.root)
        self.scrollbar = tk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        # Crear el marco principal con padding dentro del canvas
        self.frame = tk.Frame(self.canvas, padx=20, pady=20)
        self.frame_window = self.canvas.create_window((0, 0), window=self.frame, anchor="nw")

        # Actualizar la región de scroll cuando cambie el tamaño del frame
        self.frame.bind("<Configure>", self._on_frame_configure)
        # Ajustar el ancho del frame al canvas
        self.canvas.bind("<Configure>", self._on_canvas_configure)

        # Permitir scroll con la rueda del mouse
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)          # Windows / macOS
        self.canvas.bind_all("<Button-4>", self._on_mousewheel_linux)      # Linux scroll up
        self.canvas.bind_all("<Button-5>", self._on_mousewheel_linux)      # Linux scroll down

        # ----------------------------------------------

        # Inicializar el controlador de posts
        self.controladorPost = PostController()

        # Variables para paginación
        self.current_page = 1
        self.limit = 2
        self.total_pages = 1

        # Variables para modo edición
        self.modo_edicion = False
        self.selected_post_id = None
        self.current_posts = []

        # ---------------- UI ----------------

        # Etiqueta de título
        tk.Label(self.frame, text='Conexión MongoDB',
                 font=('Arial', 18, 'bold')).pack(anchor='n', pady=8)

        # Etiqueta de subtítulo
        tk.Label(self.frame, text='Registrar en base de datos',
                 font=('Arial', 12)).pack(pady=6)

        # Campo para autor
        tk.Label(self.frame, text="Autor").pack(anchor='w')
        self.entry_autor = tk.Entry(self.frame)
        self.entry_autor.pack(fill='x', pady=5)

        # Campo para texto
        tk.Label(self.frame, text="Poema Corto").pack(anchor='w')
        self.entry_texto = tk.Entry(self.frame)
        self.entry_texto.pack(fill='x', pady=5)

        # Campo para tags
        tk.Label(self.frame, text="Tags (separados por comas)").pack(anchor='w')
        self.entry_tags = tk.Entry(self.frame)
        self.entry_tags.pack(fill='x', pady=5)

        # ----------- FRAME ACCIONES (SIEMPRE ARRIBA) -----------

        # Crear marco para botones de acción
        self.frame_acciones = tk.Frame(self.frame)
        self.frame_acciones.pack(fill='x')

        # Botón guardar
        self.btn_guardar = tk.Button(
            self.frame_acciones, text='Guardar', command=self.guardar)
        self.btn_guardar.pack(fill='x', pady=5)

        # Botón actualizar (inicialmente oculto)
        self.btn_actualizar = tk.Button(
            self.frame_acciones, text='Actualizar', command=self.actualizar_flujo)

        # Botón eliminar (inicialmente oculto)
        self.btn_eliminar = tk.Button(
            self.frame_acciones, text='Eliminar', command=self.eliminar_post)

        # Botón consultar posts
        tk.Button(self.frame, text='Consultar Posts',
                  command=self.consultar_posts).pack(fill='x', pady=7)

        # ----------- RESULTADOS -----------

        # Área de texto para mostrar resultados
        self.result_area = tk.Text(self.frame, height=12)
        self.result_area.pack(fill='both', pady=5)

        # Vincular evento de clic para seleccionar post
        self.result_area.bind("<Button-1>", self.seleccionar_post)

        # Etiqueta de información
        self.info_label = tk.Label(self.frame, text="")
        self.info_label.pack()

        # Marco para navegación
        nav_frame = tk.Frame(self.frame)
        nav_frame.pack()

        # Botón página anterior
        self.btn_prev = tk.Button(nav_frame, text="<< Anterior",
                                  command=self.prev_page)
        self.btn_prev.pack(side="left", padx=5)

        # Botón página siguiente
        self.btn_next = tk.Button(nav_frame, text="Siguiente >>",
                                  command=self.next_page)
        self.btn_next.pack(side="left", padx=5)

        # ----------- FRAME INFERIOR (SOLO MODO EDICIÓN) -----------

        # Crear marco inferior
        self.frame_bottom = tk.Frame(self.frame)
        self.frame_bottom.pack(fill='x', pady=10)

        # Botón para activar modo edición
        self.btn_modo = tk.Button(
            self.frame_bottom,
            text='Modo Edición',
            command=self.activar_modo_edicion
        )
        self.btn_modo.pack(fill='x', pady=5)

        # Botón salir
        tk.Button(self.frame, text='Salir',
                  command=self.exitButton).pack(fill='x', pady=7)

        # Actualizar estado de botones de navegación
        self.update_navigation_buttons()

    # ---------------- SCROLL HELPERS ----------------

    def _on_frame_configure(self, event):
        """Actualiza la región de scroll cuando cambia el tamaño del frame."""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        """Ajusta el ancho del frame interior al ancho del canvas."""
        self.canvas.itemconfig(self.frame_window, width=event.width)

    def _on_mousewheel(self, event):
        """Maneja el scroll con la rueda del mouse en Windows y macOS."""
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _on_mousewheel_linux(self, event):
        """Maneja el scroll con la rueda del mouse en Linux."""
        if event.num == 4:
            self.canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            self.canvas.yview_scroll(1, "units")

    # ---------------- ACTIVAR MODO EDICIÓN ----------------

    def activar_modo_edicion(self):
        """
        Activa o desactiva el modo edición.

        Si el modo edición está activado, permite seleccionar posts para editar o eliminar.
        Si está desactivado, vuelve al modo normal de creación.
        """
        # Verificar si ya está en modo edición
        if self.modo_edicion:
            # Volver al modo normal
            self.volver_modo_normal()
            messagebox.showinfo("Modo edición", "Modo edición desactivado.")
            return

        # Activar modo edición
        self.modo_edicion = True
        self.selected_post_id = None

        # Ocultar botón guardar
        self.btn_guardar.pack_forget()

        # Mostrar botones actualizar y eliminar
        self.btn_actualizar.pack(fill='x', pady=5)
        self.btn_eliminar.pack(fill='x', pady=5)

        # Mostrar mensaje informativo
        messagebox.showinfo(
            "Modo edición",
            "Modo edición activado.\nSeleccione un post haciendo click sobre él."
        )

    # ---------------- VOLVER A NORMAL ----------------

    def volver_modo_normal(self):
        """
        Vuelve al modo normal de la aplicación.

        Desactiva el modo edición, oculta botones de actualizar/eliminar,
        muestra el botón guardar y limpia los campos.
        """
        # Desactivar modo edición
        self.modo_edicion = False
        self.selected_post_id = None

        # Ocultar botones de actualizar y eliminar
        self.btn_actualizar.pack_forget()
        self.btn_eliminar.pack_forget()

        # Mostrar botón guardar
        self.btn_guardar.pack(fill='x', pady=5)

        # Limpiar campos de entrada
        self.limpiar_campos()

    # ---------------- CREATE ----------------

    def guardar(self):
        """
        Guarda un nuevo post en la base de datos.

        Obtiene los valores de los campos de entrada, valida que autor y texto no estén vacíos,
        crea el post a través del controlador y muestra mensajes de éxito o error.
        """
        # Obtener valores de los campos
        autor = self.entry_autor.get()
        texto = self.entry_texto.get()
        tags = self.entry_tags.get().split(",")

        # Validar campos requeridos
        if not autor or not texto:
            messagebox.showwarning(
                "Campos requeridos",
                "Autor y texto no pueden estar vacíos."
            )
            return

        # Crear el post usando el controlador
        success, result = self.controladorPost.crear_post(autor, texto, tags)

        if success:
            messagebox.showinfo(
                "Éxito",
                f"Post guardado correctamente.\nID: {result}"
            )
            # Actualizar la lista de posts
            self.consultar_posts()
            # Limpiar campos
            self.limpiar_campos()
        else:
            messagebox.showerror("Error", result)

    # ---------------- UPDATE ----------------

    def actualizar_flujo(self):
        """
        Actualiza el post seleccionado.

        Verifica que haya un post seleccionado, obtiene los valores de los campos,
        actualiza el post a través del controlador y muestra mensajes correspondientes.
        """
        # Verificar que hay un post seleccionado
        if not self.selected_post_id:
            messagebox.showwarning(
                "Seleccione un post",
                "Debe seleccionar un post primero."
            )
            return

        # Obtener valores de los campos
        autor = self.entry_autor.get()
        texto = self.entry_texto.get()
        tags = self.entry_tags.get().split(",")

        # Actualizar el post usando el controlador
        success, result = self.controladorPost.actualizar_post(
            self.selected_post_id,
            autor,
            texto,
            tags
        )

        if success:
            messagebox.showinfo("Éxito", "Post actualizado correctamente.")
            # Actualizar la lista de posts
            self.consultar_posts()
            # Volver al modo normal
            self.volver_modo_normal()
        else:
            messagebox.showerror("Error", result)

    # ---------------- DELETE ----------------

    def eliminar_post(self):
        """
        Elimina el post seleccionado.

        Solicita confirmación al usuario, elimina el post a través del controlador
        y muestra mensajes de éxito o error.
        """
        # Verificar que hay un post seleccionado
        if not self.selected_post_id:
            messagebox.showwarning(
                "Seleccione un post",
                "Debe seleccionar un post primero."
            )
            return

        # Solicitar confirmación
        confirm = messagebox.askyesno(
            "Confirmar",
            "¿Seguro que deseas eliminar este post?"
        )

        if not confirm:
            return

        # Eliminar el post usando el controlador
        success, result = self.controladorPost.eliminar_post(
            self.selected_post_id
        )

        if success:
            messagebox.showinfo("Éxito", "Post eliminado correctamente.")
            # Actualizar la lista de posts
            self.consultar_posts()
            # Volver al modo normal
            self.volver_modo_normal()
        else:
            messagebox.showerror("Error", result)

    # ---------------- SELECCIONAR ----------------

    def seleccionar_post(self, event):
        """
        Maneja la selección de un post en el área de resultados.

        Calcula qué post fue clicado basado en la posición del clic,
        carga sus datos en los campos de entrada y marca como seleccionado.
        Solo funciona en modo edición.

        Parámetros:
        - event: Evento de clic del mouse.
        """
        # Solo permitir selección en modo edición
        if not self.modo_edicion:
            return

        # Obtener el índice de la línea clicada
        index = self.result_area.index(f"@{event.x},{event.y}")
        line = int(index.split(".")[0])
        # Calcular el índice del post (cada post ocupa 6 líneas)
        post_index = (line - 1) // 6

        # Verificar que el índice es válido
        if 0 <= post_index < len(self.current_posts):

            # Obtener el post seleccionado
            post = self.current_posts[post_index]
            self.selected_post_id = str(post.get("_id"))

            # Cargar datos en los campos
            self.entry_autor.delete(0, tk.END)
            self.entry_autor.insert(0, post.get("autor"))

            self.entry_texto.delete(0, tk.END)
            self.entry_texto.insert(0, post.get("text"))

            self.entry_tags.delete(0, tk.END)
            self.entry_tags.insert(0, ",".join(post.get("tags", [])))

            # Mostrar mensaje de selección
            messagebox.showinfo(
                "Post seleccionado",
                "Ahora puede actualizar o eliminar."
            )

    # ---------------- READ ----------------

    def consultar_posts(self):
        """
        Consulta y muestra los posts de la página actual.

        Obtiene los posts paginados del controlador, los muestra en el área de resultados,
        actualiza la información de paginación y los botones de navegación.
        """
        # Obtener posts paginados del controlador
        success, posts, total = self.controladorPost.obtener_posts_paginados(
            self.current_page,
            self.limit
        )

        if not success:
            messagebox.showerror("Error", posts)
            return

        # Almacenar posts actuales
        self.current_posts = posts
        # Limpiar el área de resultados
        self.result_area.delete("1.0", tk.END)

        # Mostrar cada post en el área de texto
        for post in posts:
            self.result_area.insert(
                tk.END,
                f"Autor: {post.get('autor')}\n"
                f"Texto: {post.get('text')}\n"
                f"Tags: {post.get('tags')}\n"
                f"ID: {post.get('_id')}\n"
                "--------------------------\n"
            )

        # Calcular total de páginas
        self.total_pages = (total + self.limit - 1) // self.limit
        # Actualizar etiqueta de información
        self.info_label.config(
            text=f"Total registros: {total} | Página {self.current_page} de {self.total_pages}"
        )

        # Actualizar botones de navegación
        self.update_navigation_buttons()

    # ---------------- UTILS ----------------

    def limpiar_campos(self):
        """
        Limpia todos los campos de entrada.
        """
        self.entry_autor.delete(0, tk.END)
        self.entry_texto.delete(0, tk.END)
        self.entry_tags.delete(0, tk.END)

    def next_page(self):
        """
        Avanza a la página siguiente si es posible.
        """
        if self.current_page < self.total_pages:
            self.current_page += 1
            self.consultar_posts()

    def prev_page(self):
        """
        Retrocede a la página anterior si es posible.
        """
        if self.current_page > 1:
            self.current_page -= 1
            self.consultar_posts()

    def update_navigation_buttons(self):
        """
        Actualiza el estado de los botones de navegación.

        Habilita o deshabilita los botones según la página actual.
        """
        self.btn_prev.config(
            state="normal" if self.current_page > 1 else "disabled")
        self.btn_next.config(
            state="normal" if self.current_page < self.total_pages else "disabled")

    def exitButton(self):
        """
        Cierra la aplicación.
        """
        self.root.quit()