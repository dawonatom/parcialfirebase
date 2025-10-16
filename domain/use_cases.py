# domain/use_cases.py
from domain.libro import Libro
from data.libro_repository import LibroRepository

class RegistrarLibroUseCase:
    def __init__(self, libro_repository: LibroRepository):
        self._libro_repository = libro_repository

    def execute(self, titulo: str, autor: str, categoria: str) -> Libro:
        nuevo_libro = Libro(titulo=titulo, autor=autor, categoria=categoria)
        return self._libro_repository.agregar(nuevo_libro)

class ObtenerLibrosUseCase:
    def __init__(self, libro_repository: LibroRepository):
        self._libro_repository = libro_repository

    def execute(self) -> list[Libro]:
        return self._libro_repository.obtener_todos()