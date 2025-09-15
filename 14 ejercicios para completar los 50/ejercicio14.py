# Tabla de multiplicar usando listas

# Pedimos un número al usuario
numero = int(input("¿De qué número quieres la tabla de multiplicar? "))

# Creamos una lista vacía
tabla = []

# Llenamos la lista con los resultados
for i in range(1, 11):
    tabla.append(numero * i)

# Mostramos la tabla completa
print(f"\n--- Tabla de multiplicar del {numero} ---")
for i in range(1, 11):
    print(f"{numero} x {i} = {tabla[i-1]}")

# También mostramos la lista directamente
print("\nLista con los resultados:", tabla)
