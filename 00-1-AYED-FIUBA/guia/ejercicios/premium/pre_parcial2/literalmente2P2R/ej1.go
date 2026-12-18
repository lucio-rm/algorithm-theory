package literalmente2p2r

/*
ejercicio 1:
Para un árbol, se define la distancia D como la mínima cantidad de nodos que es necesario atravezar hasta llegar a un nodo nulo.
Implementar en Go una primitiva Distancia() int para el arbol binario (AB) como el definido al dorso de este examen, que determine cuál es el valor de D para dicho arbol binario.
Indicar y justificar la complejidad de la primitiva implementada.

type ab[T any] struct {
	izquierda *ab[T]
	derecha *ab[T]
	dato T
}

*/

type Arbol[T any] struct {
	izq  *Arbol[T]
	der  *Arbol[T]
	dato T
}

func (ab *Arbol[T]) DistanciaD() int {
	if ab == nil {
		return 0
	}
	return 1 + min(ab.izq.DistanciaD(), ab.der.DistanciaD())
}
