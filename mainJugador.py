from Jugador import Jugador
from Enums.PosicionJugador import PosicionJugador

if __name__ == '__main__':
    # Crear algunos objetos de la clase Jugador con diferentes atributos
    Ospina = Jugador("Ospina", 1, PosicionJugador.VOLANTE,0)
    Cuadrado = Jugador("Cuadrado", 18, PosicionJugador.VOLANTE,1)
    Zuniga = Jugador("Zuniga", 12, PosicionJugador.DELANTERO,0)
    Perea = Jugador("Perea", 7, PosicionJugador.DEFENSA,0)
    Yepes = Jugador("Yepes", 2, PosicionJugador.DELANTERO,0)
    Armero = Jugador("Armero", 11, PosicionJugador.ARQUERO,0)

    # Crear una lista de jugadores y añadir los objetos creados
    lista_jugadores = [Ospina, Cuadrado, Zuniga, Perea, Yepes, Armero]
    #lista_jugadores.append(Ospina)

    # Ordenar la lista de jugadores usando el método estático de la clase Jugador
    lista_jugadores = Jugador.ordenar_jugadores(lista_jugadores)

    # Recorrer la lista de jugadores ordenada e imprimir sus nombres y números
    print("----- Antes de Ordenar ----")
    for jugador in lista_jugadores:
        print(jugador)