# Agenda telefónica usando diccionario

# Creamos la agenda vacía
agenda = {}

# Ciclo para agregar contactos
while True:
    print("\n--- AGENDA ---")
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Ver todos los contactos")
    print("4. Salir")
    
    opcion = input("Elige una opción: ")

    if opcion == "1":
        # Agregar contacto
        nombre = input("Nombre: ")
        telefono = input("Teléfono: ")
        agenda[nombre] = telefono
        print("Contacto agregado con éxito.")

    elif opcion == "2":
        # Buscar contacto
        nombre = input("Nombre a buscar: ")
        if nombre in agenda:
            print("Teléfono de", nombre, ":", agenda[nombre])
        else:
            print("Ese contacto no está en la agenda.")

    elif opcion == "3":
        # Mostrar todos los contactos
        if agenda:
            print("\n--- Contactos guardados ---")
            for nombre, telefono in agenda.items():
                print(nombre, "->", telefono)
        else:
            print("La agenda está vacía.")

    elif opcion == "4":
        # Salir
        print("Saliendo de la agenda...")
        break

    else:
        print("Opción no válida, intenta de nuevo.")
