def process_queue(operations):
    queue = []
    served = []

    for operation in operations:
        parts = operation.split(" ", 1)

        if parts[0] == "ENQUEUE":
            queue.append(parts[1])

        elif parts[0] == "DEQUEUE":
            if queue:  # Verificar si la cola no está vacía
                served.append(queue.pop(0))
            else:
                served.append(None)  # Comportamiento consistente si está vacía

    return served


# Pruebas
operations = [
    "ENQUEUE Ana maria",
    "ENQUEUE Luis",
    "DEQUEUE",
    "ENQUEUE Sara",
    "DEQUEUE",
    "DEQUEUE",
]

result = process_queue(operations)
print(result)
