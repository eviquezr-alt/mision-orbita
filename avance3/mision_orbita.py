# ============================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV6
# Integrantes: Esteban Víquez Rodríguez
# Fecha: 29/11/2026        Versión: 1.0
# Descripción: Sistema integrado Misión Órbita.
# ============================================================

# Matriz fija (tupla de tuplas): cada fila es un destino con (nombre, dias) (FILA, COLUMNA)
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

# Columnas de DESTINOS: (nombre, dias). Se usan para leer DESTINOS
DES_NOMBRE = 0
DES_DIAS = 1

# Columnas de ACTIVIDADES: (nombre, combustible, energía, provisiones, puntos). Se usan para leer ACTIVIDADES
ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4

# Posición de cada recurso en las listas recursos, requeridos y consumo. Se usan para leer los recursos
COMBUSTIBLE = 0
OXIGENO = 1
ENERGIA = 2
PROVISIONES = 3

# Columnas de la matriz bitacora: [numero, actividad, puntos]. Se usan para leer la bitácora
BIT_NUMERO = 0
BIT_ACTIVIDAD = 1
BIT_PUNTOS = 2

# Columnas de la matriz historial: [numero, nombre, destino, resultado, puntos]. Se usan para leer el historial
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


# Se usa función para mostrar los destinos disponibles. No recibe nada y no devuelve nada.
def mostrar_destinos():
    print("Destinos disponibles:")
    # Se usa contador para numerar las opciones del menú. Empieza en 1 porque el usuario cuenta desde 1.
    numero_opcion = 1
    # Se usa ciclo for para recorrer DESTINOS. En cada vuelta destino es una fila (nombre, dias).
    # destino es una variable local de recorrido: en cada vuelta del for guarda una fila de la matriz DESTINOS.
    for destino in DESTINOS:
        # Se usa DES_NOMBRE para sacar el nombre de la fila (columna 0)
        # y DES_DIAS para sacar los días de viaje (columna 1).
        # Corchetes: "dame lo que está en la posición X" de la fila.
        # Se usa + para pegar textos sin espacios y str() para convertir los números en texto.
        print(str(numero_opcion) + ". " + destino[DES_NOMBRE] + " (" + str(destino[DES_DIAS]) + " días)")
        # Se suma 1 al contador para el siguiente destino.
        numero_opcion = numero_opcion + 1


# Se usa función para pedir la cantidad disponible de cada recurso. Devuelve la lista recursos.
def leer_recursos():
    # Se usa lista vacía (la bolsa con corchetes) para guardar las cantidades en el orden de RECURSOS.
    recursos = []
    # Se usa ciclo for para recorrer RECURSOS. En cada vuelta nombre_recurso es un texto como "oxígeno".
    for nombre_recurso in RECURSOS:
        # Se usa input para preguntar e int para convertir la respuesta en número.
        cantidad = int(input("Cantidad disponible de " + nombre_recurso + ": "))
        # Se usa append para meter la cantidad al final de la bolsa.
        recursos.append(cantidad)
    # Se devuelve la bolsa llena. El return va fuera del for para que pregunte los 4 recursos.
    return recursos

# Se usa función para calcular cuánto se necesita de cada recurso. Recibe los días de viaje
# y los tripulantes y devuelve la lista requeridos en el orden de RECURSOS.
def calcular_requeridos(dias_viaje, tripulantes):
    # Se usa lista vacía (la bolsa) para guardar los recursos requeridos.
    requeridos = []
    # Se usan las fórmulas del avance 1 con constantes para no usar números mágicos.
    # Se multiplica por TRAYECTOS_IDA_REGRESO porque se cuenta la ida y el regreso.
    combustible_requerido = dias_viaje * COMBUSTIBLE_POR_DIA * TRAYECTOS_IDA_REGRESO + RESERVA_COMBUSTIBLE
    oxigeno_requerido = dias_viaje * OXIGENO_POR_TRIPULANTE * TRAYECTOS_IDA_REGRESO * tripulantes + RESERVA_OXIGENO
    energia_requerida = dias_viaje * ENERGIA_POR_DIA * TRAYECTOS_IDA_REGRESO + ENERGIA_PARA_EXPLORACION
    provisiones_requeridas = dias_viaje * tripulantes * PROVISIONES_POR_TRIPULANTE * TRAYECTOS_IDA_REGRESO + RESERVA_PROVISIONES
    # Se usa append para meter cada resultado en la bolsa en el orden de RECURSOS
    # (combustible, oxígeno, energía, provisiones). Así requeridos[OXIGENO] es el oxígeno.
    requeridos.append(combustible_requerido)
    requeridos.append(oxigeno_requerido)
    requeridos.append(energia_requerida)
    requeridos.append(provisiones_requeridas)
    # Se devuelve la bolsa llena. Es el único return y va al final.
    return requeridos

