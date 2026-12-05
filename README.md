
# Proyecto-Analisis-de-partidas-Rocket-League

Un proyecto que tiene como objetivo analizar las estadisticas de una cierta cantidad de partidas del videojuego rocket league y a partir de estas definir el rendimiento del usuario y que tanto afecto en su rango.

## Contexto

Rocket League es un videojuego competitivo que combina fútbol con vehículos. Dentro de sus modos de juego existen las partidas competitivas 2v2. El juego utiliza un sistema en el que los jugadores tienen un MMR (Matchmaking Rating), que representa su nivel de habilidad y, a partir de este, se determina su rango. Los rangos competitivos se organizan en categorías y, dentro de cada categoría, existen diferentes subrangos y cuatro divisiones por subrango (exceptuando el rango final). Este proyecto busca analizar el rendimiento del jugador a partir de sus estadísticas de partidas, como goles, asistencias, salvadas y tiros, para determinar su rendimiento, actualizar su MMR y determinar su rango y división.

## Idea

Un proyecto que pueda calcular partidas de rocket con sus resultados y sus estadísticas como goles, victorias, asistencias y saves para ver el rendimiento promedio de un jugador en una cierta cantidad de partidas solicitadas.

## Problema

Tengo estadísticas de mis últimas partidas jugadas pero el juego no me permite identificar tendencias de manera automática, el programa arregla esto analizando las estadísticas de tus últimas partidas para definir información sobre cómo fue mi rendimiento, que tanto afecto en mi rango y cual es mi nivel actual.

El objetivo del programa es que te pida tu MMR inicial y que a partir de esto te diga tu MMR actual que es el mismo que el inicial pero irá cambiando por partida. También quiero que dependiendo del MMR indique el rango y división del jugador de manera automática. Una vez completado esto el programa te pedirá la cantidad de partidas que jugaste, luego él empezará por partida 1 y preguntará el resultado de la partida para identificar si fue victoria o derrota. De las partidas te pediría las estadísticas de estas como los goles, asistencias, salvadas y tiros de la partida. A partir de esta información usará un sistema de puntos en el que determinará que tan buen rendimiento tuvo el jugador en la partida. Una vez se encontraran estos datos iría al siguiente paso donde dependiendo del resultado de la partida y el rendimiento que tuvo el jugador se le añadirá o bajará una cierta cantidad de puntos al MMR actual del jugador. Cuando se terminen de analizar todas las partidas el programa hará un promedio de gol, asistencia, tiros y saves y cuál fue su mejor partida basado en rendimiento personal y mostrará cuál fue el MMR final.

## Pseudocodigo:

## Entradas:

- Solicitar al usuario su MMR inicial(entero).

- Solicitar la cantidad de partidas que desea analizar(entero).

- Datos de cada partida:

   - Resultado de la partida: victoria o derrota(cadena).

   - Cantidad de goles(entero).

   - Cantidad de asistencias(entero).

   - Cantidad de salvadas(entero).

   - Cantidad de tiros(entero).

## Proceso:

1. Solicitar MMR inicial y ponerlo como MMR actual.

2. Solicitar la cantidad de partidas por analizar

3. Dividir cada rango en cuatro divisiones de MMR

4. Repetir el siguiente proceso para cada partida:

   4.1. Mostrar el número de la partida que se está analizando.

   4.2. Solicitar goles, asistencias, salvadas y tiros y el resultado (G o P).
   
   4.3. Calcular el puntaje de rendimiento con las estadísticas de la partida.

   4.4. Determinar el desempeño según el puntaje.

   4.5. Determinar cuánto MMR gana o pierde el jugador según el resultado y el desempeño, y actualizar el MMR actual.

   4.6. Mostrar el puntaje de rendimiento y el desempeño de la partida.

   4.7. Guardar los datos de la partida en el archivo historial.txt.

   4.8. Almacenar las estadísticas, el resultado, el rendimiento y el MMR en listas.

5. Una vez analizadas todas las partidas:

   5.1. Calcular el promedio de goles.

   5.2. Calcular el promedio de asistencias.

   5.3. Calcular el promedio de salvadas.

   5.4. Calcular el promedio de tiros.

   5.5. Calcular el rendimiento promedio.

   5.6. Determinar la mejor y la peor partida según el rendimiento.

   5.7. Determinar el rango y la división correspondientes al MMR final.

   5.8. Contar las victorias y las derrotas.

   5.9. Determinar el MMR máximo alcanzado.

   5.10. Determinar la mejor racha de victorias consecutivas.

   5.11. Mostrar los resultados y el análisis.

## Salidas:

- Mostrar por cada partida los puntos de rendimiento del usuario (entero) y su desempeño(cadena).

- Mostrar el MMR inicial(entero).

- Mostrar cantidad de partidas analizadas(entero).

- Mostrar el promedio de goles, asistencias, salvadas y tiros por partida(float).

- Mostrar rendimiento promedio(float).

- Mostrar el MMR final(entero).

- Mostrar el rango y division final(cadena).

- Mostrar mejor partida y su rendimiento(entero).

- Mostrar peor partida y su rendimiento(entero).

- Mostrar cantidad de victorias y derrotas(entero).

- Mostrar el MMR maximo(entero).

- Mostrar la mejor racha de partidas ganadas(entero).


    
## Avance 7 - Diccionarios y tuplas

### Por qué no usé listas anidadas

No usé listas anidadas porque no eran necesarias para este avance. Mi programa funciona mejor con listas simples, ya que me permiten calcular promedios, máximos y demas funciones de forma directa y mantener el código más claro y fácil de leer.

En su lugar, en este avance usé diccionarios y tuplas para organizar los rangos y dividir cada rango en 4 divisiones.


## Cómo ejecutar el programa

El programa está en el archivo avances.py. Solo necesita tener Python 3 instalado y no usar bibliotecas externas.

1. Descarga o clona este repositorio.
2. Abre una terminal en la carpeta del proyecto y ejecuta:

```
python avances.py
```

Al correrlo, el programa pedira en orden:

1. El MMR inicial.
2. La cantidad de partidas que se quieren analizar (minimo 1).
3. Por cada partida: goles, asistencias, salvadas, tiros y el resultado (`G` si ganaste o `P` si perdiste).
4. Las estadisticas deben ser numeros enteros positivos y el resultado solo puede ser `G` o `P`. Si se ingresa un dato invalido, el programa lo vuelve a pedir.

## Nota sobre los avances

Los avances 2 y 3 los hice en archivos separados porque en ese momento aun no sabia que todo era en el mismo archivo. A partir del avance 4 todo esta en avances.py y se pueden ver los cambios que hice en el historial.





