class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio
class Smartphone(Producto):
    def __init__(self, nombre, precio, operador):
        super().__init__(nombre, precio)
        self.operador = operador
class Laptop(Producto):
    def __init__(self, nombre, precio, procesador):
        super().__init__(nombre, precio)
        self.procesador = procesador
celular = Smartphone("Samsung S25", 1200, "Claro")
laptop = Laptop("Lenovo ThinkPad", 1500, "Intel Core i7")
print(celular.nombre, celular.precio, celular.operador)
print(laptop.nombre, laptop.precio, laptop.procesador)