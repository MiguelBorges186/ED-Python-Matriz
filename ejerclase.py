import numpy as np
import pandas as pd
import time


num_alumnos = 100000
num_materias = 10000

# Calificaciones aleatorias entre 0 y 100
matriz1 = np.random.randint(0, 101, size=(num_alumnos, num_materias))

# Imprimir encabezado
print("Alumno\t", "\t".join([f"Materia {i+1}" for i in range(num_materias)]))
print("-"*70)

# Imprimir todos los alumnos
for i in range(num_alumnos):
    print(f"Alumno {i+1}\t", "\t".join(map(str, matriz1[i])))

# Guardar en CSV
df = pd.DataFrame(matriz1, columns=[f"Materia {i+1}" for i in range(num_materias)])
df.index = [f"Alumno {i+1}" for i in range(num_alumnos)]
df.to_csv("calificaciones.csv", index=True)
print("\n✅ Archivo 'calificaciones.csv' creado con todos los alumnos y materias\n")


def buscar_forma1(matriz, alumno, materia):
    return matriz[alumno-1, materia-1]

def buscar_forma2(matriz, alumno, materia):
    return matriz[materia-1, alumno-1]

def medir_tiempo(matriz, func, alumno, materia, repeticiones):
    inicio = time.time()
    for _ in range(repeticiones):
        _ = func(matriz, alumno, materia)
    fin = time.time()
    return fin - inicio


pruebas = [
    (1000, 100),
    (10000, 500),
    (100000, 1000),
]

repeticiones = 10000
alumno_objetivo = 321
materia_objetivo = 5

print(f"{'Alumnos':<10}{'Materias':<10}{'Tiempo Forma 1':<20}{'Tiempo Forma 2':<20}")
print("-"*60)

for alumnos, materias in pruebas:
    # Generar matrices
    matriz1 = np.random.randint(0, 101, size=(alumnos, materias))
    matriz2 = np.random.randint(0, 101, size=(materias, alumnos))

    # Medir tiempos
    t1 = medir_tiempo(matriz1, buscar_forma1, alumno_objetivo, materia_objetivo, repeticiones)
    t2 = medir_tiempo(matriz2, buscar_forma2, alumno_objetivo, materia_objetivo, repeticiones)

    # Mostrar fila en la tabla
    print(f"{alumnos:<10}{materias:<10}{t1:<20.6f}{t2:<20.6f}")
