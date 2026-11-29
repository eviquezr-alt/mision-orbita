# ============================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV6
# Integrantes: Esteban Víquez Rodríguez
# Fecha: 29/11/2026        Versión: 1.0
# Descripción: Sistema integrado Misión Órbita.
# ============================================================

# Lista de lugares que va la nave tupla, es para que no cambie el destino.
DESTINOS = (("Luna", 3), ("Marte", 5), ("Europa", 7))

# Cada actividad: (nombre, combustible, energía, provisiones, puntos)
ACTIVIDADES = (("Analizar terreno", 0, 8, 0, 10),
               ("Recolectar muestra", 0, 12, 2, 20),
               ("Realizar observación", 0, 5, 0, 8),
               ("Sobrevolar la zona", 15, 3, 0, 25))

# Se usa tupla para medir el combustible, oxigeno, energia y provisiones
RECURSOS = ("combustible", "oxígeno", "energía", "provisiones")
# Se usa tupla para medir el oxigeno, energia y provisiones
RECURSOS_VITALES = ("oxígeno", "energía", "provisiones")
# Se usa tupla para decir los resultados
RESULTADOS = ("Regreso exitoso", "Regreso interrumpido", "Tripulación varada",
              "No autorizada", "No planificada")