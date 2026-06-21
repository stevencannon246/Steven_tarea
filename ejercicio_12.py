class Empleado:
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario
class Gerente(Empleado):
    def __init__(self, nombre, salario, bono):
        super().__init__(nombre, salario)
        self.bono = bono
    def salario_total(self):
        return self.salario + self.bono
class Vendedor(Empleado):
    def __init__(self, nombre, salario, comision):
        super().__init__(nombre, salario)
        self.comision = comision
    def salario_total(self):
        return self.salario + self.comision
g = Gerente("Ana", 1200, 300)
v = Vendedor("Luis", 900, 150)
print("Salario gerente:", g.salario_total())
print("Salario vendedor:", v.salario_total())