
# ============================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV6
# Integrantes: Esteban Víquez Rodríguez
# Fecha: 29/11/2026        Versión: 1.0
# Descripción: Sistema integrado Misión Órbita.
# ============================================================
 
# ============================================================
# CONSTANTES
# Qué son: valores que no cambian mientras corre el programa (por eso van en MAYÚSCULAS).
# Por qué: el enunciado (página 7) pide declararlas al inicio con estos nombres y valores.
# ============================================================
 
# Qué es: matriz fija (tupla de tuplas). Cada fila es un destino con (nombre, dias).
# Qué hace: guarda los 3 destinos y los días del viaje de ida a cada uno.
# Por qué es tupla: los destinos no deben cambiar durante el programa.
# De dónde viene: enunciado, página 7. La usan mostrar_destinos y ejecutar_mision.
DESTINOS = (("Luna", 3), ("Marte", 5), ("Europa", 7))    
 
# Qué es: matriz fija (tupla de tuplas). Cada fila es una actividad de exploración.
# Cada actividad: (nombre, combustible, energía, provisiones, puntos)
# Qué hace: guarda lo que gasta y los puntos que da cada actividad.
# De dónde viene: enunciado, páginas 7 y 11. La usan mostrar_menu_actividades y explorar.
ACTIVIDADES = (("Analizar terreno", 0, 8, 0, 10),
               ("Recolectar muestra", 0, 12, 2, 20),
               ("Realizar observación", 0, 5, 0, 8),
               ("Sobrevolar la zona", 15, 3, 0, 25))
 
# Qué es: tupla simple con los nombres de los 4 recursos de la nave.
# Por qué: todas las listas de recursos (recursos, requeridos y consumo) siguen este mismo orden.
# De dónde viene: enunciado, página 7.
RECURSOS = ("combustible", "oxígeno", "energía", "provisiones")
# Qué es: tupla simple con los recursos que mantienen viva a la tripulación (sin combustible).
# Por qué: se usa para calcular la supervivencia si la tripulación queda varada.
# De dónde viene: enunciado, páginas 7 y 13.
RECURSOS_VITALES = ("oxígeno", "energía", "provisiones")
# Qué es: tupla simple con las 5 formas en que puede terminar una misión.
# De dónde viene: enunciado, página 7. Se usa en el reporte final y el historial.
RESULTADOS = ("Regreso exitoso", "Regreso interrumpido", "Tripulación varada",
              "No autorizada", "No planificada")
 
# Qué son: constantes de posición de cada resultado dentro de la tupla RESULTADOS.
# Por qué: para escribir RESULTADOS[RES_EXITOSO] en vez de RESULTADOS[0] (sin números mágicos).
RES_EXITOSO = 0
RES_INTERRUMPIDO = 1
RES_VARADA = 2
RES_NO_AUTORIZADA = 3
RES_NO_PLANIFICADA = 4
 
# Qué es: constante de ajuste.
# Por qué: el usuario cuenta las opciones desde 1 y Python cuenta las posiciones desde 0.
# Se usa para no escribir un 1 suelto (número mágico). La usan explorar y ejecutar_mision.
AJUSTE_POSICION = 1
# Qué son: opciones del menú principal. Por qué: para no usar números sueltos al comparar la opción.
OPCION_PLANIFICAR = 1
OPCION_HISTORIAL = 2
OPCION_SALIR = 3
 
# Qué son: constantes de posición de las columnas de DESTINOS: (nombre, dias).
# Por qué: para escribir destino[DES_DIAS] en vez de destino[1] (sin números mágicos).
# De dónde viene: enunciado, página 7.
DES_NOMBRE = 0
DES_DIAS = 1
 
# Qué son: constantes de posición de las columnas de ACTIVIDADES.
# (nombre, combustible, energía, provisiones, puntos)
# De dónde viene: enunciado, página 7. Se usan en mostrar_menu_actividades y explorar.
ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4
 
# Qué son: constantes de posición de cada recurso en las listas recursos, requeridos y consumo.
# Por qué: para escribir recursos[OXIGENO] en vez de recursos[1].
# De dónde viene: enunciado, página 7.
COMBUSTIBLE = 0
OXIGENO = 1
ENERGIA = 2
PROVISIONES = 3
 
# Qué son: constantes de posición de las columnas de la matriz bitacora: [numero, actividad, puntos].
# De dónde viene: enunciado, página 7. Se usan en contar_actividad y calcular_puntos.
BIT_NUMERO = 0
BIT_ACTIVIDAD = 1
BIT_PUNTOS = 2
 
# Qué son: constantes de posición de las columnas de la matriz historial.
# [numero, nombre, destino, resultado, puntos]
# De dónde viene: enunciado, página 7. Se usan en el reporte y el historial.
MIS_NUMERO = 0
MIS_NOMBRE = 1
MIS_DESTINO = 2
MIS_RESULTADO = 3
MIS_PUNTOS = 4
 
