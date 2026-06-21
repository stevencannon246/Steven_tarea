from abc import ABC, abstractmethod
class Aparato(ABC):
    @abstractmethod
    def encender(self):
        pass
class Lampara(Aparato):
    def encender(self):
        print("La lámpara está encendida")
class Ventilador(Aparato):
    def encender(self):
        print("El ventilador está funcionando")
lampara = Lampara()
ventilador = Ventilador()
lampara.encender()
ventilador.encender()