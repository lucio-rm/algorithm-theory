package extra

/*

En nuestro juego Final Fantasy Algorithms, cada personaje tiene una iniciativa inicial.
Queremos implementar un "hechizo de aceleración" que duplica la iniciativa d elos K personajes más lentos (los que tienen menor iniciativa actual).

Escribir una función en Go HechizoAceleracion( personajes[] int, k int) []int que reciba un arreglo con las iniciativas iniciales y el numero k.
La funcion debe devolver un nuevo arreglo con las iniciativas actualizadas tras lanzar el hechizo a los K más lentos.

Restricciones: el orden de los elementos en el arreglo de salida debe mantenerse igual al orden original.
La solución debe tener complejidad O(n + klogn). Justificar.

*/

/*

borrador:
O(n+klogn)
siendo n la cantidad de personajes (n = len(pers))
y k logn, siendo Desencolar K veces

el O(n) lo uso creando un Heap de minimos
y el Klogn lo uso desencolando k veces (siempre y cuando k sea menor igual a la cant de personajes)

se me complica pensar cómo hago para mantener el ordende los elementos del arreglo original en la salida.
ya siendo actualizado.
no puedo crear un TDA porque ya el array que me dan es []int
pero puedo implementarlo internamente para mantener cierto orden.
total yo se que

personajes[n1] = n2
siendo n1 = 0, 1, 2, ..., len(personajes), el "nombre" de cada personaje y el "orden" que tiene que mantener.
y n2 = iniciativa


e igualmente yo sé que si hago otro for para recorrer y ordenarlo, voy a sumar otro O(n), pero si es:
si me queda O(n + klogn + n) = O(2n + klogn) = O(n + klogn), osea que me chupa un huevo hacer otro for en este caso, mientras tenga la cantidad fija y limitada de for, puedo hacerlo.

puedo armar 2 listas. una

*/
import cola_prioridad "tdas/cola_prioridad"

const DUPLICO = 2

type actualizado struct {
	ini   int
	orden int
}

func CrearActualizado(arr []int) []actualizado {
	tope := len(arr)
	transformado := make([]actualizado, tope)

	for i := 0; i < tope; i++ {
		var valor actualizado
		valor.ini = arr[i]
		valor.orden = i
		transformado[i] = valor
	}
	return transformado
}

func HechizoAceleracion(personajes []int, k int) []int {
	pTotal := len(personajes)
	if k > pTotal {
		panic("No se puede duplicar mas personajes de los que ya existen.")
	}

	funcMin := func(a, b actualizado) int {
		return b.ini - a.ini
	}

	resultado := make([]int, pTotal)
	copy(resultado, personajes)

	transformo := CrearActualizado(personajes)
	heap := cola_prioridad.CrearHeapArr(transformo, funcMin)

	for i := 0; i < k; i++ {

		if heap.EstaVacia() {
			break
		}

		personajeLento := heap.Desencolar()

		personajeLento.ini = personajeLento.ini * DUPLICO

		resultado[personajeLento.orden] = personajeLento.ini

	}

	return resultado
}

/*
Justificacion de la complejidad total:
CrearActualizado vale O(n)
CrearHeapArr vale O(n)
el for realizado es "k" veces (por el k<=)
y adentro del for realizo Desencolar -> que vale logn, y despues operaciones O(1)
y despues todas operaciones O(1) (cambiar valores de array, if, etc.)

La complejidad total es: O(n + n + klogn) = O(2n + klogn) = O(n + klogn)
*/
