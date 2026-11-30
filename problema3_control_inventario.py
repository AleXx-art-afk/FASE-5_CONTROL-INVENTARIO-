# Fase 5 - Evaluación Final POA
# Problema 3: Control de inventario
# Curso: Fundamentos de Programación - UNAD

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Calcula las unidades necesarias para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_reporte(inventario):
    """Muestra el nombre de cada artículo y la cantidad que debe solicitarse."""
    print("\nREPORTE DE REABASTECIMIENTO")
    print("-" * 45)
    print(f"{'Artículo':<20}{'Cantidad a pedir':>20}")
    print("-" * 45)

    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<20}{cantidad:>20}")


def main():
    # Matriz: [código, nombre, stock actual, stock mínimo requerido]
    inventario = [
        ["A001", "Cuchillas", 12, 20],
        ["A002", "Talco", 18, 15],
        ["A003", "Shampoo", 6, 12],
        ["A004", "Capa", 8, 8],
        ["A005", "Navajas", 3, 10]
    ]

    generar_reporte(inventario)


if __name__ == "__main__":
    main()
