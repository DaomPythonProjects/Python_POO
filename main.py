from FiguraGeometrica import FiguraGeometrica
from Circulo import Circulo
from Triangulo import Triangulo
from Rectangulo import Rectangulo

if __name__ == '__main__':

    #
    # mi_circulo = Circulo(5)
    # print(mi_circulo.calcular_area())
    #
    # mi_triangulo = Triangulo()
    # mi_triangulo.base = 3
    # mi_triangulo.altura = 4
    # print(mi_triangulo.calcular_area())
    #
    # mi_rectangulo = Rectangulo()
    # mi_rectangulo.base = 12
    # mi_rectangulo.altura = 18
    # print(mi_rectangulo.calcular_area())
    # #
    # print(isinstance(mi_circulo, Circulo))
    # print(isinstance(mi_circulo, FiguraGeometrica))

    #FiguraGeometrica
    figuras = [Circulo(10), Triangulo(3, 4), Rectangulo(12, 18)]
    # for figura in Circulo(10), Triangulo(3, 4):
    for figura in figuras:
        figura.calcular_area()
        print(f"Para la figura: {figura.nombre} el area es: {figura.area}")


    # empty_lavadora = Lavadora()
    # empty_lavadora.marca = "LG"
    # empty_lavadora.modelo = "NEO 2024"
    # empty_lavadora.numero_serie = 123445
    # empty_lavadora.capacidad_libras = 32
    #
    # print(empty_lavadora.marca)
    # print(empty_lavadora.modelo)
    # print(empty_lavadora.numero_serie)
    # print(empty_lavadora.capacidad_libras)
    #
    # Lavadora.sacar_ropa()
    # empty_lavadora.agregar_ropa("Camiseta Azul")
    # empty_lavadora.agregar_detergente(45)
    # print(empty_lavadora)
    #
    # lav_samsung = Lavadora("Samsung", "Digital 2024", 1234567, 24)
    # print(lav_samsung)
    #
    # lav_diego = Lavadora("LG", "Secadora/Lavadora", 987654321, 38)
    # print(lav_diego)

    # for lavadora in [empty_lavadora, lav_samsung, lav_diego]:
    #     lavadora.agregar_ropa("Camiseta Roja")
