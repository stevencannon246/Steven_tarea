class Bus:
    def anunciar_parada(self):
        print("Próxima parada: Terminal Terrestre")
class Tren:
    def anunciar_parada(self):
        print("Próxima estación: Central")
class Taxi:
    def anunciar_parada(self):
        print("Ha llegado a su destino")
bus = Bus()
tren = Tren()
taxi = Taxi()
bus.anunciar_parada()
tren.anunciar_parada()
taxi.anunciar_parada()