# Qué son: constantes de las fórmulas (valores fijos de consumo, reservas y margen).
# Por qué: el enunciado (página 7) pide que los valores fijos de las fórmulas sean constantes.
# De dónde vienen los valores: fórmulas del avance 1 (página 9) y tabla de consumo por día (página 10).
COMBUSTIBLE_POR_DIA = 8            # combustible que gasta la nave por día
RESERVA_COMBUSTIBLE = 10           # combustible extra de seguridad
OXIGENO_POR_TRIPULANTE = 2         # oxígeno que gasta cada tripulante por día
RESERVA_OXIGENO = 5                # oxígeno de emergencia
TRAYECTOS_IDA_REGRESO = 2          # se cuenta el viaje de ida y el de regreso
ENERGIA_POR_DIA = 5                # energía que gasta la nave por día
ENERGIA_PARA_EXPLORACION = 10      # energía extra para explorar en el destino
PROVISIONES_POR_TRIPULANTE = 1     # provisiones que gasta cada tripulante por día
RESERVA_PROVISIONES = 3            # provisiones adicionales
MARGEN_MINIMO = 10                 # si sobra menos combustible que esto se muestra advertencia
 
 
# ============================================================
# Componente A: Preparación y autorización
# ============================================================
 
# Qué hace: muestra la lista de destinos numerada. Ejemplo: 1. Luna (3 días)
# Parámetros: ninguno. Devuelve: nada (solo muestra).
# De dónde viene: enunciado, página 9. La llama ejecutar_mision antes de pedir el destino.
def mostrar_destinos():
    print("Destinos disponibles:")
    # Qué es: contador. Por qué empieza en 1: el usuario cuenta las opciones desde 1.
    numero_opcion = 1
    # Qué es: ciclo for que recorre la matriz DESTINOS.
    # destino es una variable local de recorrido: en cada vuelta guarda una fila, por ejemplo ("Luna", 3).
    for destino in DESTINOS:
        # Qué hace: arma la línea con el número, el nombre (columna DES_NOMBRE) y los días (columna DES_DIAS).
        # Por qué se usa + y str(): + pega los textos sin espacios y str() convierte los números en texto.
        print(str(numero_opcion) + ". " + destino[DES_NOMBRE] + " (" + str(destino[DES_DIAS]) + " días)")
        # Qué hace: suma 1 al contador para el siguiente destino.
        numero_opcion = numero_opcion + 1
 
 
# Qué hace: pide al usuario la cantidad disponible de cada recurso.
# Parámetros: ninguno. Devuelve: la lista recursos, en el orden de RECURSOS.
# De dónde viene: enunciado, página 9. La llama ejecutar_mision cuando el destino es válido.
def leer_recursos():
    # Qué es: lista vacía. Por qué: se va llenando con una cantidad por cada recurso.
    recursos = []
    # Qué es: ciclo for que recorre la tupla RECURSOS. nombre_recurso es un texto como "oxígeno".
    for nombre_recurso in RECURSOS:
        # Qué hace: input pregunta al usuario e int convierte la respuesta en número entero.
        cantidad = int(input("Cantidad disponible de " + nombre_recurso + ": "))
        # Qué hace: append agrega la cantidad al final de la lista.
        recursos.append(cantidad)
    # Qué hace: devuelve la lista llena. Por qué va fuera del for: para pedir primero los 4 recursos.
    return recursos
 
 
# Qué hace: calcula cuánto se necesita de cada recurso para la misión completa (ida y regreso).
# Parámetros: dias_viaje (de la fila del destino elegido) y tripulantes (lo escribe el usuario).
# Devuelve: la lista requeridos, en el orden de RECURSOS.
# De dónde viene: fórmulas del avance 1, enunciado página 9. La llama ejecutar_mision.
def calcular_requeridos(dias_viaje, tripulantes):
    # Qué es: lista vacía donde se guardan los recursos requeridos.
    requeridos = []
    # Qué hace: aplica las fórmulas del enunciado con constantes (sin números mágicos).
    # Por qué se multiplica por TRAYECTOS_IDA_REGRESO: hay que llegar y volver.
    combustible_requerido = dias_viaje * COMBUSTIBLE_POR_DIA * TRAYECTOS_IDA_REGRESO + RESERVA_COMBUSTIBLE
    oxigeno_requerido = dias_viaje * OXIGENO_POR_TRIPULANTE * TRAYECTOS_IDA_REGRESO * tripulantes + RESERVA_OXIGENO
    energia_requerida = dias_viaje * ENERGIA_POR_DIA * TRAYECTOS_IDA_REGRESO + ENERGIA_PARA_EXPLORACION
    provisiones_requeridas = dias_viaje * tripulantes * PROVISIONES_POR_TRIPULANTE * TRAYECTOS_IDA_REGRESO + RESERVA_PROVISIONES
    # Qué hace: agrega cada resultado en el orden de RECURSOS.
    # Por qué en ese orden: así requeridos[OXIGENO] es el oxígeno.
    requeridos.append(combustible_requerido)     # posición 0: combustible
    requeridos.append(oxigeno_requerido)         # posición 1: oxígeno
    requeridos.append(energia_requerida)         # posición 2: energía
    requeridos.append(provisiones_requeridas)    # posición 3: provisiones
    # Qué hace: devuelve la lista. Es el único return y va al final.
    return requeridos
 
 
