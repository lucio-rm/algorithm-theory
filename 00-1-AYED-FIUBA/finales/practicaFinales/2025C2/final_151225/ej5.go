package final121225

/*
Enunciado ejercicio 5:

Implementar una *primitiva* para el árbol binario que determine si cumple la propiedad de Heap.
Indicar y justificar la complejidad del algoritmo implementado.

A fines del ejercicio, considerar que la estructura del árbol es la indicada en el dorso a este examen:

type arbol struct {
	izq *arbol
	der *arbol
	clave int
}
*/
/*
PLANTEO:
Para que un Árbol Binario sea un Heap válido debe cumplir dos reglas:
1. Propiedad de Heap (Asumiremos Max-Heap: padre >= a sus hijos).
2. Propiedad de Forma (Debe ser un Árbol Binario COMPLETO).
Verificar la propiedad 1 es un DFS simple.
Para verificar la 2 en O(N), podemos contar la cantidad total de nodos que hay en el árbol.
Luego, le asignamos un índice ficticio a cada nodo en la recursión (la raíz es 0, el izq es 2*i + 1, el der es 2*i + 2).
Si es un árbol completo, NINGÚN índice debe ser mayor o igual a la cantidad total de nodos. Si lo es, hay un hueco a la izquierda y por ende no es completo.
*/

type arbol struct {
	izq   *arbol
	der   *arbol
	clave int
}

func (a *arbol) CumplePropiedadHeap() bool {
	if a == nil {
		return true
	}
	cantidad := a.contarNodos()
	return a.esHeapRecursivo(0, cantidad)
}

func (a *arbol) contarNodos() int {
	if a == nil {
		return 0
	}
	return 1 + a.izq.contarNodos() + a.der.contarNodos()
}

func (a *arbol) esHeapRecursivo(indice int, cantNodos int) bool {
	if a == nil {
		return true
	}

	// 1. Verificamos la Propiedad de Forma (Árbol Completo)
	if indice >= cantNodos {
		return false // Cayó en un índice que no debería existir (hay un "hueco")
	}

	// 2. Verificamos la Propiedad de Heap (Padre >= Hijos)
	if a.izq != nil && a.clave < a.izq.clave {
		return false
	}
	if a.der != nil && a.clave < a.der.clave {
		return false
	}

	// 3. Verificamos recursivamente a los hijos
	return a.izq.esHeapRecursivo(2*indice+1, cantNodos) &&
		a.der.esHeapRecursivo(2*indice+2, cantNodos)
}

/*
COMPLEJIDAD:
Temporal: O(n). La función contarNodos recorre todo el árbol en O(n). Luego, esHeapRecursivo recorre nuevamente cada nodo una vez O(n). Por propiedades de notación O(2n) = O(n).
Espacial: O(log n) a O(n). Debido a la recursión, la pila de llamadas toma memoria proporcional a la altura del árbol, siendo O(log n) si está balanceado y O(n) en el peor caso.
*/
