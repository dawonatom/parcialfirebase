# domain/libro.py
from dataclasses import dataclass

@dataclass
class Libro:
    titulo: str
    autor: str
    categoria: str
    id: str = None # El ID se asigna cuando se guarda