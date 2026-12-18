package final040226

/*
Enunciado ejercicio 1:

Realizar el seguimiento de aplicar CountingSort a la siguiente secuencia de jugadores de fútbol, ordenados por su número de camiseta (entre paréntesis). Los números nunca excederán el número 99. Indicar y justificar la complejidad del algoritmo.

Messi (10); Penaldo (7); Pelé (10); Redondo (5); Maldini (3); Zidane (10);
Di maria (11); Barros Schelotto (7); Palermo (9); Riquelme (10); Ronaldo (9);
Rivaldo (11); De Paul (7); Iniesta (8); Mascherano (14); Kross (8)
*/

/*
Seguimiento de CountingSort:

"los números nunca excederán el número 99" --> el rango de numeros es conocido y enumerable. R(1-99)

El Counting Sort tiene 3 pasos:

PASO 1: Determinar el Rango y Contar Frecuencias

PASO 2: Calcular las Sumas Acumuladas
Fórmula: Sumas[i] = Sumas[i-1] + Frecuencias[i-1], arrancando con Sumas[0] = 0.
Nos dice en qué posición del arreglo final se posiciona cada numero de camiseta

PASO 3: Ubicación Final de los Elementos (De izquierda a derecha)
Recorremos la lista original y los ubicamos usando el mapa de 'Sumas', haciendo '++' para el siguiente

*/

