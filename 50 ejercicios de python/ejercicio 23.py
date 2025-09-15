# Analizador de texto

def contar_palabras(texto):
    """Cuenta cuántas palabras hay en un texto"""
    palabras = texto.split()  # split() divide el texto en palabras
    return len(palabras)

def contar_caracteres(texto, incluir_espacios=True):
    """Cuenta los caracteres del texto"""
    if incluir_espacios:
        return len(texto)
    else:
        return len(texto.replace(" ", ""))  # replace() quita los espacios

def encontrar_palabra_mas_larga(texto):
    """Encuentra la palabra más larga en el texto"""
    palabras = texto.split()
    palabra_larga = ""
    for palabra in palabras:
        if len(palabra) > len(palabra_larga):
            palabra_larga = palabra
    return palabra_larga

def es_palindromo(texto):
    """Verifica si un texto es palíndromo (se lee igual al revés)"""
    # Convertir a minúsculas y quitar espaci