# Se usa función para mostrar la ficha de la misión antes de despegar.
# Recibe 6 datos (parámetros) y no devuelve nada, solo muestra.
def mostrar_resumen(nombre_mision, nombre_destino, dias_viaje, tripulantes, disponibles, requeridos):
    # Muestra el nombre de la misión. Ejemplo: Misión: Explorador I
    print("Misión:", nombre_mision)
    # Muestra a dónde va la nave. Ejemplo: Destino: Luna
    print("Destino:", nombre_destino)
    # Muestra cuántos días dura el viaje de ida. Ejemplo: Duración del viaje de ida: 3 días
    print("Duración del viaje de ida:", dias_viaje, "días")
    # Muestra cuántas personas van. Ejemplo: Tripulantes: 2
    print("Tripulantes:", tripulantes)
    # Se usa for con range para pasar por las posiciones 0, 1, 2, 3, una por recurso.
    # range(len(RECURSOS)) cuenta cuántos recursos hay en la tupla RECURSOS (arriba en las constantes) y da 0, 1, 2, 3.
    # i es el número de fila: 0 combustible, 1 oxígeno, 2 energía, 3 provisiones.
    for i in range(len(RECURSOS)):
        # El nombre lo busca en la tupla RECURSOS (constante de arriba) en la posición i y lo pone con mayúscula.
        # La cantidad la busca en la lista disponibles (parámetro que llega de leer_recursos) en la misma posición i.
        # Ejemplo con i = 0: Combustible: disponible 70
        print(RECURSOS[i].capitalize() + ":", "disponible", disponibles[i], "| requerido", requeridos[i])

    # Se calcula cuánto combustible sobra: lo que hay menos lo que se necesita.
    # disponibles[COMBUSTIBLE] es el combustible que HAY (viene de leer_recursos).
    # requeridos[COMBUSTIBLE] es el combustible que SE NECESITA (viene de calcular_requeridos).
    # Ejemplo: 60 - 58 = 2, entonces margen vale 2.
    margen = disponibles[COMBUSTIBLE] - requeridos[COMBUSTIBLE]
    # Se muestra cuánto sobra. Ejemplo: Margen adicional de combustible: 2 unidades
    print("Margen adicional de combustible:", margen, "unidades")
    # Se usa if para decidir: si sobra menos que MARGEN_MINIMO (10), se avisa.
    # Es como la luz de la gasolina del carro: solo se enciende si queda poquito.
    if margen < MARGEN_MINIMO:
        # Solo se muestra si la condición se cumple. Con margen 12 no sale, con margen 2 sí.
        print("Advertencia: el margen adicional de combustible es bajo.")


# Se usa función para decidir si la nave puede despegar.
# Recibe lo que hay (disponibles, viene de leer_recursos) y lo que se necesita
# (requeridos, viene de calcular_requeridos). Devuelve True si puede despegar o False si no.
def autorizar_lanzamiento(disponibles, requeridos):
    # Se usa variable de control que empieza en True: se cree que sí puede despegar
    # hasta encontrar un recurso que no alcance. Es como el guarda del aeropuerto
    # que deja pasar mientras todos los papeles estén bien.
    autorizada = True
    # Se usa for con range para revisar los 4 recursos uno por uno (posiciones 0, 1, 2, 3).
    for i in range(len(RECURSOS)):
        # Se pregunta si lo que hay es menos que lo que se necesita de ese recurso.
        # Ejemplo: oxígeno 28 < 29, entonces no alcanza.
        if disponibles[i] < requeridos[i]:
            # Si un solo recurso no alcanza, la nave ya no puede despegar.
            autorizada = False
    # Se devuelve la respuesta. El return va fuera del for para revisar primero los 4 recursos.
    return autorizada


# Componente B: Viaje de ida

