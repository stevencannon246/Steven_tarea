class Termometro:
    def __init__(self, celsius):
        self.__celsius = celsius
    def obtener_celsius(self):
        return self.__celsius
    def obtener_fahrenheit(self):
        return (self.__celsius * 9/5) + 32
termometro = Termometro(25)
print("Celsius:", termometro.obtener_celsius())
print("Fahrenheit:", termometro.obtener_fahrenheit())