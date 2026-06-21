class Reloj:
    def __init__(self, hora, minutos, segundos):
        self.__hora = hora
        self.__minutos = minutos
        self.__segundos = segundos
    def incrementar_segundo(self):
        self.__segundos += 1
        if self.__segundos > 59:
            self.__segundos = 0
            self.__minutos += 1
        if self.__minutos > 59:
            self.__minutos = 0
            self.__hora += 1
        if self.__hora > 23:
            self.__hora = 0
    def mostrar_hora(self):
        print(f"{self.__hora:02}:{self.__minutos:02}:{self.__segundos:02}")
reloj = Reloj(23, 59, 58)
reloj.mostrar_hora()
reloj.incrementar_segundo()
reloj.mostrar_hora()
reloj.incrementar_segundo()
reloj.mostrar_hora()