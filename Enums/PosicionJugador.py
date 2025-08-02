# https://docs.python.org/3/library/enum.html
from enum import Enum

class PosicionJugador(Enum):
    DELANTERO = 1
    DEFENSA = 2
    VOLANTE = 3
    ARQUERO = 4

    def to_capitalize(self):
        return self.name.capitalize()

# if __name__ == '__main__':
#     print(PosicionJugador.DELANTERO.value)  # Salida: 1
#     print(PosicionJugador.DELANTERO.name)  # Salida: DELANTERO
#     print(PosicionJugador.DELANTERO.to_capitalize()) # Delantero