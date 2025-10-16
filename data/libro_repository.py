# data/libro_repository.py
from config.firebase_config import db
from domain.libro import Libro

class LibroRepository:
    def __init__(self):
        self._libros_ref = db.collection('libros')

    def agregar(self, libro: Libro) -> Libro:
        """Agrega un libro a Firestore y le asigna el ID generado."""
        data = {
            "titulo": libro.titulo,
            "autor": libro.autor,
            "categoria": libro.categoria
        }
        _, doc_ref = self._libros_ref.add(data)
        libro.id = doc_ref.id
        return libro

    def obtener_todos(self) -> list[Libro]:
        """Obtiene todos los libros de Firestore."""
        libros = []
        docs = self._libros_ref.stream()
        for doc in docs:
            data = doc.to_dict()
            libros.append(Libro(
                id=doc.id,
                titulo=data.get('titulo'),
                autor=data.get('autor'),
                categoria=data.get('categoria')
            ))
        return libros