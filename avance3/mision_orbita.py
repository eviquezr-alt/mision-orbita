# ============================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV6
# Integrantes: Esteban Víquez Rodríguez
# Fecha: 29/11/2026        Versión: 1.0
# Descripción: Sistema integrado Misión Órbita.
# ============================================================

# Matriz fija (tupla de tuplas): cada fila es un destino con (nombre, dias)(FILA, COLUMNA)
# Es tupla para que los destinos no cambien durante el programa.
DESTINOS = (("Luna", 3), ("Marte", 5), ("Europa", 7))


# Matriz fija (tupla de tuplas) con las actividades de exploración.
# Cada actividad: (nombre, combustible, energía, provisiones, puntos)
ACTIVIDADES = (("Analizar terreno", 0, 8, 0, 10),
               ("Recolectar muestra", 0, 12, 2, 20),
               ("Realizar observación", 0, 5, 0, 8),
               ("Sobrevolar la zona", 15, 3, 0, 25))

# Se usa tupla simple para medir el combustible, oxigeno, energia y provisiones 
RECURSOS = ("combustible", "oxígeno", "energía", "provisiones")
# Se usa tupla simple para medir el oxigeno, energia y provisiones
RECURSOS_VITALES = ("oxígeno", "energía", "provisiones")
# Se usa tupla simple para decir los resultados
RESULTADOS = ("Regreso exitoso", "Regreso interrumpido", "Tripulación varada",
              "No autorizada", "No planificada")

# Columnas de DESTINOS: (nombre, dias)
DES_NOMBRE = 0 
DES_DIAS = 1

# Columnas de ACTIVIDADES: (nombre, combustible, energía, provisiones, puntos)
ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4