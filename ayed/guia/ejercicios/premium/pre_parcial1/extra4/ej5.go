package extra4

/*
Enunciado Ejercicio 5 (Ordenamientos Combinados / Selección de Algoritmo):
Se tiene un arreglo de struct Alumno {Nombre string, Nota int, Legajo int}.
La Nota va del 1 al 10, y el Legajo es un número entero exacto de 6 cifras.
Se requiere ordenar a los alumnos de tal forma que queden de mayor a menor Nota. En caso de
que dos alumnos tengan la misma nota, deben quedar ordenados de menor a mayor Legajo.
Proponer y describir un algoritmo de ordenamiento O(n) (tiempo lineal) que resuelva este problema.
Justificar detalladamente la elección de los algoritmos (comparativos o no comparativos) a
utilizar y por qué el orden general asintótico es lineal.
*/

/*
===============================================================================
               DISEÑO DEL ALGORITMO DE ORDENAMIENTO COMBINADO O(n)
===============================================================================

ESTRATEGIA GENERAL:
Para lograr el ordenamiento multivariable (Nota descendente -> Legajo ascendente)
en tiempo lineal, aplicamos Radix Sort. Ordenamos de atrás para adelante: primero
por el criterio secundario (Legajo) y finalmente por el criterio principal (Nota).
Es OBLIGATORIO que todos los sub-algoritmos utilizados sean ESTABLES.

PASO 1: Ordenar por LEGAJO (Menor a Mayor - Ascendente)
- Al ser un número entero exacto de 6 cifras (rango conocido de 100000 a 999999),
  aplicamos Radix Sort dígito por dígito (6 pasadas fijas).
- Cada pasada interna utiliza Counting Sort sobre la base de dígitos (0 al 9)
  de forma estable.
- Al finalizar esta fase, toda la lista de alumnos queda ordenada por Legajo.

PASO 2: Ordenar por NOTA (Mayor a Menor - Descendente)
- Tomamos la lista resultante del Paso 1 (ya ordenada por legajo) y le aplicamos
  un Counting Sort adaptado para ordenar las notas (rango 1 al 10) de forma descendente.
- Para lograr que ordene de mayor a menor de forma estable, simplemente modificamos
  la construcción de las sumas acumuladas para que asigne los primeros casilleros
  del arreglo final a las notas más altas (10, luego 9, etc.), o recorremos las
  frecuencias a la inversa.
- Gracias a la ESTABILIDAD de este Counting Sort, los alumnos que empaten en Nota
  mantendrán el orden de Legajo ascendente que traían del Paso 1.

===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DETALLADA DE LA ELECCIÓN Y LA COMPLEJIDAD TEMPORAL

Definimos N como la cantidad total de alumnos en el arreglo de entrada.

1. JUSTIFICACIÓN DE LA ELECCIÓN DE ALGORITMOS (No comparativos):
Los algoritmos comparativos tradicionales basados en divisiones (como QuickSort o
MergeSort) tienen una cota inferior de complejidad temporal de O(N log N). Para
vencer esta barrera y lograr el tiempo lineal O(N) exigido por el enunciado, nos
vemos obligados a recurrir a algoritmos de ordenamiento NO COMPARATIVOS (por
distribución), los cuales son viables aquí debido a que los datos poseen rangos
estrictamente acotados y finitos:
- El Legajo tiene una longitud fija de 6 dígitos (alfabeto finito base 10).
- La Nota se encuentra confinada en un rango minúsculo y denso del 1 al 10.

La propiedad fundamental que hace posible esta combinación es la ESTABILIDAD.
Al ejecutar Counting Sort en cada iteración del Radix Sort, garantizamos que los
ordenamientos previos no se destruyan al evaluar la siguiente variable.

2. ANÁLISIS DE COMPLEJIDAD TEMPORAL PASO A PASO:

- Fase 1 (Ordenamiento por Legajo):
  Se ejecutan exactamente 6 iteraciones fijas (una por cada dígito del legajo).
  En cada iteración se procesa el arreglo completo de tamaño N usando un
  Counting Sort cuyo rango de frecuencias es una constante fija K = 10 (dígitos
  del 0 al 9). El costo de cada pasada es O(N + K). Como K es constante y la
  cantidad de iteraciones (6) también lo es, el costo asintótico de ordenar
  por legajo se reduce estrictamente a:
  Costo_Legajo = 6 * O(N + 10) -> O(N).

- Fase 2 (Ordenamiento por Nota):
  Se realiza una única pasada de Counting Sort sobre el arreglo de tamaño N. El
  rango de notas posibles es R = 10 (valores del 1 al 10). El costo de esta
  etapa responde a la ecuación O(N + R). Dado que R es una constante fija e
  independiente del volumen de alumnos, se desprecia asintóticamente:
  Costo_Nota = O(N + 10) -> O(N).

COMPLEJIDAD TEMPORAL TOTAL (Peor, mejor y caso promedio):
T(N) = Costo_Legajo + Costo_Nota
T(N) = O(N) + O(N) => O(N) (Lineal)

El orden general asintótico es lineal debido a que el tiempo de ejecución depende
exclusivamente de realizar operaciones aritméticas directas de asignación y
censo de frecuencias sobre los N elementos, sin incurrir jamás en comparaciones
relativas o bucles anidados dependientes de N.
*/
