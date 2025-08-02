from FiguraGeometrica import FiguraGeometrica
from typing import TypeVar
import math


class Circulo(FiguraGeometrica):
    Circulo = TypeVar("Circulo")

    def __init__(
            self,
            radio: float = None):
        super().__init__("Circulo", 0)
        self.__radio = radio

    @property
    def radio(self) -> float:
        return self.__radio

    @radio.setter
    def radio(self, radio: float):
        self.__radio = radio

    def calcular_area(self) -> Circulo:
        if self.radio is not None:
            self.area = math.pi * (self.radio ** 2)
        return self

    def __str__(self) -> str:
        return f"Nombre: {self.nombre}, Area: {self.area} cm³, Radio: {self.radio} cm³"
