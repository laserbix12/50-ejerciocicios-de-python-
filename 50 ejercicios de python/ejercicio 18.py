# Calculadora de calificaciones
notas = [6.8, 7.5, 8.9, 9.7, 5.5, 8.2, 7.8, 6.3]

print("Calificaciones del estudiante:")
print(notas)

# Estadísticas básicas
total_asignaturas = len(notas)
suma_total = sum(notas)  # sum() suma todos los elementos
promedio = suma_total / total_asignaturas
nota_maxima = max(notas)  # max() encuentra el mayor
nota_minima = min(notas)  # min() encuentra el menor

print(f"\n--- ESTADÍSTICAS ---")
print(f"Total de asignaturas: {total_asignaturas}")
print(f"Suma de todas las notas: {suma_total}")
print(f"Promedio: {promedio:.2f}")  # :.2f redondea a 2 decimales
print(f"Nota más alta: {nota_maxima}")
print(f"Nota más baja: {nota_minima}")

# Contar notas aprobadas (>= 7.0)
aprobadas = 0
for nota in notas:  # for recorre cada elemento
    if nota >= 7.0:
        aprobadas += 1

print(f"Materias aprobadas: {aprobadas} de {total_asignaturas}")
