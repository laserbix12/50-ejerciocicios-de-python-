def busqueda_lineal(lista, objetivo):
    """
    Búsqueda lineal: recorre la lista elemento por elemento.
    Retorna la posición y el número de comparaciones.
    """
    comparaciones = 0
    for i, valor in enumerate(lista):
        comparaciones += 1
        if valor == objetivo:
            return i, comparaciones
    return -1, comparaciones


def busqueda_binaria(lista, objetivo):
    """
    Búsqueda binaria: divide la lista a la mitad en cada paso.
    Retorna la posición y el número de comparaciones.
    """
    izquierda, derecha = 0, len(lista) - 1
    comparaciones = 0

    while izquierda <= derecha:
        comparaciones += 1
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio, comparaciones
        elif lista[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1

    return -1, comparaciones


# Probando las búsquedas
numeros_ordenados = [11, 22, 25, 34, 44, 55, 66, 77, 88, 99]
buscar = 55

print("COMPARACIÓN DE ALGORITMOS DE BÚSQUEDA")
print("=" * 45)
print("Lista ordenada:", numeros_ordenados)
print(f"Elemento a buscar: {buscar}")

# Búsqueda binaria
print("\n1. BÚSQUEDA BINARIA:")
print("-" * 25)
posicion_binaria, comparaciones_binarias = busqueda_binaria(numeros_ordenados, buscar)
if posicion_binaria != -1:
    print(f"Elemento encontrado en posición {posicion_binaria}")
print(f"Comparaciones realizadas: {comparaciones_binarias}")

# Búsqueda lineal
print("\n2. BÚSQUEDA LINEAL:")
print("-" * 25)
posicion_lineal, comparaciones_lineales = busqueda_lineal(numeros_ordenados, buscar)
if posicion_lineal != -1:
    print(f"Elemento encontrado en posición {posicion_lineal}")
print(f"Comparaciones realizadas: {comparaciones_lineales}")

print("\n Conclusión:")
if comparaciones_binarias < comparaciones_lineales:
    print("La búsqueda binaria fue más eficiente en comparaciones ✅")
else:
    print("La búsqueda lineal fue más eficiente (esto ocurre en listas muy pequeñas) ⚠️")