/*
Messi (10); Penaldo (7); Pelé (10); Redondo (5); Maldini (3); Zidane (10);
Di maria (11); Barros Schelotto (7); Palermo (9); Riquelme (10); Ronaldo (9);
Rivaldo (11); De Paul (7); Iniesta (8); Mascherano (14); Kross (8)

para simplificacion , voy a resumir los jugadores/camiseta como: Messi (10) -> M(10)

Paso 1: determino el rango y cuento las frecuencias:
El rango es de la camiseta número 1 hasta la camiseta numero 99.

empiezo a leer el arreglo original:

leo M(10), pos[10]+1 -> [0,0,0,...,1,0,0,0,...,0]
leo P(7), pos[7]+1 -> [0,0,...,1,0,0,1,0,0,...,0]
leo P(10), pos[10]+1 -> [0,0,...,1,0,0,2,0,0,...,0]
leo R(5), pos[5]+1 -> [0,0,0,0,0,1,0,1,0,0,2,0,...,0]
leo M(3), pos[3]+1 -> [0,0,0,1,0,1,0,1,0,0,2,0,...,0]
leo Z(10), pos[10]+1 -> [0,0,0,1,0,1,0,1,0,0,3,0,...,0]
leo D(11), pos[11]+1 -> [0,0,0,1,0,1,0,1,0,0,3,1,0,...,0]
leo B(7), pos[7]+1 -> [0,0,0,1,0,1,0,2,0,0,3,1,0,...,0]
leo P(9), pos[9]+1 -> [0,0,0,1,0,1,0,2,0,1,3,1,0,...,0]
leo R(10), pos[10]+1 -> [0,0,0,1,0,1,0,2,0,1,4,1,0,...,0]
leo R(9), pos[9]+1 -> [0,0,0,1,0,1,0,2,0,2,4,1,0,...,0]
leo R(11), pos[11]+1 -> [0,0,0,1,0,1,0,2,0,2,4,2,0,...,0]
leo D(7), pos[7]+1 -> [0,0,0,1,0,1,0,3,0,2,4,2,0,...,0]
leo I(8), pos[8]+1 -> [0,0,0,1,0,1,0,3,1,2,4,2,0,...,0]
leo M(14), pos[14]+1 -> [0,0,0,1,0,1,0,3,1,2,4,2,0,0,1,0...,0]
leo K(8), pos[8]+1 ->  [0,0,0,1,0,1,0,3,2,2,4,2,0,0,1,0...,0]
3, 1 - 5, 1 - 7, 3 - 8, 2 - 9, 2 - 10, 4 - 11, 2 - 12, 0 - ... - 14, 1 - 15, 0 - ...


Paso 2: Calcular las Sumas Acumuladas:
Fórmula: Sumas[i] = Sumas[i-1] + Frecuencias[i-1], arrancando con Sumas[0] = 0.

sumas[0] = 0
sumas[1] = 0
sumas[2] = 0
sumas[3] = sumas[2] + frec[2] = 0
sumas[4] = sumas[3] + frec[3] = 0 + 1 = 1
sumas[5] = sumas[4] + frec[4] = 1 + 0 = 1
sumas[6] = sumas[5] + frec[5] = 1 + 1 = 2
sumas[7] = sumas[6] + frec[6] = 2 + 0 = 2
sumas[8] = sumas[7] + frec[7] = 2 + 3 = 5
sumas[9] = sumas[8] + frec[8] = 5 + 2 = 7
sumas[10] = sumas[9] + frec[9] = 7 + 2 = 9
sumas[11] = sumas[10] + frec[10] = 9 + 4 = 13
sumas[12] = sumas[11] + frec[11] = 13 + 2 = 15
sumas[13] = sumas[12] + frec[12] = 15 + 0 = 15
sumas[14] = sumas[13] + frec[13] = 15 + 0 = 15
sumas[15] = sumas[14] + frec[14] = 15 + 1 = 16
sumas[16] = sumas[15] + frec[15] = 16 + 0 = 16
.
.
.
sumas[99] = sumas[98] + frec[98] = 16 + 0 = 16

                     3  4  5  6  7  8  9 10  11  12  13  14  15
arrSumas = [0, 0, 0, 0, 1, 1, 2, 2, 5, 7, 9, 13, 15, 15, 15, 16, ..., 16]


Paso 3: Ubicación Final de los Elementos (De izquierda a derecha)
Recorremos la lista original y los ubicamos usando el mapa de 'Sumas', haciendo '++' para el siguiente

arrFinal , con 16 espacios (del 0 al 15) (la cantidad de elementos que hay)

M(10) --> sumas[10] = 9, voy al indice 9. sumas[10] pasa a 10.
leo P(7) --> sumas[7] = 2, voy al indice 2. sumas[7] pasa a 3
leo P(10) --> sumas[10] = 10, voy al indice 10. sumas[10] pasa a 11
leo R(5) --> sumas[5] = 1, voy al indice 1. sumas[5] pasa a 2
leo M(3) --> sumas[3] = 0, voy al indice 0, sumas[3] pasa a 1
leo Z(10) --> sumas[10] = 11, voy al indice 11. sumas[10] pasa a 12
leo D(11) --> sumas[11] = 13, voy al indice 13. sumas[11] pasa a 14
leo B(7) --> sumas[7] = 3, voy al indice 3. sumas[7] pasa a 4
leo P(9) --> sumas[9] = 7, voy al indice 7. sumas[9] pasa a 8
leo R(10) --> sumas[10] = 12, voy al indice 12. sumas[10] pasa a 13
leo R(9) --> sumas[9] = 8, voy al indice 8. sumas[9] pasa a 9
leo R(11) --> sumas[11] = 14, voy al indice 14. sumas[11] pasa a 15
leo D(7) --> sumas[7] = 4, voy al indice 4. sumas[7] pasa a 5
leo I(8) --> sumas[8] = 5, voy al indice 5. sumas[8] pasa a 6
leo M(14) --> sumas[14] = 15, voy al indice 15. sumas[14] pasa a 16
leo K(8) --> sumas[8] = 6, voy a lindice 6. sumas[8] pasa a 7

ArregloFinal = [M(3), R(5), P(7), B(7), D(7), I(8), K(8), P(9), R(9), M(10), P(10), Z(10), R(10), D(11), R(11), M(14)]

O(n + k), siendo n la cantidad de elementos y k la cantidad del rango. como K es un numero constante y conocido (rango enumerable), k = 99. O(n + 99) = O(n). k es fijo y acotado, se comporta como una constante. el orden final es O(n).

Además, el algoritmo planteado es un algoritmo estable, por lo que el orden relativo del arreglo original, se mantiene con el final. (Messi(10) aparece primero que Pelé(10)) Se mantiene gracias a que en el paso 3, cada vez que guardamos el elemento en su indice, aumentamos por 1 su suma. entonces el próximo de ese mismo numero, va a ir despues.

*/
