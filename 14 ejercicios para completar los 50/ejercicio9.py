# Agenda con tuplas

# Creamos una lista vacía para guardar las tuplas
agenda = []

# Ciclo para manejar la agenda
while True:
    print("\n--- AGENDA (con tuplas) ---")
    print("1. Agregar contacto")
    print("2. Ver todos los contactos")
    print("3. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        # Agregar contacto como tupla
        nombre = input("Nombre: ")
        telefono = input("Teléfono: ")
        contacto = (nombre, telefono)  # Creamos la tupla
        agenda.append(contacto)        # La guardamos en la lista
        print("Contacto agregado con éxito.")

    elif opcion == "2":
        # Mostrar todos los contactos
        if agenda:
            print("\n--- Contactos guardados ---")
            for contacto in agenda:
                print("Nombre:", contacto[0], "| Teléfono:", contacto[1])
        else:
            print("La agenda está vacía.")

    elif opcion == "3":
        # Salir
        print("Saliendo de la agenda...")
        break

    else:
        print("Opción no válida, intenta de nuevo.")
