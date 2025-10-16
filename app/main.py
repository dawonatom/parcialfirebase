# app/main.py
from data.libro_repository import LibroRepository
from domain.use_cases import RegistrarLibroUseCase, ObtenerLibrosUseCase
from presentation.biblioteca_view_model import BibliotecaViewModel
from ui.console_view import BibliotecaView

def main():
    """Punto de entrada que compone las capas de la aplicación."""
    # 1. Capa de Datos: Se crea el repositorio que habla con Firebase.
    libro_repo = LibroRepository()

    # 2. Capa de Dominio: Se crean los casos de uso, inyectando el repositorio.
    registrar_libro_uc = RegistrarLibroUseCase(libro_repo)
    obtener_libros_uc = ObtenerLibrosUseCase(libro_repo)

    # 3. Capa de Presentación: Se crea el ViewModel, inyectando los casos de uso.
    view_model = BibliotecaViewModel(registrar_libro_uc, obtener_libros_uc)

    # 4. Capa de UI: Se crea la Vista, inyectando el ViewModel.
    vista = BibliotecaView(view_model)
    
    # Inicia la aplicación
    vista.iniciar()

if __name__ == "__main__":
    # Asegúrate de que Firebase se inicialice antes de cualquier otra cosa.
    # Una forma de hacerlo es importándolo aquí.
    from config import firebase_config
    main()