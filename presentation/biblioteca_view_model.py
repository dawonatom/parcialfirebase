# presentation/biblioteca_view_model.py
from domain.use_cases import RegistrarLibroUseCase, ObtenerLibrosUseCase

class BibliotecaViewModel:
    def __init__(self, registrar_libro_uc: RegistrarLibroUseCase, obtener_libros_uc: ObtenerLibrosUseCase):
        self._registrar_libro_uc = registrar_libro_uc
        self._obtener_libros_uc = obtener_libros_uc
        self.categorias = ["Ciencia", "Literatura", "Tecnología"]

    def registrar_libro(self, titulo: str, autor: str, categoria: str) -> str:
        if not titulo or not autor:
            return "❌ Error: El título y el autor no pueden estar vacíos."
        
        libro_registrado = self._registrar_libro_uc.execute(titulo, autor, categoria)
        return f"✅ Libro registrado en Firebase con ID: {libro_registrado.id}"

    def cargar_libros(self) -> list[str]:
        libros = self._obtener_libros_uc.execute()
        return [
            f"ID: {l.id}, Título: {l.titulo}, Autor: {l.autor}, Categoría: {l.categoria}"
            for l in libros
        ]