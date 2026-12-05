"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes
"""

# ---------------------------------------------------------------
# CONSTANTES (umbrales de la lógica de negocio)
# ---------------------------------------------------------------
DURACION_ALTA = 180   # segundos
CLICS_ALTO = 8
DURACION_BAJA = 60    # segundos
CLICS_BAJO = 3

# ---------------------------------------------------------------
# DATOS INICIALES: matriz [ID del Cliente, Duración (s), Clics]
# ---------------------------------------------------------------
sesiones = [
    ["C001", 240, 12],   # Alto
    ["C002", 45, 10],    # Bajo (duración < 60)
    ["C003", 200, 2],    # Bajo (clics < 3)
    ["C004", 120, 5],    # Medio
    ["C005", 300, 8],    # Medio (clics no es > 8)
    ["C006", 181, 9],    # Alto
]


# ---------------------------------------------------------------
# MÓDULO: función de clasificación
# ---------------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Medio' o 'Bajo' según duración y clics.

    Se evalúa primero 'Bajo' (condición con 'o') y luego 'Alto'
    (condición con 'y'). Ambas son mutuamente excluyentes, por lo
    que el orden no altera el resultado.
    """
    if duracion < DURACION_BAJA or clics < CLICS_BAJO:
        return "Bajo"
    elif duracion > DURACION_ALTA and clics > CLICS_ALTO:
        return "Alto"
    else:
        return "Medio"


# ---------------------------------------------------------------
# SALIDA: informe
# ---------------------------------------------------------------
def mostrar_informe(matriz):
    print("=" * 40)
    print(" INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<15}{'Compromiso':<15}")
    print("-" * 40)
    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{nivel:<15}")
    print("=" * 40)


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
if __name__ == "__main__":
    mostrar_informe(sesiones)
