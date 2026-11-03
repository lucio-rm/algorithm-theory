package final_090226

/*

En un colegio de Villa General Belgrano, los alumnos deben formar de la siguiente manera: primero las niñas ordenadas por altura de menor a mayor. Luego los niños, también ordenados por altura de menor a mayor.

Escribir una *función* en Go que reciba una cola de enteros (representando las alturas de los alumnos en centímetros), y devuelva 'true' si es posible que esten bien formados (considerando soĺo las alturas) o 'false' en caso contrario.
Se puede vaciar la cola sin necesidad de dejarla como se la recibió.
Indicar y justificar la complejidad de la función implementada. Se dejan ejemplos de ejecución al dorso del examen.

*/

/*
Planteo:
Acá cometiste un error lógico grave. Dijiste "Si el siguiente es menor a mí, devuelvo false".
Imaginate que la nena más alta mide 140cm, y el nene más bajo mide 120cm.
La fila sería: [130, 135, 140(nena), 120(nene), 125, 133].
Tus niñas están bien formadas y tus niños están bien formados. Pero al llegar a 140, tu código compara con 120 y como baja, devuelve FALSE.
¡MAL! La altura puede bajar EXACTAMENTE UNA VEZ, que es en la frontera entre las niñas y los niños. Si baja MÁS DE UNA VEZ, ahí sí está mal formado.
La forma de pensar esto es contar cuántas veces la altura disminuye. Si hay 0 caídas (ej, nena más alta mide menos que el nene más bajo) o 1 caída, está bien. Si hay 2 o más caídas, false.
*/

import TDACola "tdas/cola"

func BienFormados(cola TDACola.Cola[int]) bool {
	if cola.EstaVacia() {
		return true
	}

	caidas := 0
	anterior := cola.Desencolar()

	for !cola.EstaVacia() {
		actual := cola.Desencolar()

		if anterior > actual {
			caidas++
		}

		if caidas > 1 {
			return false // Si hay más de un "salto hacia abajo", están mal formados
		}

		anterior = actual
	}

	return true
}

/*
Complejidad:
Temporal: O(n), siendo n la cantidad de elementos en la cola (niños + niñas). Recorremos cada elemento de la cola exactamente una vez, desapilando de a uno por vez, lo cual es O(1) por cada iteración.
Espacial: O(1). Solo almacenamos variables locales (anterior, actual, caídas) por lo que el uso de memoria es constante. (Se aclaraba que no importaba destruir la cola original).

*/
