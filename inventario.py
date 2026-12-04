# Nombre del estudiante: Yamile Vásquez
# Grupo: 213022_602
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
#
# Fase 5 - Evaluación Final POA
# Problema 3: Control de inventario y reabastecimiento de artículos

inventario = [
    ["A001", "Cuaderno", 3, 10],
    ["A002", "Lapicero", 10, 10],
    ["A003", "Borrador", 15, 10],
    ["A004", "Regla", 2, 8],
    ["A005", "Marcador", 20, 12],
]


def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


print("INFORME DE REABASTECIMIENTO")
for fila in inventario:
    cantidad = calcular_pedido(fila[2], fila[3])
    print(fila[1], "-> cantidad a pedir:", cantidad)
    
