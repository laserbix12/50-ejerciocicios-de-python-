# Validador de contraseñas
contraseña = "laserbix12345" 
longitud_minima = 8  # Mínimo de caracteres

print("Contraseña a validar:", contraseña)
print("Longitud de la contraseña:", len(contraseña))

if len(contraseña) >= longitud_minima:
    print("✔ La contraseña tiene la longitud correcta")
else:
    print("✘ La contraseña es demasiado corta")

if contraseña.islower():
    print("✘ La contraseña no puede estar toda en minúsculas")
elif contraseña.isupper():
    print("✘ La contraseña no puede estar toda en mayúsculas")
else:
    print("✔ La contraseña tiene una combinación de mayúsculas y minúsculas")