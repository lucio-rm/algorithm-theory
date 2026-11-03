package u2

/*

pag 12 - 2.17:
(⋆⋆⋆⋆⋆) Tenemos un arreglo de tamaño 2n de la forma {C1, C2, C3, ...
Cn, D1, D2, D3, ... Dn}, tal que la cantidad total de elementos del arreglo
es potencia de 2 (por ende, n también lo es). Implementar un algoritmo de
División y Conquista que modifique el arreglo de tal forma que quede con
la forma {C1, D1, C2, D2, C3, D3, ..., Cn, Dn}, sin utilizar espacio
adicional (obviando el utilizado por la recursividad). ¿Cual es la complejidad
del algoritmo?
Pista: Pensar primero cómo habría que hacer si el arreglo tuviera 4 elementos
({C1, C2, D1, D2}). Luego, pensar a partir de allí el caso de 8 elementos,
etc. . . para encontrar el patrón.

*/

/*
resolucion:

yo se que len(arr) / 2, es la mitad
y que la parte izq tiene todos los Cn, y la de la derecha tiene los Dn

a b c d 1 2 3 4
a b , c d , 1 2 , 3 4
a b , 1 2 , c d , 3 4
a , b , 1, 2, c, d, 3, 4
a, 1, b , 2, c, 3, d, 4

divido el arreglo por 4, intercambio los dos del medio.
*/
// Recibe solo los dos bloques que hay que intercambiar.
// Como len(arr2) y len(arr3) siempre van a ser iguales (n/4), iteramos uno solo.
func swapeo(arr2, arr3 []int) {
	for i := 0; i < len(arr2); i++ {
		//intercambio directo sin usar variable auxiliar
		arr2[i], arr3[i] = arr3[i], arr2[i]
	}
}

func algoOrdenamientoDC(arr []int) {
	n := len(arr)

	// Caso base: Si el arreglo tiene 2 elementos o menos (ej: [C1, D1]),
	// ya está intercalado, no hay que hacer nada.
	if n <= 2 {
		return
	}

	bloque1 := n / 4
	bloque2 := n / 2
	bloque3 := bloque1 * 3 // que es lo mismo que (n * 3) / 4

	// 1. COMBINAR: Intercambiamos el bloque 2 con el bloque 3 in-place
	swapeo(arr[bloque1:bloque2], arr[bloque2:bloque3])

	// 2. CONQUISTAR: Llamadas recursivas a la mitad izquierda y a la derecha
	algoOrdenamientoDC(arr[:bloque2])
	algoOrdenamientoDC(arr[bloque2:])
}

func OficialRTA(arr *[]int) {
	// Llamamos a la función directamente desreferenciando el puntero
	algoOrdenamientoDC(*arr)
}

/*
la complejidad del algoritmo es:
utilizo el Teorema del Maestro: T(n) = A . T(n/B) + O(n^C) , siendo
A = cant. de llamados recursivos, B = en cuanto se divide el problema, C = el resto.

A = 2, tiene 2 llamados recursivos.
B = 2, divide entre mitad izquierda y derecha
C = 1, porque ignoro las operaciones constantes y las divisiones (no suman), y 1 for (es el que suma) recorre n/4 elementos

la ecuacion de recurrencia queda como: T(n) = 2 T(n/2) + O(n)
caemos al segundo caso del teorema, en el cual logb(a) = c
log2(2) = 1, c = 1, por lo tanto:
el algoritmo tiene complejidad O(n logn)

Y por último, como todo el swapeo se hizo sobre las mismas posiciones de memoria modificando los índices, el espacio extra utilizado es O(1).
*/
