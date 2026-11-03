package u2

/*

pag 11 - 2.12:
(⋆⋆⋆⋆) ♠ Implementar un algoritmo que, por división y conquista, permita
obtener la parte entera de la raíz cuadrada de un número n, en tiempo O(log n).
Por ejemplo, para n = 10 debe devolver 3, y para n = 25 debe devolver 5.

*/

//resolucion

/*
pienso la raiz como:
raiz de 10
yo se que raiz de 10 es <= 10 (se que es menor, pero tengo que poner <= por el caso de raiz de 1 o 0)
posibles = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10] n E pos, siendo n un numero entero.
entonces yo se que n E posibles.
por lo tanto, n² = 10?
el primero que busco es el de la mitad, mitad² = 10? si no, busqueda binaria nashe.
si > 10, busco parte de la izquierda, si < 10 busco parte derecha, si = 10 devuelvo.

si inicio > fin, devuelvo fin.
caso 1
medio = 5, medio² > 10, return (arr, inicio, medio-1)
[0, 1, 2, 3, 4, 5]
medio = 2, medio² < 10, return (arr, medio+1, fin)
[3, 4, 5]
medio = 4, medio² > 10, return (arr, inicio, medio-1)
[3]
medio = 3, medio² < 10, return (arr, medio+1, fin)

cae en el caso base, inicio > fin. siendo medio+1 = pos4(el 4), fin pos3(el 3)
devuelvo el 3, porque es el que más cerca está. devuelvo el "fin".


hago 3 funciones:
1. calcular cuadrado de un numero
2. calcular el array de todos los 0-n numeros
3. calcular la raiz entera
*/

/*
lo pensé mal, no hay que pensarlo como medio, sino como la mitad del numero.
no hay que pensarlo como un array real, sino como uno mas "ficticio", no se puede/tiene que trabajar
con un array/slice, ya que aumenta la complejidad.
*/

func cuadrado(n int) int {
	return n * n
}

func parteEnteraRaiz(n, ini, fin int) int {
	mitad := (ini + fin) / 2
	if cuadrado(mitad) == n {
		return mitad
	}
	if cuadrado(mitad) < n && cuadrado(mitad+1) > n {
		return mitad
	}
	if cuadrado(mitad) < n {
		return parteEnteraRaiz(n, mitad+1, fin)
	} else {
		return parteEnteraRaiz(n, ini, mitad-1)
	}
}

func ParteEnteraRaiz(n int) int {
	return parteEnteraRaiz(n, 0, n)
}
