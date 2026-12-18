package final_130726

/*
Enunciado ejercicio 5:

Implemnetar para la Pila Dinámica la *primitiva* Topear(elem T) que saque a *elem* del lugar donde se encuentre en la pila y lo ubique como tope de la pila. Si *elem* no se encuentra en la pila, debe terinarse con *panic*.

Indicar y justificar la complejidad de la primitiva implementada.

*/

type pila[T comparable] struct { // Fijate que puse "comparable" para poder usar ==
	datos    []T
	cantidad int
}

func (p *pila[T]) Topear(elem T) {
	if p.cantidad == 0 {
		panic("La pila esta vacia")
	}

	// 1. Buscamos el índice del elemento
	indiceEncontrado := -1
	for i := 0; i < p.cantidad; i++ {
		if p.datos[i] == elem {
			indiceEncontrado = i
			break
		}
	}

	// 2. Si no lo encontramos, panic
	if indiceEncontrado == -1 {
		panic("Elemento no encontrado en la pila")
	}

	// 3. Si ya esta en el tope, no hacemos nada
	if indiceEncontrado == p.cantidad-1 {
		return
	}

	// 4. Lo guardamos, desplazamos el resto a la izquierda, y lo ponemos al tope
	elemTope := p.datos[indiceEncontrado]

	// Hacemos shift de todo lo que estaba a la "derecha" (arriba en la pila) del elemento
	for i := indiceEncontrado; i < p.cantidad-1; i++ {
		p.datos[i] = p.datos[i+1]
	}

	p.datos[p.cantidad-1] = elemTope
}

/*
Complejidad:
Temporal: O(n), donde n es la cantidad de elementos en la pila. En el peor caso (el elemento está en la base, índice 0), tardamos O(n) iteraciones en encontrarlo, y O(n) iteraciones extra en hacer el desplazamiento. En la notación asintótica O(2n) = O(n).

Espacial: O(1). Modificamos el arreglo original (In-Place), utilizando solo variables auxiliares que ocupan memoria constante.
*/
