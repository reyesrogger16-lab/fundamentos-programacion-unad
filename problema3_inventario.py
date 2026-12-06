"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (Código: 213022)
Evaluación Final POA - Fase 5 (Anexo 4 - Banco de Problemas)
Problema 3: Control de Inventario y Cálculo de Reabastecimiento
Autor: Rogger Stid Reyes Leon
"""


def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Determina la cantidad exacta de unidades a pedir para un artículo.

    Regla de negocio:
    - Si stock_actual < stock_minimo: retorna (stock_minimo - stock_actual).
    - Si stock_actual >= stock_minimo: retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_reporte_reabastecimiento(matriz_inventario: list) -> None:
    """
    Recorre la matriz de inventario y muestra el nombre de cada artículo
    junto con la cantidad exacta que debe ser solicitada.
    """
    print("=" * 72)
    print("       INFORME DE REABASTECIMIENTO DE INVENTARIO (PROBLEMA 3)")
    print("=" * 72)
    print(f"{'Código':<10} | {'Nombre del Artículo':<28} | {'Actual':>6} | {'Mínimo':>6} | {'A Pedir':>8}")
    print("-" * 72)

    total_unidades_pedir = 0
    articulos_criticos = 0

    for fila in matriz_inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        total_unidades_pedir += cantidad_pedir
        if cantidad_pedir > 0:
            articulos_criticos += 1

        print(
            f"{codigo:<10} | {nombre:<28} | {stock_actual:>6} | "
            f"{stock_minimo:>6} | {cantidad_pedir:>8}"
        )

    print("-" * 72)
    print(f"Total de artículos evaluados        : {len(matriz_inventario)}")
    print(f"Artículos que requieren pedido      : {articulos_criticos}")
    print(f"Total de unidades a solicitar       : {total_unidades_pedir}")
    print("=" * 72)

    print("\nLISTA RESUMIDA DE REABASTECIMIENTO:")
    for fila in matriz_inventario:
        nombre = fila[1]
        cantidad_pedir = calcular_cantidad_pedir(fila[2], fila[3])
        print(f" - {nombre}: {cantidad_pedir} unidades a solicitar")


def main() -> None:
    """
    Función principal que inicializa la matriz de inventario (mínimo 5 artículos)
    con el formato [Código, Nombre, Stock actual, Stock mínimo requerido]
    y ejecuta el proceso de evaluación.
    """
    inventario = [
        ["ART-101", "Teclado Mecánico USB", 8, 15],
        ["ART-102", "Mouse Óptico Inalámbrico", 25, 20],
        ["ART-103", "Monitor LED 24 Pulgadas", 4, 10],
        ["ART-104", "Cable Patch Cord Cat6 3m", 30, 30],
        ["ART-105", "Disco Sólido SSD 512GB", 6, 12],
        ["ART-106", "Memoria RAM DDR4 16GB", 14, 10],
    ]

    generar_reporte_reabastecimiento(inventario)


if __name__ == "__main__":
    main()