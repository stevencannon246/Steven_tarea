class Persona:
    def __init__(self, edad):
        self.edad = edad
    @property
    def edad(self):
        return self.__edad
    @edad.setter
    def edad(self, valor):
        if 0 <= valor <= 120:
            self.__edad = valor
        else:
            print("Edad inválida.")
persona = Persona(20)
print(persona.edad)
persona.edad = 30
print(persona.edad)
persona.edad = -5