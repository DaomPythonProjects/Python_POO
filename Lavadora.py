# palabra reservada - identificador

class Lavadora:  # Lavadora(object) Herencia de una clase padre object (default) __str__, __repr__, __eq__, etc
    """
        Clase Lavadora
        :arg marca: marca de la lavadora
        :arg modelo: modelo de la lavadora
    """
    # Atributo de clase
    numero_motores = 1

    # Constructor es llamado al crear un objeto
    def __init__(
            self,  # Instancia de la clase
            marca: str = "Generica",
            modelo: str = None,
            numero_serie: int = 0,
            capacidad_libras: int = 0):
        # Atributos de instancia
        self._marca = marca
        self._modelo = modelo
        self._numero_serie = numero_serie
        self._capacidad_libras = capacidad_libras

    # Getter Marca
    @property
    def marca(self):
        return self._marca

    # Setter Marca
    @marca.setter
    def marca(self, marca: str):
        if marca == "Samsung":
            print("Yo no vendo samsung...")
        else:
            self._marca = marca

    @property
    def modelo(self):
        return self._modelo

    @modelo.setter
    def modelo(self, modelo: str):
        self._modelo = modelo

    @property
    def numero_serie(self):
        return self._numero_serie

    @numero_serie.setter
    def numero_serie(self, value):
        self._numero_serie = value

    @property
    def capacidad_libras(self):
        return self._capacidad_libras

    @capacidad_libras.setter
    def capacidad_libras(self, capacidad_libras: int):
        self._capacidad_libras = capacidad_libras

    def agregar_ropa(self, prenda: str):
        print(f"Agregando {prenda} a la lavadora {self._marca}...")  # Static ?

    def agregar_detergente(self, cantidad_gramos: int):
        print(f"Agregando {cantidad_gramos} gramos de detergente a {self._marca}")  # Static ?

    @staticmethod  # @classmethod
    def sacar_ropa():
        print(f"Sacando toda la ropa")

    # Impresion de objeto
    def __str__(self):
        return f"Marca: {self._marca}, Modelo: {self._modelo}, Numero Serie: {self._numero_serie}, Capacidad: {self._capacidad_libras}"


