package u5

/*

pag 26 - 5.9:
(***) Definimos como quiebre en un árbol binario cuando ocurre que:
■ un hijo derecho tiene un solo hijo, y es el izquierdo
■ un hijo izquierdo tiene un solo hijo, y es el derecho
Implementar una primitiva para el árbol binario func (arbol Arbol) Quiebres() int que, dado un árbol binario, nos devuelva la cantidad de quiebres que tiene. La primitiva no debe modificar el árbol. La estructura del tipo Arbol es:
type Arbol struct {
	izq *Arbol
    der *Arbol
}
Indicar y justificar el orden de la primitiva, e indicar el tipo de recorrido implementado.

*/

type Arbol struct {
	izq *Arbol
	der *Arbol
}

func (arbol *Arbol) Quiebres() int {
	// 1. CASO BASE (El freno)
	if arbol == nil {
		return 0
	}

	// 2. MI TRABAJO (Reviso a mis hijos para ver si forman un quiebre)
	cant_quiebres := 0

	// ¿Tengo hijo izquierdo? Y si lo tengo... ¿Tiene SOLO hijo derecho?
	if arbol.izq != nil && arbol.izq.izq == nil && arbol.izq.der != nil {
		cant_quiebres++
	}

	// ¿Tengo hijo derecho? Y si lo tengo... ¿Tiene SOLO hijo izquierdo?
	if arbol.der != nil && arbol.der.der == nil && arbol.der.izq != nil {
		cant_quiebres++
	}

	// 3. DELEGAR (Conquista)
	// Devuelvo lo que yo encontré + lo que encuentren mis dos ramas hacia abajo
	return cant_quiebres + arbol.izq.Quiebres() + arbol.der.Quiebres()
}

/*

1. Orden del algoritmo (Complejidad): > El orden es O(N) (donde N es la cantidad de nodos del árbol).
Justificación: Por el Teorema Maestro, la ecuación de recurrencia es T(N) = 2T(N/2) + O(1). Llamamos a la función 2 veces recursivamente para abarcar todo el árbol, el problema se divide a la mitad en cada paso, y el trabajo que hacemos en cada nodo (los if comparando punteros) cuesta O(1). Todo esto da como resultado O(N), lo que tiene sentido lógico porque estamos visitando todos los nodos del árbol exactamente una vez.

2. Tipo de recorrido implementado:
Es un recorrido de tipo Pre-Order.
Justificación: Evaluamos la condición sobre el nodo actual (revisamos la forma de sus hijos) antes de hacer las llamadas recursivas para descender por las ramas izquierda y derecha.

*/
