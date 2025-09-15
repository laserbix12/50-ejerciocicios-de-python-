# Validador de contraseñas
contraseña = "mi clave es laserbix 12345"
longitud_minima = 8  # Mínimo de caracteres

print("Contraseña a validar:", contraseña)
print("Longitud de la contraseña:", len(contraseña))

# Validar longitud
if len(contraseña) >= longitud_minima:
    print(" La contraseña tiene la longitud correcta")
else:
    print(" La contraseña es demasiado corta")

# Validar si todo está en minúsculas
if contraseña.islower():  # Si todo está en minúsculas
    print("La contraseña está toda en minúsculas, agrega mayúsculas")
else:
    print(" La contraseña no está completamente en minúsculas")
