from abc import ABC, abstractmethod
class Personaje(ABC):
    @abstractmethod
    def atacar(self):
        pass
class Guerrero(Personaje):
    def atacar(self):
        print("El guerrero ataca con una espada")
class Mago(Personaje):
    def atacar(self):
        print("El mago lanza un hechizo")
g = Guerrero()
m = Mago()
g.atacar()
m.atacar()