class Cuenta:
    def __init__(self, saldo):
        self.__saldo = saldo
    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            print(f"Depósito realizado. Saldo actual: ${self.__saldo}")
    def retirar(self, cantidad):
        if cantidad <= self.__saldo:
            self.__saldo -= cantidad
            print(f"Retiro realizado. Saldo actual: ${self.__saldo}")
        else:
            print("Fondos insuficientes.")
    def mostrar_saldo(self):
        return self.__saldo
cuenta = Cuenta(1000)
cuenta.depositar(500)
cuenta.retirar(300)
cuenta.retirar(2000)