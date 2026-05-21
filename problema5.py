# Problema 5

recursos = [
    ["Carlos", 8, 8, 9, 8, 10],
    ["Ana", 7, 8, 8, 7, 8],
    ["Luis", 10, 9, 8, 9, 10],
    ["Marta", 8, 8, 8, 8, 8]
]

def calcular_horas(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion

print("REPORTE DE HORAS")
print("-----------------")

for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:]

    total, clasificacion = calcular_horas(horas)

    print("Empleado:", nombre)
    print("Total horas:", total)
    print("Clasificación:", clasificacion)
    print()