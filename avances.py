#Avance 8 del programa que calcula las estadisticas de las partidas de Rocket league.
# Este avance añadio manejo de archivos
# Manejo de archivos: guardo el nombre del archivo en la constante ARCHIVO = "historial.txt"
# Cree la funcion guardar_partida(), que junta los datos de la partida en un texto separado por comas con ",".join()
# Luego lo escribe como una linea nueva en el archivo con open(ARCHIVO, "a", encoding="utf-8"), usando "a" para agregar sin borrar lo que ya existia antes
# Luego use with para que el archivo se cierre solo y "\n" para que cada partida quede en su propia linea separada y que no esten pegadas en el archivo
#----------------------------------

ARCHIVO = "historial.txt"

#Esta nueva funcion es para validar si las estadisticas que pedimos no son negativas debido a que esto no existe en rocket
def validar_numero(texto):
    entrada = input(texto).strip()
    while not entrada.isdigit():
        print("Debes ingresar un número entero positivo.")
        entrada = input(texto).strip()
    return int(entrada)

#Esta funcion es para guardar una partida en el archivo, usa una linea por cada partida
def guardar_partida(goles, asistencias, salvadas, tiros, resultado, rendimiento, mmr):
    datos = [goles, asistencias, salvadas, tiros, resultado, rendimiento, mmr]
    linea = ",".join(str(d) for d in datos)
    with open(ARCHIVO, "a", encoding="utf-8") as archivo:
        archivo.write(linea + "\n")

#Esta funcion le pide al usuario el mmr inicial
def pedir_mmr_inicial():
    return validar_numero("Ingrese su mmr inicial: ")

#Esta funcion le pide la cantidad de partidas que desea analizar
def pedir_cantidad_partidas():
    partidas = validar_numero("cuantas partidas deseas ingresar: ")
    while partidas <= 0:
        print("Debe de ingresar como minimo 1 partida")
        partidas = validar_numero("cuantas partidas deseas ingresar: ")
    return partidas

#Esta funcion pide las estadisticas de la partida
def pedir_datos_partida(numero):
    print(f"-partida {numero}-")
    goles = validar_numero("Cantidad de goles: ")
    asistencias = validar_numero("Cantidad de asistencias: ")
    salvadas = validar_numero("Cantidad de salvadas: ")
    tiros = validar_numero("Cantidad de tiros: ")
    resultado = input("Ganaste o perdiste la partida? (G/P): ").strip().upper()
    while resultado != "G" and resultado != "P":
        print("Solo puedes usar G o P para definir el resultado")
        resultado = input("Ganaste o Perdiste la partida? (G/P): ").strip().upper()
    return goles, asistencias, salvadas, tiros, resultado


#Esta funcion analiza el rendimiento de la partida basado en las estadisticas que obtuvo
def calcular_rendimiento(goles, asistencias, salvadas, tiros):
    rendimiento_partida = (goles*100)+(asistencias*50)+(salvadas*50)+(tiros*10)
    return rendimiento_partida

#Esta funcion utiliza el total de las estadisticas dividiendolo por la cantidad de partidas para obtener el promedio
def calcular_promedios(goles, asistencias, salvadas, tiros, rendimientos):
    promedio_gol = sum(goles) / len(goles)
    promedio_asistencia = sum(asistencias) / len(asistencias)
    promedio_salvada = sum(salvadas) / len(salvadas)
    promedio_tiro = sum(tiros) / len(tiros)
    rendimiento_promedio = sum(rendimientos) / len(rendimientos)
    return promedio_gol, promedio_asistencia, promedio_salvada, promedio_tiro, rendimiento_promedio

#Esta funcion muestra los resultados que queremos ver con el programa
def mostrar_resultados(mmr_inicial, cantidad_partidas, promedio_gol, promedio_asistencia, promedio_salvada, promedio_tiro, rendimiento_promedio, mmr, rango):
    print("----RESULTADOS DE PARTIDAS ----")
    print(f"MMR inicial: {mmr_inicial}")
    print(f"Partidas analizadas: {cantidad_partidas}")
    print(f"promedio de gol por partida: {promedio_gol}")
    print(f"promedio de asistencia por partida: {promedio_asistencia}")
    print(f"promedio de salvada por partida: {promedio_salvada}")
    print(f"promedio de tiro por partida: {promedio_tiro}")
    print(f"rendimiento promedio por todas las partidas: {rendimiento_promedio}")
    print(f"MMR final: {mmr}")
    print(f"Rango: {rango}")


#Esta funcion determina el desempeño de la partida basado en los puntos que el jugador obtuvo en la partida
def ver_desempeño(rendimiento_partida):
    if rendimiento_partida >= 400:
        desempeño = "Buen desempeño"
    elif rendimiento_partida >= 150:
        desempeño = "Desempeño promedio"
    else: 
        desempeño = "Mal desempeño"
    return desempeño

#Esta funcion determina como cambia el MMR del jugador dependiendo del resultado de la partida y su desempeño durante esta
def mmr_obtenido(desempeño, mmr, resultado):
    if resultado == "G" and desempeño == "Buen desempeño":
        return mmr + 14
    elif resultado == "G" and desempeño == "Desempeño promedio":
            return mmr + 12
    elif resultado == "G" and desempeño == "Mal desempeño":
            return mmr + 10
    elif resultado == "P" and desempeño == "Buen desempeño":
            return mmr - 10
    elif resultado == "P" and desempeño == "Desempeño promedio":
            return mmr -12
    elif resultado == "P" and desempeño == "Mal desempeño":
            return mmr - 14

