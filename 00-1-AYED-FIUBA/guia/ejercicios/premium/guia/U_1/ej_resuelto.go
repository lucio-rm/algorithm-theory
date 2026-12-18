package u1

/*
Implementar la primitiva de la pila func (pila PilaDinamica[T]) Miltitop(n
int) []T, que devuelve un arreglo de tamaño n con los n topes de la pila (los
primeros n elementos si estos fueran desapilados), sin utilizar estructuras auxiliares.
Si la pila tiene menos de n elementos, el arreglo/slice debe ser del tamaño de la pila.
Indicar el orden de complejidad de la primitiva.
*/

type PilaDinamica[T any] struct {
	datos    []T
	cantidad int
}

func (pila PilaDinamica[T]) Miltitop(n int) []T {
	cant := min(n, pila.cantidad)
	topes := make([]T, cant)
	for i := 0; i < cant; i++ {
		topes[i] = pila.datos[pila.cantidad-i-1]
	}
	return topes
}
