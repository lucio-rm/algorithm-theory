package extraEm

/*
Implementar una primitiva que devuelva el k-ésimo elemento desde el final en una única iteracion, O(n) tiempo y O(1) espacio.
*/
type nnodoLista[T any] struct {
	dato      T
	siguiente *nnodoLista[T]
}

type llistaEnlazada[T any] struct {
	primero *nnodoLista[T]
	ultimo  *nnodoLista[T]
	largo   int
}

func (lista *llistaEnlazada[T]) KesimoElem(k int) *nnodoLista[T] {
	// Validamos k menor o igual a cero, o si piden un k mayor al largo disponible
	if k <= 0 || lista.largo < k || lista.primero == nil {
		return nil
	}

	// Si k es exactamente el largo, es el primero (O(1) directo)
	if lista.largo == k {
		return lista.primero
	}

	// Usamos tu cuenta matemática perfecta
	hastaAHI := lista.largo - k
	actual := lista.primero

	// Una única iteración de exactamente (largo - k) pasos
	for i := 0; i < hastaAHI; i++ {
		actual = actual.siguiente
	}

	return actual
}
