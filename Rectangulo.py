from typing import TypeVar

from FiguraGeometrica import FiguraGeometrica
import math


class Rectangulo(FiguraGeometrica):
    Rectangulo = TypeVar("Rectangulo")

    def __init__(
            self,
            base: float = None,
            altura: float = None):
        super().__init__("Rectángulo", 0)
        self.__base = base
        self.__altura = altura

    @property
    def base(self) -> float:
        return self.__base

    @base.setter
    def base(self, base: float):
        self.__base = base

    @property
    def altura(self) -> float:
        return self.__altura

    @altura.setter
    def altura(self, altura: float):
        self.__altura = altura

    def calcular_area(self) -> Rectangulo:
        if self.base is None or self.altura is None:
            print("No se ha establecido la base o la altura... No se puede calcular el area del rectángulo")
            return False

        self.area = self.base * self.altura
        return self

    def __str__(self) -> str:
        return f"Nombre: {self.nombre}, Area: {self.area} cm³, Base: {self.base} cm³, Altura: {self.altura} cm³"
