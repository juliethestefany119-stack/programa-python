# Problema 2

productos = [
    ["Hamburguesa", "Comida", 25000],
    ["Pizza", "Comida", 30000],
    ["Jugo Natural", "Bebida", 8000],
    ["Gaseosa", "Bebida", 5000],
    ["Helado", "Postre", 12000],
    ["Pastel", "Postre", 18000]
]

categoria_objetivo = "Comida"
umbral_precio = 20000


def calcular_precio_final(categoria, precio):
    if categoria == categoria_objetivo and precio > umbral_precio:
        descuento = precio * 0.15
        return precio - descuento
    else:
        return precio


print("PROMOCIONES DEL MENÚ")
print("----------------------")

for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)
    print("Producto:", nombre)
    print("Precio base:", precio_base)
    print("Precio final:", precio_final)
    print()
    