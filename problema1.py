# Problema 1

sesiones = [
    [101, 200, 10],
    [102, 40, 2],
    [103, 120, 5],
    [104, 300, 12],
    [105, 55, 1]
]


def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


print("REPORTE DE COMPROMISO")
print("-----------------------")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente)
    print("Clasificación:", clasificacion)
    print()