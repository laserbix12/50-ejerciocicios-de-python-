# Ejercicio con tuplas

# Creamos una tupla con los datos de una persona
persona = ("Michaell Pulido", 17, "Bogotá", "Estudiante")

# Mostramos la tupla completa
print("Datos completos:", persona)

# Accedemos a cada elemento de la tupla por su posición
print("Nombre:", persona[0])
print("Edad:", persona[1])
print("Ciudad:", persona[2])
print("Ocupación:", persona[3])

# Ejemplo: Cambiar datos con una nueva tupla
nueva_persona = (persona[0], 18, persona[2], persona[3])
print("Persona actualizada:", nueva_persona)