#Esta funcion ve las divisiones de cada rango 
def calcular_divisiones(rangos):
    divisiones = {}
    for nombre, limites in rangos.items():
        minimo, maximo = limites
        tamaño =  maximo - minimo + 1
        lista = []
        inicio = minimo
        for i in range(1, 5):
            fin = minimo + (tamaño *i)//4 - 1
            lista.append((inicio, fin))
            inicio = fin +1
        divisiones[nombre] = lista
    return divisiones

#Esta funcion determina que rango eres segun el MMR que tienes actualmente       
def calcular_rango(mmr, division):
    if mmr >= 1863:
        return "Supersonic Legend"
    for nombre, lista in division.items():
        for numero, division in enumerate(lista, 1):
            inicio, fin = division
            if inicio <= mmr <= fin:
                return f"{nombre} división {numero}"
    return "Bronce 1, Division 1"
    
   
#Esta funcion analiza las distintas partidas para encontrar datos especificos entre las distintas partidas
def Analisis(rendimientos, resultados, historial_mmr):
    mejor = max(rendimientos)
    numero_mejor = rendimientos.index(mejor) +1 
    minimo = min(rendimientos)
    numero_minimo = rendimientos.index(minimo) +1 
    
    victorias = resultados.count("G")
    derrotas = resultados.count("P")  
    
    mmr_maximo = max(historial_mmr) 
    cadena = "".join(resultados)                         
    rachas_victoria = cadena.split("P")                 
    mejor_racha_victoria = max(len(r) for r in rachas_victoria)
    
    
    print(f"En la partida {numero_mejor} obtuviste {mejor} puntos que fue tu mejor puntuacion")
    print(f"En la partida {numero_minimo}, obtuviste {minimo} puntos que fue tu peor puntuacion")
    print(f"Obtuviste {victorias} victorias")
    print(f"Obtuviste {derrotas} derrotas")
    print(f"Tu mmr maximo fue {mmr_maximo}")
    print(f"Tu mejor racha de victorias fue de {mejor_racha_victoria}")

mmr_inicial = pedir_mmr_inicial()
mmr = mmr_inicial
lista_mmr = [mmr]
cantidad_de_partidas = pedir_cantidad_partidas()

#Ahora los rangos son parte de un diccionario con tuplas, para que una funcion calcule sus divisiones
rangos = {
    "Bronce I": (0, 174),
    "Bronce II": (175, 231),
    "Bronce III": (232, 290),
    "Plata I": (291, 352),
    "Plata II": (353, 414),
    "Plata III": (415, 474),
    "Oro I": (475, 533),
    "Oro II": (534, 592),
    "Oro III": (593, 654),
    "Platino I": (655, 713),
    "Platino II": (714, 772),
    "Platino III": (773, 834),
    "Diamante I": (835, 914),
    "Diamante II": (915, 994),
    "Diamante III": (995, 1074),
    "Campeón I": (1075, 1194),
    "Campeón II": (1195, 1314),
    "Campeón III": (1315, 1434),
    "Gran Campeón I": (1435, 1574),
    "Gran Campeón II": (1575, 1705),
    "Gran Campeón III": (1706, 1862),
}

divisiones = calcular_divisiones(rangos)


#Listas que forman las estadisticas
lista_goles = []
lista_asistencias = []
lista_salvadas = []
lista_tiros = []
lista_resultado = []
lista_rendimiento = []

#Bucle que utilizo para que pregunte las estadisticas de cada partida y use las funciones que cree anteriormente para sacar los resultados
for i in range(1, cantidad_de_partidas+1):
    goles, asistencias, salvadas, tiros, resultado = pedir_datos_partida(i)
    rendimiento_partida = calcular_rendimiento(goles, asistencias, salvadas, tiros)
    desempeño = ver_desempeño(rendimiento_partida)
    mmr = mmr_obtenido(desempeño, mmr, resultado)
    print(f"El puntaje obtenido durante la partida {i} fueron {rendimiento_partida} puntos, tuviste un {desempeño}")

    guardar_partida(goles, asistencias, salvadas, tiros, resultado, rendimiento_partida, mmr)                    

    lista_goles.append(goles)
    lista_asistencias.append(asistencias)
    lista_salvadas.append(salvadas)
    lista_tiros.append(tiros)
    lista_resultado.append(resultado)
    lista_rendimiento.append(rendimiento_partida)
    lista_mmr.append(mmr)
    

promedio_gol, promedio_asistencia, promedio_salvada, promedio_tiro, rendimiento_promedio = calcular_promedios(
lista_goles, lista_asistencias, lista_salvadas, lista_tiros, lista_rendimiento
)

rango = calcular_rango(mmr, divisiones)

mostrar_resultados(mmr_inicial, cantidad_de_partidas, promedio_gol, promedio_asistencia, promedio_salvada, promedio_tiro, rendimiento_promedio, mmr, rango)

Analisis(lista_rendimiento, lista_resultado, lista_mmr)

#Notas sobre avances futuros
#----------------------------------
#Este avance tuvo como objetivo principal añadir manejo de archivos a mi codigo
#Los cambios con este avance fueron pocos y solo añadi un poco de manejo de archivos para guardar mis resultados
#Este avance deberia el ultimo exceptuando la entrega final, es posible que añada mas cosas para practicar para mi examen final pero el codigo ya deberia estar completo y funcional para lo que plantee.
#----------------------------------