# Qué hace: muestra el resumen de la misión antes del lanzamiento.
# Parámetros: nombre_mision y tripulantes (los escribe el usuario), nombre_destino y dias_viaje
# (de la fila del destino), disponibles (de leer_recursos) y requeridos (de calcular_requeridos).
# Devuelve: nada (solo muestra).
# De dónde viene: enunciado, páginas 9 y 10. El margen viene del ejercicio 2 del avance 1.
def mostrar_resumen(nombre_mision, nombre_destino, dias_viaje, tripulantes, disponibles, requeridos):
    # Qué hace: muestra los datos de la misión. Ejemplo: Misión: Explorador I
    print("Misión:", nombre_mision)
    print("Destino:", nombre_destino)
    print("Duración del viaje de ida:", dias_viaje, "días")
    print("Tripulantes:", tripulantes)
    # Qué es: ciclo for con range que recorre las posiciones 0, 1, 2, 3.
    # Por qué range y no recorrer RECURSOS directo: se necesita la posición i para sacar
    # el dato de 3 listas a la vez (RECURSOS, disponibles y requeridos), que van en el mismo orden.
    for i in range(len(RECURSOS)):
        # Qué hace: muestra el nombre con mayúscula (capitalize), lo que hay y lo que se necesita.
        # Ejemplo con i = 0: Combustible: disponible 70 | requerido 58
        print(RECURSOS[i].capitalize() + ":", "disponible", disponibles[i], "| requerido", requeridos[i])
    # Qué hace: calcula cuánto combustible sobra (lo que hay menos lo que se necesita).
    # De dónde viene: enunciado, página 10: margen = combustible disponible - combustible requerido.
    margen = disponibles[COMBUSTIBLE] - requeridos[COMBUSTIBLE]
    print("Margen adicional de combustible:", margen, "unidades")
    # Qué es: condicional. Qué hace: si sobra menos que MARGEN_MINIMO (10) muestra la advertencia.
    if margen < MARGEN_MINIMO:
        print("Advertencia: el margen adicional de combustible es bajo.")
 
 
# Qué hace: decide si la nave puede despegar.
# Parámetros: disponibles (de leer_recursos) y requeridos (de calcular_requeridos).
# Devuelve: True si todos los recursos alcanzan, False si alguno no alcanza.
# De dónde viene: enunciado, página 10 (ejercicios 3 y 4 del avance 1). La llama ejecutar_mision.
def autorizar_lanzamiento(disponibles, requeridos):
    # Qué es: variable de control (booleano).
    # Por qué empieza en True: basta un solo recurso que no alcance para cambiarla a False.
    autorizada = True
    # Qué es: ciclo for con range que revisa los 4 recursos (posiciones 0, 1, 2, 3).
    for i in range(len(RECURSOS)):
        # Qué hace: pregunta si lo que hay es menos que lo que se necesita de ese recurso.
        if disponibles[i] < requeridos[i]:
            # Qué hace: si un recurso no alcanza la nave ya no puede despegar.
            autorizada = False
    # Qué hace: devuelve la respuesta. Por qué fuera del for: primero se revisan los 4 recursos.
    return autorizada
 
 
# ============================================================
# Componente B: Viaje de ida
# ============================================================
 
# Qué hace: calcula lo que gasta la nave en un solo día de viaje.
# Parámetro: tripulantes (lo escribe el usuario). Devuelve: la lista consumo, en el orden de RECURSOS.
# De dónde viene: tabla de consumo por día del enunciado, página 10.
# La usan viajar_al_destino y, en el regreso, simular_trayecto.
def calcular_consumo_diario(tripulantes):
    # Qué es: lista vacía para el consumo de un día.
    consumo = []
    # Por qué el combustible y la energía no se multiplican: son iguales sin importar cuántos viajan.
    # Por qué el oxígeno y las provisiones sí: cada tripulante respira y come.
    consumo.append(COMBUSTIBLE_POR_DIA)                        # posición 0: combustible
    consumo.append(OXIGENO_POR_TRIPULANTE * tripulantes)       # posición 1: oxígeno
    consumo.append(ENERGIA_POR_DIA)                            # posición 2: energía
    consumo.append(PROVISIONES_POR_TRIPULANTE * tripulantes)   # posición 3: provisiones
    # Qué hace: devuelve la lista. Es el único return y va al final.
    return consumo
 
 
# Qué hace: hace el viaje de ida por descuento directo (sin mostrar los días).
# Parámetros: recursos (de leer_recursos), dias_viaje (del destino) y tripulantes (del usuario).
# Devuelve: la lista recursos con lo que queda al llegar.
# De dónde viene: enunciado, página 10 (grupos de 1 o 2 personas). La llama ejecutar_mision.
def viajar_al_destino(recursos, dias_viaje, tripulantes):
    # Qué hace: llama a calcular_consumo_diario para saber lo que se gasta en un día.
    consumo = calcular_consumo_diario(tripulantes)
    # Qué es: ciclo for con range que recorre los 4 recursos.
    for i in range(len(RECURSOS)):
        # Qué hace: a cada recurso le resta el consumo de un día por los días del viaje.
        # Ejemplo combustible: 70 - 8 * 3 = 46
        recursos[i] = recursos[i] - consumo[i] * dias_viaje
    # Qué hace: devuelve la lista actualizada. Por qué fuera del for: primero se restan los 4.
    return recursos
 
 
