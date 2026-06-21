class Usuario:
    def __init__(self, nombre, password):
        self.__nombre = nombre
        self.__password = password
    def cambiar_password(self, password_actual, nueva_password):
        if password_actual == self.__password:
            self.__password = nueva_password
            print("Contraseña cambiada correctamente.")
        else:
            print("Contraseña actual incorrecta.")
usuario = Usuario("Alex", "1234")
usuario.cambiar_password("1234", "abcd")
usuario.cambiar_password("1111", "xyz")