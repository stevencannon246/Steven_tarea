class Circulo:
    def __init__(self, radio):
        self.radio = radio
    def calcular_area(self):
        return 3.1416 * self.radio ** 2
class Cuadrado:
    def __init__(self, lado):
        self.lado = lado
    def calcular_area(self):
        return self.lado ** 2
class Triangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def calcular_area(self):
        return (self.base * self.altura) / 2
c = Circulo(5)
cu = Cuadrado(4)
t = Triangulo(6, 3)
print("Área círculo:", c.calcular_area())
print("Área cuadrado:", cu.calcular_area())
print("Área triángulo:", t.calcular_area())