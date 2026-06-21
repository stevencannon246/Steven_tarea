class Guitarra:
    def tocar(self):
        print("La guitarra suena: Tan tan tan")
class Piano:
    def tocar(self):
        print("El piano suena: Plin plin plin")
class Flauta:
    def tocar(self):
        print("La flauta suena: Fiu fiu fiu")
instrumentos = [Guitarra(), Piano(), Flauta()]
for instrumento in instrumentos:
    instrumento.tocar()