# Script para validar el tipo de ACL IPv4

try:
    # Solicitar el número y convertirlo a entero
    acl_num = int(input("Ingrese el número de la ACL IPv4: "))

    # Lógica de decisión para los rangos
    if (1 <= acl_num <= 99) or (1300 <= acl_num <= 1999):
        print(f"El número {acl_num} corresponde a una ACL Estándar.")
    elif (100 <= acl_num <= 199) or (2000 <= acl_num <= 2699):
        print(f"El número {acl_num} corresponde a una ACL Extendida.")
    else:
        print(f"El número {acl_num} no corresponde a una lista de acceso.")

except ValueError:
    # Manejo de error si no ingresan un número
    print("Error: Por favor, ingrese solo números enteros.")
