import random
import string

def generar_contraseña(longitud=8, incluir_mayusculas=True, incluir_numeros=True, incluir_simbolos=False):
    """
    Genera una contraseña aleatoria con las características especificadas
    """
    caracteres = string.ascii_lowercase  # letras minúsculas
    
    if incluir_mayusculas:
        caracteres += string.ascii_uppercase  # agregar mayúsculas
    if incluir_numeros:
        caracteres += string.digits  # agregar números 0-9
    if incluir_simbolos:
        caracteres += "!@#$%&*?"  # agregar algunos símbolos
    
    # Generar la contraseña
    contraseña = "".join(random.choice(caracteres) for _ in range(longitud))
    return contraseña


def evaluar_fortaleza(contraseña):
    """Evalúa qué tan fuerte es una contraseña"""
    puntos = 0
    comentarios = []

    # Longitud
    if len(contraseña) >= 12:
        puntos += 3
        comentarios.append(" Longitud excelente (12 o más caracteres)")
    elif len(contraseña) >= 8:
        puntos += 2
        comentarios.append(" Longitud adecuada (8+ caracteres)")
    else:
        comentarios.append(" Muy corta (mínimo 8 caracteres)")

    # Mayúsculas
    if any(c.isupper() for c in contraseña):
        puntos += 1
        comentarios.append(" Contiene mayúsculas")
    else:
        comentarios.append(" No contiene mayúsculas")

    # Números
    if any(c.isdigit() for c in contraseña):
        puntos += 1
        comentarios.append(" Contiene números")
    else:
        comentarios.append(" No contiene números")

    #
