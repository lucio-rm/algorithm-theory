package u1

import (
	"cmp"
	TDAPila "tdas/pila"
)

/*

   pag 4 - 1.11:
   (⋆⋆⋆⋆) ♠ Implementar una función que ordene de manera ascendente una
   pila de enteros sin conocer su estructura interna y utilizando como estructura
   auxiliar sólo otra pila auxiliar. Por ejemplo, la pila [ 4, 1, 5, 2, 3 ] debe
   quedar como [ 1, 2, 3, 4, 5 ] (siendo el último elemento el tope de la pila,
   en ambos casos). Indicar y justificar el orden de la función.

*/

// Usamos cmp.Ordered para poder usar los operadores > y <
func PilaSort[T cmp.Ordered](pila TDAPila.Pila[T]) {
	auxPila := TDAPila.CrearPilaDinamica[T]()

	for !pila.EstaVacia() {
		valor := pila.Desapilar()

		// Mientras el tope de la auxiliar sea MENOR al valor sacado...
		for !auxPila.EstaVacia() && auxPila.VerTope() < valor {
			// ...lo devolvemos a la original
			pila.Apilar(auxPila.Desapilar())
		}
		// Ubicamos el valor en su lugar en la auxiliar
		auxPila.Apilar(valor)
	}

	// Al terminar, auxPila tiene el MENOR arriba.
	// Al pasarlos de vuelta, el MAYOR quedará arriba en la pila original.
	for !auxPila.EstaVacia() {
		pila.Apilar(auxPila.Desapilar())
	}
}