# Qué hace: muestra cuánto queda de cada recurso. Ejemplo: - Combustible: 46 unidades
# Parámetro: recursos (la lista actual de la nave). Devuelve: nada (solo muestra).
# De dónde viene: enunciado, página 10. Se usa al llegar, después de explorar y al regresar.
def mostrar_recursos(recursos):
    print("Recursos restantes:")
    # Qué es: ciclo for con range que recorre los 4 recursos.
    for i in range(len(RECURSOS)):
        # Qué hace: muestra el nombre con mayúscula (de RECURSOS) y la cantidad (de la lista recursos).
        print("- " + RECURSOS[i].capitalize() + ":", recursos[i], "unidades")
 
 
# ============================================================
# Componente C: Exploración con bitácora
# ============================================================
 
# Qué hace: muestra el menú de actividades numerado y la opción para finalizar.
# Parámetros: ninguno. Devuelve: nada (solo muestra).
# De dónde viene: enunciado, página 11. La llama explorar en cada vuelta del ciclo.
def mostrar_menu_actividades():
    # Qué es: contador. Por qué empieza en 1: el usuario cuenta las opciones desde 1.
    numero_opcion = 1
    # Qué es: ciclo for que recorre la matriz ACTIVIDADES. actividad es una fila en cada vuelta.
    for actividad in ACTIVIDADES:
        # Qué hace: muestra el número y el nombre (columna ACT_NOMBRE). Ejemplo: 1. Analizar terreno
        print(str(numero_opcion) + ". " + actividad[ACT_NOMBRE])
        numero_opcion = numero_opcion + 1
    # Por qué se usa el contador aquí: al salir del for ya vale 5 (cantidad de actividades + 1),
    # que es la opción de finalizar que pide el enunciado. Así no se escribe un 5 suelto.
    print(str(numero_opcion) + ". Finalizar exploración")
 
 
# Qué hace: cuenta cuántas veces aparece una actividad en la bitácora.
# Parámetros: bitacora (la devuelve explorar) y nombre_actividad (la actividad que se busca).
# Devuelve: la cantidad (int).
# De dónde viene: enunciado, páginas 8 y 11. La usa mostrar_resumen_exploracion con "Recolectar muestra".
def contar_actividad(bitacora, nombre_actividad):
    # Qué es: contador. Por qué empieza en 0: todavía no se encontró ninguna.
    cantidad = 0
    # Qué es: ciclo for que recorre la bitácora. fila es [numero, actividad, puntos].
    for fila in bitacora:
        # Qué hace: compara (==) el nombre de la fila (columna BIT_ACTIVIDAD) con el que se busca.
        if fila[BIT_ACTIVIDAD] == nombre_actividad:
            # Qué hace: si es igual suma 1 al contador.
            cantidad = cantidad + 1
    # Qué hace: devuelve la cantidad. Por qué fuera del for: primero se revisan todas las filas.
    return cantidad
 
 
# Qué hace: suma todos los puntos científicos de la bitácora.
# Parámetro: bitacora (la devuelve explorar). Devuelve: el total de puntos (int).
# De dónde viene: enunciado, páginas 8 y 11. La usan mostrar_resumen_exploracion y ejecutar_mision.
def calcular_puntos(bitacora):
    # Qué es: acumulador. Por qué empieza en 0: la misión todavía no tiene puntos.
    total = 0
    # Qué es: ciclo for que recorre la bitácora. fila es [numero, actividad, puntos].
    for fila in bitacora:
        # Qué hace: suma los puntos de la fila (columna BIT_PUNTOS) al total.
        total = total + fila[BIT_PUNTOS]
    # Qué hace: devuelve el total. Por qué fuera del for: primero se suman todas las filas.
    return total
 
 
# Qué hace: muestra el informe al terminar la exploración.
# Parámetros: bitacora (la devuelve explorar) y recursos (lo que queda en la nave).
# Devuelve: nada (solo muestra).
# De dónde viene: enunciado, página 11. Pide cada dato a funciones que ya existen.
def mostrar_resumen_exploracion(bitacora, recursos):
    # Qué hace: len cuenta las filas de la bitácora, o sea, cuántas actividades se hicieron.
    print("Actividades realizadas:", len(bitacora))
    # Qué hace: contar_actividad cuenta cuántas veces se recolectó una muestra.
    print("Muestras recolectadas:", contar_actividad(bitacora, "Recolectar muestra"))
    # Qué hace: calcular_puntos suma los puntos de la bitácora.
    print("Puntos científicos:", calcular_puntos(bitacora))
    # Qué hace: mostrar_recursos muestra lo que queda en la nave.
    mostrar_recursos(recursos)
 
 
