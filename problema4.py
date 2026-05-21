# Problema 4

peliculas = [
    ["Avatar", 2022, 9, "Ciencia ficción"],
    ["Titanic", 1997, 8, "Drama"],
    ["Interestelar", 2014, 10, "Ciencia ficción"],
    ["Encanto", 2021, 7, "Animación"],
    ["Mario Bros", 2023, 9, "Animación"],
    ["Batman", 2022, 8, "Acción"],
    ["Joker", 2019, 9, "Drama"]
]

calificacion_minima = 8
anio_limite = 2020


def contar_titulos(lista):
    contador = 0

    for pelicula in lista:
        anio = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


resultado = contar_titulos(peliculas)
print("Cantidad de títulos que cumplen criterios:", resultado)
