nombre = input("Ingresa un nombre: ")
longitud = len(nombre) + 2  # Sumamos 2 para los asteriscos de los lados

print("*" * longitud)       # Borde superior
print("*" + nombre + "*")   # Nombre con marcos laterales
print("*" * longitud)       # Borde inferior