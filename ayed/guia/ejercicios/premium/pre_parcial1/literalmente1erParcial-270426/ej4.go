package literalmente1erparcial270426

/*

El banco Castilla está auditando una serie de transacciones. Cada transacción tiene un monto entero (positivo o negativo).

Se sospecha que algunas operaciones fueronfragmentadas para ocultar movimientos grandes fraudulentos. En particular, quieren saber si existen dos transacciones cuyo monto combinado sea exactamente igual a un valor objetivo K.

Dado un slice de transacciones y un entero K, implementar una función existenTransacciones(transacciones int[], K int) bool , que devuelva si existen dos valores distintos cuya suma sea exactamente K.

Indicar y justificar la complejidad del algoritmo implementado.


*/
import (
	TDADiccionario "tdas/diccionario"
)

func ExistenTransacciones(transacciones []int, k int) bool {
	// Creamos un diccionario.
	// Las claves serán los montos de las transacciones que ya visitamos.
	// El valor no nos importa realmente en este caso, podemos guardar 'true' o un entero cualquiera.
	vistos := TDADiccionario.CrearHash[int, bool]()

	// Recorremos el slice de transacciones una sola vez
	for _, transaccion := range transacciones {

		// Calculamos el valor complementario que necesitamos para llegar a K
		complemento := k - transaccion

		// Nos fijamos si ese complemento ya pasó antes y lo tenemos guardado
		if vistos.Pertenece(complemento) {
			// ¡Encontramos el par!
			// La transacción actual + el complemento que vimos antes suman K.
			return true
		}

		// Si no lo encontramos, guardamos la transacción actual en el diccionario
		// para que pueda ser el 'complemento' de alguna transacción futura.
		vistos.Guardar(transaccion, true)
	}

	// Si terminamos de revisar todas las transacciones y no encontramos el par
	return false
}

/*
Complejidad Temporal: O(N)
Iteramos a través del arreglo de transacciones exactamente una vez usando un bucle for, lo cual toma tiempo O(N), siendo N la cantidad de transacciones en el slice.

En cada iteración, realizamos dos operaciones sobre el Diccionario (Hash):
Pertenece y, opcionalmente, Guardar. Asumiendo que contamos con una buena función de hashing que minimiza las colisiones, estas operaciones tienen una complejidad promedio de O(1).
Por lo tanto, la complejidad total es N x O(1) = O(N). No hay bucles anidados.

Complejidad Espacial: O(N)
En el peor de los casos (cuando no existe el par y guardamos todas las transacciones), el Diccionario vistos almacenará hasta N elementos. Por lo tanto, el espacio adicional requerido escala linealmente con el tamaño de la entrada.¿Por qué esta es la mejor solución?
*/
