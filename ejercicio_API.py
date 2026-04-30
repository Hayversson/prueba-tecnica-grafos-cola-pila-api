def clean_data(data):

    if isinstance(data, dict):
        cleaned = {}
        for key, value in data.items(): #items permite iterar sobre las claves y valores del diccionario
            if "__" not in key:
                cleaned[key] = clean_data(value)
        return cleaned
    # Si es una lista, aplicar limpieza a cada elemento
    elif isinstance(data, list):
        return [clean_data(item) for item in data]
    else:
        return data


def process_data(api_response):
    # Parte C – Limpieza
    cleaned_data = clean_data(api_response)

    # Parte A – Filtrado
    filtered = [
        item for item in cleaned_data
        if item.get("role") == "intern" and item.get("score", 0) >= 80
    ]

    # Parte B – Transformación
    transformed = []

    for item in filtered:
        new_item = {
            "id": item["id"],
            "name": item["name"]
        }
        transformed.append(new_item)

    return transformed


# Prueba de simulación de respuesta de la API
api_response = [
    {"id":1,"name":"Ana","role":"intern","score":85,"__key__":"x"},
    {"id":2,"name":"Luis","role":"dev","score":60,"__key__":"y"},
    {"id":3,"name":"Sara","role":"intern","score":92,"meta":{"__key__":"z"}}
]

# Ejecutar proceso
result = process_data(api_response)

print(result)