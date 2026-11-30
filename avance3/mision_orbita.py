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

# Columnas de DESTINOS: (nombre, dias); se usan para leer DESTINOS
DES_NOMBRE = 0
DES_DIAS = 1

# Columnas de ACTIVIDADES: (nombre, combustible, energía, provisiones, puntos); se usan para leer ACTIVIDADES
ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4

# Posición de cada recurso en las listas recursos, requeridos y consumo; se usan para leer los recursos
COMBUSTIBLE = 0
OXIGENO = 1
ENERGIA = 2
PROVISIONES = 3

# Columnas de la matriz bitacora: [numero, actividad, puntos]; se usan para leer la bitácora
BIT_NUMERO = 0
BIT_ACTIVIDAD = 1
BIT_PUNTOS = 2

# Columnas de la matriz historial: [numero, nombre, destino, resultado, puntos]; se usan para leer el historial
MIS_NUMERO = 0
MIS_NOMBRE = 1
MIS_DESTINO = 2
MIS_RESULTADO = 3
MIS_PUNTOS = 4


# Constantes de las fórmulas: valores fijos de consumo, reservas y margen.
# Están en mayúscula porque no cambian y así se evitan los números mágicos.
COMBUSTIBLE_POR_DIA = 8            # combustible que gasta la nave por día
RESERVA_COMBUSTIBLE = 10           # combustible extra de seguridad
OXIGENO_POR_TRIPULANTE = 2         # oxígeno por tripulante por día
RESERVA_OXIGENO = 5                # oxígeno de emergencia
TRAYECTOS_IDA_REGRESO = 2          # se calcula ida y regreso
ENERGIA_POR_DIA = 5                # energía que gasta la nave por día
ENERGIA_PARA_EXPLORACION = 10      # energía extra para explorar
PROVISIONES_POR_TRIPULANTE = 1     # provisiones por tripulante por día
RESERVA_PROVISIONES = 3            # provisiones adicionales
MARGEN_MINIMO = 10                 # margen de combustible para no mostrar advertencia


# Se usa función para mostrar los destinos disponibles; no recibe nada y no devuelve nada.
def mostrar_destinos():
    print("Destinos disponibles:")
    # Se usa ciclo for para recorrer DESTINOS, en cada vuelta destino es una fila (nombre, dias).
    # destino es una variable local de recorrido: en cada vuelta del for guarda una fila de la matriz DESTINOS.
    for destino in DESTINOS:
        # Se usa DES_NOMBRE para sacar el nombre de la fila (columna 0)
        # y DES_DIAS para sacar los días de viaje (columna 1).
        # Corchetes: "dame lo que está en la posición X" de la fila.
        print(destino[DES_NOMBRE], destino[DES_DIAS], "Dias")


# Se usa llamada temporal para probar la función, se borra después. Muetra todo lo de mostrar_destinos
mostrar_destinos()