# Qué hace: maneja la exploración en el destino con un menú que se repite.
# Parámetro: recursos (lo que quedó al llegar, viene de viajar_al_destino).
# Devuelve: la bitácora (matriz con una fila por actividad hecha).
# De dónde viene: enunciado, páginas 11 y 12. Es el ejercicio 7 del avance 2 dentro de una función.
# Los cambios en recursos se quedan en la lista de la nave porque la función recibe la misma lista.
def explorar(recursos):
    # Qué es: lista vacía (matriz que crece). Cada actividad hecha agrega una fila [numero, actividad, puntos].
    bitacora = []
    # Qué hace: calcula la opción para salir: cantidad de actividades (4) más AJUSTE_POSICION (1) = 5.
    opcion_finalizar = len(ACTIVIDADES) + AJUSTE_POSICION
    # Qué es: variable de control (booleano). Mientras sea True la tripulación sigue explorando.
    seguir_explorando = True
    # Qué es: ciclo while. Por qué while y no for: no se sabe cuántas actividades va a hacer la tripulación.
    while seguir_explorando:
        mostrar_menu_actividades()
        opcion = int(input("Seleccione una actividad: "))
        # Qué hace: revisa si la opción es una actividad (de 1 a 4).
        if opcion >= AJUSTE_POSICION and opcion < opcion_finalizar:
            # Qué hace: saca la fila de la actividad elegida.
            # Por qué se resta AJUSTE_POSICION: el usuario elige del 1 al 4 y Python guarda las filas del 0 al 3.
            actividad = ACTIVIDADES[opcion - AJUSTE_POSICION]
            # Qué hace: revisa que alcancen los 3 recursos que gastan las actividades (and = deben cumplirse los 3).
            # Por qué no el oxígeno: ninguna actividad gasta oxígeno (tabla de la página 11).
            if recursos[COMBUSTIBLE] >= actividad[ACT_COMBUSTIBLE] and recursos[ENERGIA] >= actividad[ACT_ENERGIA] and recursos[PROVISIONES] >= actividad[ACT_PROVISIONES]:
                # Qué hace: descuenta lo que gasta la actividad.
                recursos[COMBUSTIBLE] = recursos[COMBUSTIBLE] - actividad[ACT_COMBUSTIBLE]
                recursos[ENERGIA] = recursos[ENERGIA] - actividad[ACT_ENERGIA]
                recursos[PROVISIONES] = recursos[PROVISIONES] - actividad[ACT_PROVISIONES]
                # Qué hace: agrega una fila a la bitácora: número (filas actuales + 1), nombre y puntos.
                bitacora.append([len(bitacora) + AJUSTE_POSICION, actividad[ACT_NOMBRE], actividad[ACT_PUNTOS]])
                print("Actividad realizada: " + actividad[ACT_NOMBRE] + ". Puntos obtenidos:", actividad[ACT_PUNTOS])
            else:
                # Qué hace: si no alcanzan los recursos no se gasta nada y la exploración termina.
                print("Recursos insuficientes para realizar la actividad. La exploración finaliza.")
                seguir_explorando = False
        # Qué hace: si eligió la opción de salir (5) termina el ciclo.
        elif opcion == opcion_finalizar:
            print("Exploración finalizada por la tripulación.")
            seguir_explorando = False
        # Qué hace: cualquier otro número no existe en el menú y el ciclo se repite.
        else:
            print("Opción no válida.")
    # Qué hace: devuelve la bitácora. Es el único return y va al final.
    return bitacora
 
 
 
# Componente D: Regreso y supervivencia
 
# Qué hace: revisa si los recursos alcanzan para un día más de viaje.
# Parámetros: recursos (lo que queda en la nave) y consumo (de calcular_consumo_diario).
# Devuelve: True si todos alcanzan, False si alguno no alcanza.
# De dónde viene: enunciado, páginas 8 y 10. La llama simular_trayecto antes de cada día.
def recursos_alcanzan(recursos, consumo):
    # Qué es: variable de control. Por qué empieza en True: basta un recurso que no alcance para cambiarla.
    alcanzan = True
    # Qué es: ciclo for con range que revisa los 4 recursos.
    for i in range(len(RECURSOS)):
        # Qué hace: si lo que hay es menos que lo que se gasta en un día, no alcanza.
        if recursos[i] < consumo[i]:
            alcanzan = False
    # Qué hace: devuelve la respuesta. Por qué fuera del for: primero se revisan los 4.
    return alcanzan
 
 
# Qué hace: simula el viaje día por día, descontando el consumo de cada día.
# Parámetros: recursos (lo que queda en la nave), dias (días del trayecto) y tripulantes.
# Devuelve: la cantidad de días completados (int).
# De dónde viene: enunciado, páginas 10 y 11 (ejercicio 8 del avance 2). La llama regresar.
def simular_trayecto(recursos, dias, tripulantes):
    # Qué hace: pide el consumo de un día a calcular_consumo_diario.
    consumo = calcular_consumo_diario(tripulantes)
    # Qué es: contador de días. Por qué empieza en 0: todavía no se completó ningún día.
    dias_completados = 0
    # Qué es: variable de control. Por qué empieza en True: al inicio el trayecto puede avanzar.
    puede_continuar = True
    # Qué es: ciclo while con 2 condiciones. Sigue mientras falten días y alcancen los recursos.
    while dias_completados < dias and puede_continuar:
        # Qué hace: pregunta a recursos_alcanzan si hay para un día más.
        if recursos_alcanzan(recursos, consumo):
            # Qué hace: descuenta el consumo de un día a los 4 recursos.
            for i in range(len(RECURSOS)):
                recursos[i] = recursos[i] - consumo[i]
            # Qué hace: suma 1 al contador de días.
            dias_completados = dias_completados + 1
            print("Día", dias_completados, "| Combustible:", recursos[COMBUSTIBLE], "| Oxígeno:", recursos[OXIGENO],
                  "| Energía:", recursos[ENERGIA], "| Provisiones:", recursos[PROVISIONES])
        else:
            # Qué hace: si no alcanza, no se descuenta nada y el ciclo termina por su condición.
            puede_continuar = False
    # Qué hace: devuelve los días completados. Es el único return y va al final.
    return dias_completados
 
