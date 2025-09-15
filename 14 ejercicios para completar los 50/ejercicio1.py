# Usamos un ciclo for para calcular el área de varios triángulos
for i in range(1, 6):  # Se repetirá 5 veces
    base = i * 2       # La base aumenta de 2 en 2
    altura = i + 3     # La altura aumenta sumando 3
    area = (base * altura) / 2  # Fórmula del área
    
    print("Triángulo", i)
    print("Base:", base)
    print("Altura:", altura)
    print("Área:", area)
    print("-" * 30)  # Línea separadora
