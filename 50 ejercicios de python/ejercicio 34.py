from collections import Counter
import heapq

class NodoHuffman:
    """Nodo para el árbol de codificación Huffman"""
    def __init__(self, char, freq, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq


def comprimir_repeticion_simple(texto):
    """
    Compresión simple: reemplaza secuencias repetidas
    Ejemplo: "aaaa" -> "4a"
    """
    if not texto:
        return ""

    resultado = []
    contador = 1
    anterior = texto[0]

    for i in range(1, len(texto)):
        if texto[i] == anterior:
            contador += 1
        else:
            if contador > 1:
                resultado.append(f"{contador}{anterior}")
            else:
                resultado.append(anterior)
            anterior = texto[i]
            contador = 1

    # Agregar el último grupo
    if contador > 1:
        resultado.append(f"{contador}{anterior}")
    else:
        resultado.append(anterior)

    return "".join(resultado)


# Ejemplo de uso
texto = "aaabbccccdaa"
print("Texto original:", texto)
print("Texto comprimido:", comprimir_repeticion_simple(texto))