# Qué hace: revisa si alcanza el combustible para todo el viaje de regreso.
# Parámetros: recursos (lo que queda en la nave) y dias_viaje (días del destino).
# Devuelve: True si alcanza, False si no (la tripulación queda varada).
# De dónde viene: enunciado, página 12 (ejercicio 8 del avance 2). La llama regresar.
# Por qué no se suma la reserva: el enunciado pide el combustible exacto del regreso.
def puede_regresar(recursos, dias_viaje):
    # Qué hace: compara el combustible que hay con el que se necesita (días por consumo diario).
    # La comparación ya da True o False, por eso se devuelve directo.
    return recursos[COMBUSTIBLE] >= dias_viaje * COMBUSTIBLE_POR_DIA
 
# Qué hace: calcula cuántos días completos alcanza cada recurso vital si la tripulación queda varada.
# Parámetros: recursos (lo que queda en la nave) y tripulantes (lo escribió el usuario).
# Devuelve: la lista dias_por_recurso en el orden de RECURSOS_VITALES (oxígeno, energía, provisiones).
# De dónde viene: enunciado, página 13 (caso B del ejercicio 8 del avance 2). La llama regresar.
def calcular_supervivencia(recursos, tripulantes):
    # Qué es: lista vacía donde se guardan los días de cada recurso vital.
    dias_por_recurso = []
    # Qué es: división entera (//). Por qué: solo cuentan los días completos.
    dias_por_recurso.append(recursos[OXIGENO] // (tripulantes * OXIGENO_POR_TRIPULANTE))           # posición 0: oxígeno
    dias_por_recurso.append(recursos[ENERGIA] // ENERGIA_POR_DIA)                                  # posición 1: energía
    dias_por_recurso.append(recursos[PROVISIONES] // (tripulantes * PROVISIONES_POR_TRIPULANTE))   # posición 2: provisiones
    # Qué hace: devuelve la lista. Es el único return y va al final.
    return dias_por_recurso
 
# Qué hace: busca qué recursos vitales se acaban primero (los que tienen el mínimo de días).
# Parámetros: dias_por_recurso (de calcular_supervivencia) y minimo (lo calcula regresar con min()).
# Devuelve: una lista nueva con los nombres de los recursos limitantes, en el orden de RECURSOS_VITALES.
# De dónde viene: enunciado, página 13. La llama regresar cuando la tripulación queda varada.
def obtener_limitantes(dias_por_recurso, minimo):
    # Qué es: lista vacía. Por qué lista: si hay empate puede haber más de un recurso limitante.
    limitantes = []
    # Qué es: ciclo for con range. Por qué la posición i: sirve para los días y para el nombre a la vez.
    for i in range(len(dias_por_recurso)):
        # Qué hace: compara los días de este recurso con el mínimo.
        if dias_por_recurso[i] == minimo:
            # Qué hace: agrega el nombre del recurso (de RECURSOS_VITALES en la misma posición).
            limitantes.append(RECURSOS_VITALES[i])
    # Qué hace: devuelve la lista. Por qué fuera del for: primero se revisan todos los recursos.
    return limitantes
 
# Qué hace: hace el regreso a la Tierra y decide cómo termina la misión.
# Parámetros: recursos (lo que queda en la nave), dias_viaje (días del destino) y tripulantes.
# Devuelve: el resultado de la misión como texto (de la tupla RESULTADOS).
# De dónde viene: enunciado, páginas 12 y 13 (ejercicio 8 del avance 2). La llama ejecutar_mision.
def regresar(recursos, dias_viaje, tripulantes):
    # Qué hace: pregunta a puede_regresar si alcanza el combustible para todo el regreso.
    if puede_regresar(recursos, dias_viaje):
        # Caso A: la nave despega. simular_trayecto avanza día por día y devuelve los días completados.
        dias_completados = simular_trayecto(recursos, dias_viaje, tripulantes)
        # Qué hace: si completó todos los días, llegó a la Tierra.
        if dias_completados == dias_viaje:
            print("La tripulación regresó exitosamente a la Tierra.")
            mostrar_recursos(recursos)
            resultado = RESULTADOS[RES_EXITOSO]
        else:
            # Qué hace: el día que falló es el siguiente a los completados (por eso + AJUSTE_POSICION).
            print("El regreso se interrumpió en el día " + str(dias_completados + AJUSTE_POSICION) + ".")
            # Qué hace: muestra cada recurso que no alcanza para un día más.
            consumo = calcular_consumo_diario(tripulantes)
            for i in range(len(RECURSOS)):
                if recursos[i] < consumo[i]:
                    print("Recurso insuficiente:", RECURSOS[i])
            print("La tripulación no completó el regreso.")
            resultado = RESULTADOS[RES_INTERRUMPIDO]
    else:
        # Caso B: no alcanza el combustible, la tripulación queda varada.
        print("La tripulación quedó varada en el destino.")
        # Qué hace: pide a calcular_supervivencia los días que alcanza cada recurso vital.
        dias_por_recurso = calcular_supervivencia(recursos, tripulantes)
        for i in range(len(RECURSOS_VITALES)):
            print("Días por " + RECURSOS_VITALES[i] + ":", dias_por_recurso[i])
        # Qué es: min() da el menor valor de la lista, o sea, los días que se puede sobrevivir.
        minimo = min(dias_por_recurso)
        # Qué hace: pide a obtener_limitantes los recursos que tienen ese mínimo.
        limitantes = obtener_limitantes(dias_por_recurso, minimo)
        print("Supervivencia estimada:", minimo, "días")
        # Qué es: join une los nombres con coma y espacio. Ejemplo: oxígeno, energía
        print("Recurso(s) limitante(s):", ", ".join(limitantes))
        resultado = RESULTADOS[RES_VARADA]
    # Qué hace: devuelve el resultado. Es el único return y va al final.
    return resultado
 
 
# Componente E: Reporte final ordenado
 
# Qué hace: devuelve los puntos de una fila de la bitácora.
# Parámetro: fila (una fila [numero, actividad, puntos] que le pasa sorted()).
# Devuelve: los puntos (int).
# Por qué existe: sorted() la usa como key para saber por cuál columna ordenar.
# De dónde viene: enunciado, página 13.
def obtener_puntos_actividad(fila):
    return fila[BIT_PUNTOS]
 
 
# Qué hace: ordena la bitácora de mayor a menor puntaje.
# Parámetro: bitacora (la devuelve explorar). Devuelve: una matriz nueva ordenada.
# Por qué sorted(): crea una lista nueva y la bitácora original no cambia.
# Por qué key sin paréntesis: se le pasa el nombre de la función y sorted() la llama con cada fila.
# Si dos filas tienen los mismos puntos, sorted() las deja en el orden en que estaban.
# De dónde viene: enunciado, página 13.
def ordenar_bitacora(bitacora):
    return sorted(bitacora, key=obtener_puntos_actividad, reverse=True) 
 
# Qué hace: muestra el reporte final de la misión y la bitácora de mayor a menor puntaje.
# Parámetros: mision (fila [numero, nombre, destino, resultado, puntos] que arma ejecutar_mision)
# y bitacora (la devuelve explorar, o está vacía si no se exploró).
# Devuelve: nada (solo muestra).
# De dónde viene: enunciado, página 13.
def mostrar_reporte(mision, bitacora):
    print("=== REPORTE FINAL ===")
    # Qué hace: saca cada dato de la fila mision con las constantes de columna MIS_.
    print("Misión:", mision[MIS_NOMBRE])
    print("Destino:", mision[MIS_DESTINO])
    print("Resultado:", mision[MIS_RESULTADO])
    print("Puntos científicos:", mision[MIS_PUNTOS])
    print("Bitácora de exploración (de mayor a menor puntaje):")
    # Qué hace: si la bitácora está vacía (lista vacía) no hubo exploración.
    # Por qué se compara con []: así no se usa un 0 suelto (número mágico).
    if bitacora == []:
        print("Sin actividades registradas.")
    else:
        # Qué hace: recorre la bitácora ordenada que devuelve ordenar_bitacora.
        for fila in ordenar_bitacora(bitacora):
            # Qué hace: arma la línea #numero actividad - puntos puntos. str() convierte los números en texto.
            print("#" + str(fila[BIT_NUMERO]) + " " + fila[BIT_ACTIVIDAD] + " - " + str(fila[BIT_PUNTOS]) + " puntos")
 
# Qué hace: ejecuta una misión completa: planificación, autorización, viaje, exploración, regreso y reporte.
# Parámetro: numero (el número de la misión, lo calcula main con el tamaño del historial + 1).
# Devuelve: la fila mision [numero, nombre, destino, resultado, puntos].
# De dónde viene: enunciado, páginas 9, 10 y 13 (ejercicio 5 del avance 2). La llama main.
def ejecutar_mision(numero):
    print("=== PLANIFICACIÓN ===")
    nombre_mision = input("Nombre de la misión: ")
    tripulantes = int(input("Cantidad de tripulantes: "))
    mostrar_destinos()
    opcion = int(input("Seleccione un destino: "))
    # Por qué empiezan así: si la misión no se planifica, igual se arma el reporte con estos valores.
    bitacora = []
    nombre_destino = "Ninguno"
    # Qué hace: revisa si la opción no existe (or = basta que se cumpla una de las dos).
    if opcion < AJUSTE_POSICION or opcion > len(DESTINOS):
        print("Opción de destino no válida. La misión no puede planificarse.")
        resultado = RESULTADOS[RES_NO_PLANIFICADA]
    else:
        # Qué hace: saca la fila del destino. Se resta AJUSTE_POSICION porque Python cuenta desde 0.
        destino = DESTINOS[opcion - AJUSTE_POSICION]
        nombre_destino = destino[DES_NOMBRE]
        dias_viaje = destino[DES_DIAS]
        # Preparación: pide los recursos, calcula lo requerido y muestra el resumen.
        recursos = leer_recursos()
        requeridos = calcular_requeridos(dias_viaje, tripulantes)
        mostrar_resumen(nombre_mision, nombre_destino, dias_viaje, tripulantes, recursos, requeridos)
        # Autorización: autorizar_lanzamiento devuelve True o False.
        if autorizar_lanzamiento(recursos, requeridos):
            print("Lanzamiento autorizado.")
            # Viaje de ida y llegada.
            print("=== VIAJE DE IDA ===")
            recursos = viajar_al_destino(recursos, dias_viaje, tripulantes)
            print("La nave llegó a " + nombre_destino + " en", dias_viaje, "días.")
            mostrar_recursos(recursos)
            # Exploración.
            print("=== EXPLORACIÓN ===")
            bitacora = explorar(recursos)
            mostrar_resumen_exploracion(bitacora, recursos)
            # Evaluación del regreso: regresar devuelve el resultado como texto.
            print("=== REGRESO ===")
            resultado = regresar(recursos, dias_viaje, tripulantes)
        else:
            print("Lanzamiento no autorizado. La misión debe ser revisada.")
            resultado = RESULTADOS[RES_NO_AUTORIZADA]
    # Resultado final: la fila se arma igual sin importar por dónde terminó la misión.
    # Los puntos son el total de la bitácora (0 si no hubo exploración).
    mision = [numero, nombre_mision, nombre_destino, resultado, calcular_puntos(bitacora)]
    mostrar_reporte(mision, bitacora)
    # Qué hace: devuelve la fila. Es el único return y va al final.
    return mision
 
# Componente F: Menú principal e historial de misiones
 
# Qué hace: muestra el menú principal del centro de control. No recibe nada ni devuelve nada.
# De dónde viene: enunciado, página 13 (menú para grupos de 1 o 2 personas). La llama main.
def mostrar_menu_principal():
    print("===== MISIÓN ÓRBITA =====")
    print("1. Planificar y ejecutar una misión")
    print("2. Ver historial de misiones")
    print("3. Salir")
 
 
# Qué hace: devuelve los puntos de una fila del historial.
# Por qué existe: sorted() la usa como key para ordenar el historial por puntos.
# De dónde viene: enunciado, página 14.
def obtener_puntos_mision(mision):
    return mision[MIS_PUNTOS]
 
 
# Qué hace: ordena el historial de mayor a menor puntaje. Devuelve una matriz nueva.
# Por qué sorted(): el historial original no cambia. Si hay empate, queda primero el número menor.
# De dónde viene: enunciado, página 14.
def ordenar_historial(historial):
    return sorted(historial, key=obtener_puntos_mision, reverse=True)
 
 
# Qué hace: arma el texto de una misión para el historial.
# Ejemplo: #1 Explorador I | Luna | Regreso exitoso | 20 puntos
# Por qué str(): el número y los puntos son números y + solo pega textos.
# De dónde viene: enunciado, página 14.
def linea_mision(mision):
    return ("#" + str(mision[MIS_NUMERO]) + " " + mision[MIS_NOMBRE] + " | " + mision[MIS_DESTINO]
            + " | " + mision[MIS_RESULTADO] + " | " + str(mision[MIS_PUNTOS]) + " puntos")
 
# Qué hace: muestra el historial de misiones de mayor a menor puntaje.
# Parámetro: historial (lo crea main). Devuelve: nada (solo muestra).
# De dónde viene: enunciado, página 14. La llama main con la opción 2.
def mostrar_historial(historial):
    print("=== HISTORIAL DE MISIONES ===")
    # Qué hace: si el historial está vacío no se ha hecho ninguna misión.
    if historial == []:
        print("No hay misiones registradas.")
    else:
        # Qué hace: recorre el historial ordenado y muestra la línea de cada misión.
        for mision in ordenar_historial(historial):
            print(linea_mision(mision))
 
 
# Qué hace: programa principal. Muestra el menú y lo repite hasta que el usuario elige salir.
# No recibe nada ni devuelve nada.
# Por qué crea aquí el historial: no se permiten variables globales, así que vive dentro de main.
# De dónde viene: enunciado, página 14.
def main():
    # Qué es: matriz que crece. Cada misión ejecutada agrega una fila.
    historial = []
    # Qué es: variable de control. Mientras sea True el menú se repite.
    seguir = True
    while seguir:
        mostrar_menu_principal()
        opcion = int(input("Seleccione una opción: "))
        if opcion == OPCION_PLANIFICAR:
            # Qué hace: el número de la misión es la cantidad de misiones + 1.
            mision = ejecutar_mision(len(historial) + AJUSTE_POSICION)
            # Qué hace: guarda la fila que devuelve ejecutar_mision en el historial.
            historial.append(mision)
        elif opcion == OPCION_HISTORIAL:
            mostrar_historial(historial)
        elif opcion == OPCION_SALIR:
            # Qué hace: cambia la variable de control y el ciclo termina por su condición.
            seguir = False
        else:
            print("Opción no válida.")
    print("Fin del sistema Misión Órbita.")
 
 
# Botón de encendido: única llamada fuera de las funciones, como pide el enunciado (página 6).
main()