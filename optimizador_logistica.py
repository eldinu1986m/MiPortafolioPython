import numpy as np

# Datos ficticios: Distancias entre puntos (ej: almacenes a clientes)
distancias = np.array([
    [0, 10, 15, 20],  # Desde almacén 0
    [10, 0, 8, 12],   # Desde almacén 1
    [15, 8, 0, 5],    # Desde almacén 2
    [20, 12, 5, 0]    # Desde almacén 3
])

COST_PER_KM = 0.5  # Costo por km (constante configurable)

def _validate_index(idx):
    if not (0 <= idx < distancias.shape[0]):
        raise IndexError(f"Índice fuera de rango: {idx}")

# Función para encontrar la ruta más barata (simple, sin algoritmos complejos)
def ruta_optima(origen: int, destino: int, costo_por_km: float = COST_PER_KM):
    _validate_index(origen)
    _validate_index(destino)
    distancia = float(distancias[origen, destino])
    costo = distancia * float(costo_por_km)
    return distancia, costo

def costos_para_destinos(origen: int, destinos, costo_por_km: float = COST_PER_KM):
    """
    Devuelve una lista de tuplas (destino, distancia, costo) y el costo total.
    'destinos' puede ser una lista/iterable de índices.
    """
    _validate_index(origen)
    destinos = np.asarray(destinos, dtype=int)
    if np.any((destinos < 0) | (destinos >= distancias.shape[0])):
        raise IndexError("Al menos un destino está fuera de rango")
    dists = distancias[origen, destinos].astype(float)
    costs = dists * float(costo_por_km)
    detalles = [(int(dest), float(d), float(c)) for dest, d, c in zip(destinos, dists, costs)]
    costo_total = float(costs.sum())
    return detalles, costo_total

if __name__ == "__main__":
    # Ejemplo de uso
    origen = 0  # Almacén inicial
    destino = 3  # Cliente final
    dist, costo = ruta_optima(origen, destino)
    print(f"Ruta de {origen} a {destino}: {dist} km, costo ${costo:.2f}")

    # Para múltiples rutas: optimiza para varios destinos
    destinos = [1, 2, 3]
    detalles, costos_totales = costos_para_destinos(origen, destinos)
    for dest, d, c in detalles:
        print(f" -> {origen} -> {dest}: {d} km, costo ${c:.2f}")
    print(f"Costo total para múltiples envíos: ${costos_totales:.2f}")