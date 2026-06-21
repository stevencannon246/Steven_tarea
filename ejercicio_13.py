class Material:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
class Libro(Material):
    def __init__(self, titulo, autor, paginas):
        super().__init__(titulo, autor)
        self.paginas = paginas
class Revista(Material):
    def __init__(self, titulo, autor, edicion):
        super().__init__(titulo, autor)
        self.edicion = edicion
libro = Libro("Python Básico", "Juan Pérez", 250)
revista = Revista("Tecnología Hoy", "María López", 15)
print(libro.titulo, libro.autor, libro.paginas)
print(revista.titulo, revista.autor, revista.edicion)