# Se usa función para calcular lo que gasta la nave en un solo día de viaje.
# Recibe la cantidad de tripulantes y devuelve la lista consumo en el orden de RECURSOS.
def calcular_consumo_diario(tripulantes):
    # Se usa lista vacía (la bolsa) para guardar el consumo de un día.
    consumo = []
    # El combustible y la energía son iguales sin importar cuántos viajan.
    # El oxígeno y las provisiones se multiplican por tripulantes porque cada persona respira y come.
    consumo.append(COMBUSTIBLE_POR_DIA)                        # posición 0: combustible
    consumo.append(OXIGENO_POR_TRIPULANTE * tripulantes)       # posición 1: oxígeno
    consumo.append(ENERGIA_POR_DIA)                            # posición 2: energía
    consumo.append(PROVISIONES_POR_TRIPULANTE * tripulantes)   # posición 3: provisiones
    # Se devuelve la bolsa llena. Es el único return y va al final.
    return consumo

# Se usa función para hacer el viaje de ida por descuento directo.
# Recibe los recursos (lo que hay), los días de viaje y los tripulantes.
# Devuelve la lista recursos con lo que queda al llegar.
def viajar_al_destino(recursos, dias_viaje, tripulantes):
    # Se llama a calcular_consumo_diario para saber lo que se gasta en un día.
    consumo = calcular_consumo_diario(tripulantes)
    # Se usa for con range para pasar por los 4 recursos (posiciones 0, 1, 2, 3).
    for i in range(len(RECURSOS)):
        # A cada recurso se le resta el gasto de un día por los días del viaje.
        # Ejemplo combustible: 70 - 8 * 3 = 46
        recursos[i] = recursos[i] - consumo[i] * dias_viaje
    # Se devuelve la lista actualizada. El return va fuera del for para restar los 4.
    return recursos


# Se usa función para mostrar cuánto queda de cada recurso. No devuelve nada, solo muestra.
def mostrar_recursos(recursos):
    print("Recursos restantes:")
    # Se usa for con range para pasar por los 4 recursos.
    for i in range(len(RECURSOS)):
        # El nombre sale de la tupla RECURSOS con mayúscula y la cantidad de la lista recursos.
        # Ejemplo: - Combustible: 46 unidades
        print("- " + RECURSOS[i].capitalize() + ":", recursos[i], "unidades")


# Componente C: Exploración con bitácora

# Se usa función para mostrar el menú de actividades. No recibe nada y no devuelve nada.
def mostrar_menu_actividades():
    # Se usa contador para numerar las opciones. Empieza en 1 porque el usuario cuenta desde 1.
    numero_opcion = 1
    # Se usa for para recorrer la matriz ACTIVIDADES. En cada vuelta actividad es una fila.
    for actividad in ACTIVIDADES:
        # Se usa ACT_NOMBRE para sacar solo el nombre de la fila. Ejemplo: 1. Analizar terreno
        print(str(numero_opcion) + ". " + actividad[ACT_NOMBRE])
        # Se suma 1 al contador para la siguiente actividad.
        numero_opcion = numero_opcion + 1
    # Al salir del for el contador ya vale 5 (cantidad de actividades + 1).
    # Así se muestra la opción de terminar sin usar un número mágico.
    print(str(numero_opcion) + ". Finalizar exploración")

def contar_actividad(bitacora, nombre_actividad):
    cantidad = 0
    for fila in bitacora:
        if fila[BIT_ACTIVIDAD] == nombre_actividad:
            cantidad = cantidad + 1
    return cantidad

def calcular_puntos(bitacora):
    total = 0
    for fila in bitacora:
        total = total + fila[BIT_PUNTOS]
    return total

# Se usa función para mostrar el informe al terminar la exploración. No devuelve nada.
def mostrar_resumen_exploracion(bitacora, recursos):
    print("Actividades realizadas:", len(bitacora))
    print("Muestras recolectadas:", contar_actividad(bitacora, "Recolectar muestra"))
    print("Puntos científicos:", calcular_puntos(bitacora))
    mostrar_recursos(recursos)

# El usuario cuenta desde 1 y Python desde 0. Esta constante hace ese ajuste.
AJUSTE_POSICION = 1
# Se usa función para la exploración en el destino. Recibe los recursos y devuelve la bitácora.
def explorar(recursos):
    bitacora = []
    opcion_finalizar = len(ACTIVIDADES) + AJUSTE_POSICION
    seguir_explorando = True
    while seguir_explorando:
        mostrar_menu_actividades()
        opcion = int(input("Seleccione una actividad: "))
        if opcion >= AJUSTE_POSICION and opcion < opcion_finalizar:
            print("Parte 2: aquí se hace la actividad")
        elif opcion == opcion_finalizar:
            print("Exploración finalizada por la tripulación.")
            seguir_explorando = False
        else:
            print("Opción no válida.")
    return bitacora


























