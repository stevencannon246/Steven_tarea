from abc import ABC, abstractmethod
class Notificacion(ABC):
    @abstractmethod
    def enviar(self):
        pass
class Email(Notificacion):
    def enviar(self):
        print("Enviando correo electrónico")
class SMS(Notificacion):
    def enviar(self):
        print("Enviando mensaje SMS")
class PushNotification(Notificacion):
    def enviar(self):
        print("Enviando notificación Push")
correo = Email()
sms = SMS()
push = PushNotification()
correo.enviar()
sms.enviar()
push.enviar()