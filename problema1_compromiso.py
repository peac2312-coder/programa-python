"""
Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes.
Lenguaje: Python (paradigma estructurado).
"""


def clasificar_compromiso(duracion, clics):
    """Recibe la duración (segundos) y el número de clics de una sesión
    y retorna la clasificación: "Alto", "Bajo" o "Medio"."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    """Recorre la matriz y muestra el ID del cliente con su clasificación."""
    print("=" * 40)
    print("INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID del cliente':<18}{'Compromiso'}")
    print("-" * 40)
    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<18}{nivel}")
    print("=" * 40)


# Matriz de datos: [ID del cliente, Duración (segundos), Número de clics]
sesiones = [
    [101, 240, 12],   # Alto
    [102, 45, 10],    # Bajo (duración < 60)
    [103, 120, 5],    # Medio
    [104, 200, 2],    # Bajo (clics < 3)
    [105, 181, 9],    # Alto (límite superior)
    [106, 90, 8],     # Medio
]

mostrar_informe(sesiones)
