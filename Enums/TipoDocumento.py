from enum import Enum

class TipoDocumento(Enum):
    CC = "Cedula de Ciudadania"
    TI = "Tarjeta de Identidad"
    RC = "Registro Civil"
    PASAPORTE = "Pasaporte"

# if __name__ == '__main__':
#     print(TipoDocumento.CC.name)  # Salida: CC
#     print(TipoDocumento.CC.value)  # Salida: Cedula de Ciudadania
#     print(TipoDocumento.CC)  # Salida: TipoDocumento.CC