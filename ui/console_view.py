# ui/console_view.py
from presentation.biblioteca_view_model import BibliotecaViewModel

class BibliotecaView:
    """
    La vista de la consola que interactúa con el usuario.
    """
    def __init__(self, view_model: BibliotecaViewModel):
        self.view_model = view_model

    def _mostrar_menu_registro_libro(self):
        """Muestra el formulario para registrar un nuevo libro."""
        print("\n--- Registro de Nuevo Libro 📚 ---")
        titulo = input("Título del libro: ").strip()
        autor = input("Autor del libro: ").strip()

        print("Categorías disponibles:")
        for i, cat in enumerate(self.view_model.categorias):
            print(f"{i + 1}. {cat}")
        
        try:
            opcion = input(f"Elige la categoría (1-{len(self.view_model.categorias)}): ").strip()
            cat_select = int(opcion)
            if 1 <= cat_select <= len(self.view_model.categorias):
                categoria = self.view_model.categorias[cat_select - 1]
                # Delega la lógica al ViewModel y muestra el resultado.
                resultado = self.view_model.registrar_libro(titulo, autor, categoria)
                print(resultado)
            else:
                print("❌ Error: Selección de categoría fuera de rango.")
        except (ValueError, IndexError):
            print("❌ Error: Debes introducir un número válido.")

    def _mostrar_lista_libros(self):
        """Pide los libros al ViewModel y los muestra."""
        print("\n--- Libros Registrados en Firebase 👁️ ---")
        # El ViewModel ya devuelve los datos formateados.
        libros_formateados = self.view_model.cargar_libros()
        for libro_info in libros_formateados:
            print(libro_info)

    def iniciar(self):
        """Inicia el bucle principal del menú de la aplicación."""
        print("Bienvenido al simulador de biblioteca universitaria (Arquitectura Limpia + Firebase).")
        while True:
            print("\n--- Menú Principal ---")
            print("1. Registrar nuevo libro")
            print("2. Mostrar libros registrados")
            print("3. Salir ↩️")
            opcion = input("Elige una opción (1-3): ").strip()

            if opcion == '1':
                self._mostrar_menu_registro_libro()
            elif opcion == '2':
                self._mostrar_lista_libros()
            elif opcion == '3':
                print("Gracias por usar el simulador. ¡Hasta luego!")
                break
            else:
                print("Opción no válida. Por favor, intenta de nuevo.")