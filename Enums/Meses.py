from enum import Enum


# enum (name:value)

class Meses(Enum):
    # (name=value)
    ENERO = 1
    FEBRERO = 2
    MARZO = 3
    ABRIL = 4
    MAYO = 5
    JUNIO = 6
    JULIO = 7
    AGOSTO = 8
    SEPTIEMBRE = 9
    OCTUBRE = 10
    NOVIEMBRE = 11
    DICIEMBRE = 12

    def to_capitalize(self):
        return self.name.capitalize()

    @staticmethod
    def listar_meses():
        for mes in Meses:
            print(f"El mes: {mes.to_capitalize()} es el numero {mes.value}")


if __name__ == '__main__':
    print(Meses.ENERO.name)  # Salida: ENERO
    print(Meses.ENERO.value)  # Salida: 1
    print(Meses.ENERO.to_capitalize())  # Salida: Enero
    print(Meses.ENERO)  # Salida: Meses.ENERO

    lista_meses = list(Meses)  # Obteniendo como lista
    print(lista_meses)

    meses = {
        #clave:valor
        "Enero": 1,
        "Febrero": 2,
        "Marzo": 3

    }

    meses_dict = {mes.to_capitalize(): mes.value for mes in Meses}  # Obteniendo como diccionario
    print(meses_dict)

    Meses.listar_meses()
