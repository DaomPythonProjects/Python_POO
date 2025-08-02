from abc import ABC, abstractmethod  # Abstract Base Classes


class FiguraGeometrica(ABC):
    def __init__(
            self,
            nombre: str = "Generica",
            area: float = None):
        # Atributos de instancia
        self.__nombre = nombre
        self.__area = area

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, nombre: str):
        self.__nombre = nombre

    @property
    def area(self) -> float:
        return self.__area

    @area.setter
    def area(self, area: float):
        self.__area = area

    @abstractmethod
    def calcular_area(self) -> object:
        #raise NotImplementedError()
        pass

    def __str__(self) -> str:
        return f"Nombre: {self.nombre}, Area: {self.area}"
