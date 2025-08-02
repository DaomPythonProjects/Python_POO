from enum import Enum


# Define el enum Python equivalente para Color
class Color(Enum):
    NEGRO = ("Negro", 3)
    AZUL = ("Azul", 1)
    AMARILLO = ("Amarillo", 1)
    VERDE = ("Verde", 2)

    def __init__(self, nombre, categoria):
        self.__nombre = nombre
        self.__categoria = categoria

    @property
    def nombre(self):
        return self.__nombre

    @property
    def categoria(self) -> str:
        return self.__categoria

    def __str__(self):
        return f"Nombre: {self.nombre}, Categoria: {self.categoria}"


if __name__ == '__main__':
    print(Color.NEGRO.name)  # Salida: NEGRO
    print(Color.NEGRO.value)  # Salida: ('Negro', 3)
    print(Color.NEGRO.nombre)  # Salida: Negro
    print(Color.NEGRO.categoria)  # Salida: 3
    print(Color.NEGRO)  # Salida: Color.NEGRO
