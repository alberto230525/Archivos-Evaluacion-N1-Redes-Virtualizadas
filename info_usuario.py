# Script que solicita datos del usuario y los imprime

# Solicitar información
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
codigo_seccion = input("Ingrese su Código-sección: ")
sede = input("Ingrese su Sede: ")

# Imprimir la información recolectada en pantalla
print("\n--- Información Ingresada ---")
print(f"Nombre Completo: {nombre} {apellido}")
print(f"Código-Sección:  {codigo_seccion}")
print(f"Sede:             {sede}")
