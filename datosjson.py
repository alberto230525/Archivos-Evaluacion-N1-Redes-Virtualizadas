import json

# Nombre del archivo a abrir
nombre_archivo = 'myfile.json'

try:
    # 1. Abrir el archivo y asignarlo a 'json_file'
    with open(nombre_archivo, 'r') as json_file:

        # 2. Cargar el JSON en 'ourjson' (json.load para archivos)
        ourjson = json.load(json_file)

    # 3. Imprimir los valores solicitados
    # Usamos .get() para evitar un error si la clave no existe
    token = ourjson.get('token', 'TOKEN_NO_ENCONTRADO')
    tiempo_exp = ourjson.get('expires_in', 'TIEMPO_NO_ENCONTRADO')

    print(f"El valor del token respectivo es: {token}")
    print(f"Quedan {tiempo_exp} segundos antes que caduque.")

except FileNotFoundError:
    print(f"Error: El archivo '{nombre_archivo}' no fue encontrado.")
except json.JSONDecodeError:
    print(f"Error: El archivo '{nombre_archivo}' no es un JSON válido.")
