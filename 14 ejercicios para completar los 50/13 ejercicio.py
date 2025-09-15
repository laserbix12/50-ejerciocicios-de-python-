# Inventario de una tienda usando diccionario

# Diccionario con productos y sus cantidades
inventario = {
    "Manzanas": 10,
    "Bananas": 20,
    "Naranjas": 15
}

# Mostrar inventario inicial
print("Inventario inicial:", inventario)

# Consultar la cantidad de un producto
print("Tenemos", inventario["Manzanas"], "manzanas en stock")

# Agregar un nuevo producto
inventario["Peras"] = 12
print("Inventario actualizado:", inventario)

# Vender productos (restar cantidad)
inventario["Bananas"] -= 5
print("Después de vender 5 bananas:", inventario)

# Reabastecer productos (sumar cantidad)
inventario["Naranjas"] += 10
print("Después de reabastecer 10 naranjas:", inventario)

# Mostrar inventario final con un recorrido
print("\n📦 Inventario final:")
for producto, cantidad in inventario.items():
    print(producto, "->", cantidad, "unidades")
