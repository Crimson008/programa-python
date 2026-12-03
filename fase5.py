
# Problema 1 - Evaluación del nivel de compromiso de sesiones de clientes

def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Medio' o 'Bajo' según la duración (en segundos) y los clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def main():
    # Matriz de sesiones: [ID del Cliente, Duración (s), Número de clics]
    sesiones = [
        ["C001", 240, 12],
        ["C002", 45, 2],
        ["C003", 120, 5],
        ["C004", 200, 9],
        ["C005", 300, 7],
    ]

    # Informe
    print("INFORME DE COMPROMISO POR SESIÓN")
    print("-" * 40)
    print(f"{'ID Cliente':<12}{'Clasificación':<15}")
    print("-" * 40)

    for id_cliente, duracion, clics in sesiones:
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{clasificacion:<15}")
if __name__ == "__main__":
    main()

