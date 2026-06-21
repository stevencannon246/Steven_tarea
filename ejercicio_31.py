from abc import ABC, abstractmethod
class BaseDatos(ABC):
    @abstractmethod
    def conectar(self):
        pass
    @abstractmethod
    def consultar(self):
        pass
class MySQL(BaseDatos):
    def conectar(self):
        print("Conectando a MySQL")
    def consultar(self):
        print("Consultando datos en MySQL")
class PostgreSQL(BaseDatos):
    def conectar(self):
        print("Conectando a PostgreSQL")
    def consultar(self):
        print("Consultando datos en PostgreSQL")
mysql = MySQL()
mysql.conectar()
mysql.consultar()
postgres = PostgreSQL()
postgres.conectar()
postgres.consultar()