# Problema 3

inventario = [
    [1, "Teclado", 5, 10],
    [2, "Mouse", 15, 10],
    [3, "Monitor", 3, 8],
    [4, "USB", 20, 15],
    [5, "Audífonos", 2, 5]
]


def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


print("LISTA DE PEDIDOS")
print("-----------------")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    pedido = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a pedir:", pedido)
    print()