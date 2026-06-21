class Mascota:
    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie
class Perro(Mascota):
    def __init__(self, nombre, raza):
        super().__init__(nombre, "Perro")
        self.raza = raza
class Gato(Mascota):
    def __init__(self, nombre, tipo_pelaje):
        super().__init__(nombre, "Gato")
        self.tipo_pelaje = tipo_pelaje
perro = Perro("Max", "Labrador")
gato = Gato("Michi", "Largo")
print(perro.nombre, perro.especie, perro.raza)
print(gato.nombre, gato.especie, gato.tipo_pelaje)