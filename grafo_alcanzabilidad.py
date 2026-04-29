def isReachable(edges, start, target):
    # Crear el grafo como lista de adyacencia
    graph = {}

    # Uso de strip en caso de que haya espacios en blanco en los nodos
    start = start.strip()  
    target = target.strip()

    # Desempaquetar cada arista en source y destination
    for source, destination in edges:
        source = source.strip()
        destination = destination.strip()

        if source not in graph:
            graph[source] = []
        graph[source].append(destination)

    # Inicialización que almacena nodos visitados para evitar visitar nodos repetidos
    visited = set()

    # Función DFS (búsqueda en profundidad)
    def dfs(node):
        # Si encontramos el objetivo
        if node == target:
            return True

        # Marcar nodo como visitado
        visited.add(node)

        # Recorrer vecinos (si al terminar el for no se encuentra el objetivo, se regresa False de dfs)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                if dfs(neighbor):  # uso de funcion recursiva
                    return True

        return False

    return dfs(start)


# Pruebas (Lista de aristas para crear grafo)
edges = [["A", "B"], ["B", "C"], ["A", "D"]]

print(isReachable(edges, "A", "C"))  # True
print(isReachable(edges, "D", "C"))  # False
print(isReachable(edges, "C", "A"))  # False

print(
    isReachable(edges, "B", "A")
)  # False  adicional para probar que no es bidireccional
