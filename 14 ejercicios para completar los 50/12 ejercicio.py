# Ejercicio con diccionario

# Creamos un diccionario con contactos
agenda = {
    "Juan": "3101234567",
    "Michaell": "3209876543",
    "Laura": "3005551212"
}

# Mostramos toda la agenda
print("Agenda completa:", agenda)

# Consultamos el número de un contacto
print("El número de Michaell es:", agenda["Michaell"])

# Agregamos un nuevo contacto
agenda["David"] = "3112223344"
print("Agenda actualizada:", agenda)

# Eliminamos un contacto
del agenda["Juan"]
print("Agenda después de eliminar a Juan:", agenda)

# Recorremos la agenda mostrando cada contacto
print("\nLista de contactos:")
for nombre, telefono in agenda.items():
    print(nombre, "->", telefono)
