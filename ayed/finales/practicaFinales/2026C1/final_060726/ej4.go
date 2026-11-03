package final_060726

/*

Implementar una funcnióń que reciba un arreglo de números positivos, y devuelva un arreglo con el 'siguiente mayor' de cada uno de los elementos del arreglo original.
El 'siguiente mayor' del elemento en la posición 'i' es el primer elemento a la derecha de 'i' que es mayor al elemento 'i'.
En caso de no existir, definir como -1. La función debe ejecutar en O(n), siendo n el largo del arreglo.
Justificar el orden de la función.
Ayuda: pensar en usar alguno de los TDAs vistos durante la cursada. Ejemplos:

siguienteMayor([20, 10, 1, 15, 25, 5]) -> [25, 15, 25, -1, -1]
siguienteMayor([1, 2, 3, 4, 5]) -> [2, 3, 4, 5, -1]
siguienteMayor([5, 4, 3, 2, 1]) -> [-1, -1, -1, -1, -1]
siguienteMayor([6, 8, 4, 32]) -> [8, 32, 32, -1]
siguienteMayor([13, 6, 5, 11]) -> [-1, 11, 11, -1]
siguienteMayor(10]) -> [-1]

*/
/*
Planteo:
Te dan un arreglo y para cada numero tenes que encontrar el primer numero a su derecha que sea mas grande. Y te obligan a que sea O(N).
Si haces un for adentro de otro for (fuerza bruta), es O(N^2) y desaprobas.

Aca el TDA salvador es la PILA (esto es un patron clasico llamado "Pila Monotona").
La idea es recorrer el arreglo de izquierda a derecha.
En la pila vamos a ir guardando los INDICES de los elementos que todavia estan esperando encontrar a alguien mas grande que ellos.
Si el numero que estoy leyendo ahora mismo es MAS GRANDE que el numero cuyo indice esta en el tope de la pila... ¡Eureka! Encontre el "siguiente mayor" de ese elemento. Lo desapilo y lo anoto en mi arreglo de resultados.
Repito esto con el tope de la pila hasta que la pila quede vacia o el numero actual no le gane al tope. Despues, apilo el indice actual.
*/

import TDAPila "tdas/pila"

func SiguienteMayor(arr []int) []int {
	n := len(arr)
	// Inicializo el arreglo resultado todo en -1
	resultado := make([]int, n)
	for i := 0; i < n; i++ {
		resultado[i] = -1
	}

	// La pila va a guardar los INDICES de los elementos
	pila := TDAPila.CrearPilaDinamica[int]()

	for i := 0; i < n; i++ {
		actual := arr[i]

		// Mientras la pila no este vacia, y el numero actual le gane al numero que esta en la posicion del tope de la pila
		for !pila.EstaVacia() && actual > arr[pila.VerTope()] {
			indiceTope := pila.Desapilar()
			resultado[indiceTope] = actual
		}

		// Despues de limpiar a todos los que les gane, me apilo a mi mismo a esperar mi turno
		pila.Apilar(i)
	}

	return resultado
}

/*
Complejidad:
Temporal: O(N).
¿Por que es O(N) si hay un for adentro de otro for? Aca esta la justificacion clave que tenes que escribir:
Cada elemento del arreglo se APILA exactamente una vez, y se DESAPILA como maximo una vez. Por lo tanto, aunque haya un while/for anidado, las operaciones totales de la pila a lo largo de TODA la funcion nunca superan las 2*N operaciones (N apilados y N desapilados). Como 2N sigue siendo proporcional a N, el tiempo de ejecucion global es O(N) estricto.

Espacial: O(N).
En el peor de los casos (un arreglo ordenado de mayor a menor, ej: [5, 4, 3, 2, 1]), ningun elemento encuentra a alguien mayor, por lo que todos los N indices terminan guardados en la Pila al mismo tiempo.
*/
