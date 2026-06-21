class Vehiculo:
    def __init__(self, marca, capacidad_carga):
        self.marca = marca
        self.capacidad_carga = capacidad_carga
    def verificar_carga(self, carga_actual):
        if carga_actual > self.capacidad_carga:
            print("Vehículo sobrecargado")
        else:
            print("Carga dentro del límite")
class Camion(Vehiculo):
    pass
class Furgoneta(Vehiculo):
    pass
camion = Camion("Volvo", 10000)
furgoneta = Furgoneta("Ford", 2000)
camion.verificar_carga(12000)
furgoneta.verificar_carga(1500)