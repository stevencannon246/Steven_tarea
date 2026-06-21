from abc import ABC, abstractmethod
class LectorArchivos(ABC):
    @abstractmethod
    def leer_contenido(self):
        pass
class LectorTXT(LectorArchivos):
    def leer_contenido(self):
        print("Leyendo archivo TXT")
class LectorCSV(LectorArchivos):
    def leer_contenido(self):
        print("Leyendo archivo CSV")
class LectorJSON(LectorArchivos):
    def leer_contenido(self):
        print("Leyendo archivo JSON")
txt = LectorTXT()
csv = LectorCSV()
json_file = LectorJSON()
txt.leer_contenido()
csv.leer_contenido()
json_file.leer_contenido()