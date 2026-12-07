"""
Fase 5 - Evaluación Final POA
Fundamentos de Programación (213022) - UNAD
Problema 3: Reabastecimiento de inventario

Formato de cada fila de la matriz:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
"""

# ---------------------------------------------------------------
# Datos iniciales: matriz con 6 artículos (el enunciado pide mínimo 5)
# ---------------------------------------------------------------
inventario = [
    ["A001", "Teclado mecánico", 4, 10],
    ["A002", "Mouse inalámbrico", 15, 12],
    ["A003", "Monitor 24 pulgadas", 2, 5],
    ["A004", "Cable HDMI", 20, 20],
    ["A005", "Memoria USB 64GB", 7, 25],
    ["A006", "Disco duro externo", 9, 8],
]


# ---------------------------------------------------------------
# Módulo (función): calcula la cantidad exacta a pedir
# ---------------------------------------------------------------
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Retorna la cantidad a solicitar para un artículo.

    - Si stock_actual < stock_minimo  -> stock_minimo - stock_actual
    - Si stock_actual >= stock_minimo -> 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# ---------------------------------------------------------------
# Procedimiento: recorre la matriz y muestra el informe
# ---------------------------------------------------------------
def mostrar_informe(matriz):
    print("=" * 52)
    print("      INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 52)
    print(f"{'Artículo':<25}{'Cantidad a pedir':>20}")
    print("-" * 52)

    total_a_reabastecer = 0
    for fila in matriz:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<25}{cantidad:>20}")

        if cantidad > 0:
            total_a_reabastecer += 1

    print("-" * 52)
    print(f"Artículos que requieren reabastecimiento: {total_a_reabastecer}")


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
mostrar_informe(inventario)