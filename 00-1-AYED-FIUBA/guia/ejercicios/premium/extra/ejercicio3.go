/*
(⋆) Implementar una función que reciba un arreglo genérico e invierta su orden,
utilizando los TDAs vistos. Indicar y justificar el orden de ejecución.
*/
package extra //despues sacalo
/*
---
package ejercicios

// Supongamos que Bárbara ya tiene acceso al paquete "pila" que programó Alan,
// el cual tiene la interfaz con las primitivas: Apilar, Desapilar, EstaVacia, etc.
import "tdas/pila"

// 1. LA FIRMA DE LA FUNCIÓN:
// Ponemos [T any] justo después del nombre para avisarle a Go que esta función
// es "Genérica". La letra 'T' va a representar al tipo de dato que el usuario decida mandarnos
// (pueden ser ints, strings, etc.).
// Recibimos un slice "arreglo []T". OJO: en Go los slices se pasan por referencia,
// por lo que si modificamos este arreglo adentro, se modifica el original.
func InvertirArreglo[T any](arreglo []T) {

	// 2. CREAMOS EL TDA AUXILIAR:
	// Usamos la primitiva de creación que hizo Alan. Le pasamos el genérico [T]
	// para que la pila sepa qué tipo de cosas va a guardar (las mismas del arreglo).
	pilaAuxiliar := pila.CrearPilaDinamica[T]()

	// 3. PRIMER RECORRIDO: Llenar la pila (Apilar)
	// Recorremos el arreglo usando un for range.
	// El '_' es porque no nos importa la posición (el índice 0, 1, 2...),
	// solo nos importa el 'elemento' real que está adentro.
	for _, elemento := range arreglo {

		// Metemos el elemento en la pila. Si el arreglo era [A, B, C],
		// la pila queda con la 'C' arriba en el tope.
		pilaAuxiliar.Apilar(elemento)
	}

	// 4. SEGUNDO RECORRIDO: Vaciar la pila en el arreglo original (Desapilar)
	// Usamos un for clásico con índice 'i' porque ahora sí necesitamos
	// saber la posición exacta del arreglo que vamos a sobrescribir.
	for i := 0; i < len(arreglo); i++ {

		// pilaAuxiliar.Desapilar() saca el elemento que quedó arriba de todo.
		// En la primera vuelta, saca la 'C' y la guarda en arreglo[0].
		// En la segunda vuelta, saca la 'B' y la guarda en arreglo[1].
		// Y así sucesivamente... ¡El arreglo quedó invertido!
		arreglo[i] = pilaAuxiliar.Desapilar()
	}
}

---
*/

/*

Justificación del Orden de Ejecución (Complejidad Notación O)

El enunciado te pide indicar y justificar el orden (la complejidad temporal y espacial).
Esto es clave para aprobar.
Complejidad Temporal (Tiempo):O(N)
$Justificación: El arreglo tiene $N$ elementos. Primero hacemos un ciclo for que da $N$ vueltas para apilar.
La operación Apilar de una pila dinámica es O(1)(tiempo constante). Por lo tanto, el primer ciclo tarda O(N).
Luego hacemos otro ciclo for de $N$ vueltas para desapilar y sobrescribir. Desapilar también es O(N).
Segundo ciclo: O(n). La suma es $\mathcal{O}(N) + \mathcal{O}(N) = \mathcal{O}(2N)$, que por reglas de la notación Big-O, las constantes se ignoran y queda $\mathcal{O}(N)$ lineal.
Complejidad Espacial (Memoria): $\mathcal{O}(N)$Justificación: Para poder invertir el arreglo, tuvimos que crear una pilaAuxiliar nueva. Esa pila guardó todos los $N$ elementos del arreglo al mismo tiempo. Por ende, gastamos un espacio de memoria proporcional al tamaño de la entrada.

*/
