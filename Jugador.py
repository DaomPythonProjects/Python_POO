from Enums.PosicionJugador import PosicionJugador


# Definir una clase Jugador con un constructor y algunos métodos
class Jugador:
    # Definir el constructor con los atributos nombre, numero y posicion
    def __init__(self, nombre: str = "", numero: int = 0, posicion: PosicionJugador = PosicionJugador.DEFENSA,
                 numero_goles: int = 0) -> None:
        self.__nombre = nombre
        self.__numero = numero
        self.__posicion = posicion
        self.__numero_goles = numero_goles

    # Definir un método para obtener el nombre del jugador
    @property
    def nombre(self) -> str:
        return self.__nombre

    # Definir un método para obtener establecer el nombre del jugador
    @nombre.setter
    def nombre(self, nombre: str):
        self.__nombre = nombre

    # Definir un método para obtener el numero del jugador
    @property
    def numero(self) -> int:
        return self.__numero

    # Definir un método para obtener establecer el nombre del jugador
    @numero.setter
    def numero(self, numero: int):
        self.__numero = numero

    # Definir un método para obtener la posicion del jugador
    @property
    def posicion(self) -> PosicionJugador:
        return self.__posicion

    # Definir un método para obtener establecer la posicion del jugador
    @posicion.setter
    def posicion(self, posicion: int):
        self.__posicion = posicion

    @property
    def numero_goles(self) -> int:
        return self.__numero_goles

    # Definir un método para obtener establecer el numero_goles del jugador
    @numero_goles.setter
    def numero_goles(self, numero_goles: int):
        self.__numero_goles = numero_goles

    # Definir el método especial __str__ para devolver una representación de cadena del objeto
    def __str__(self):
        return f"Jugador{{Nombres='{self.nombre}', Numero={self.numero}, posicion=({self.posicion.to_capitalize()}, {self.posicion.value}), Numero de Goles={self.numero_goles} }}"

    # Definir un método estático para ordenar una lista de jugadores por su número
    @staticmethod
    def ordenar_jugadores(lista_jugadores):
        # Usar la función sorted con un parámetro clave que compara el número de los jugadores
        return sorted(lista_jugadores, key=lambda jugador: jugador.numero)
