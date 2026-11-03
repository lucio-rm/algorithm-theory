package u5

/*

pag 28 - 5.17:
(***) Implementar una primitiva del ABB que dado un valor entero M, una clave inicial inicio y una clave final fin, se devuelva una lista con todos los datos cuyas claves estén entre inicio y fin, que estén dentro de los primeros M niveles del árbol (considerando a la raíz en nivel 1). Indicar y justificar la complejidad temporal. Por ejemplo, si tenemos el siguiente ABB con M=3, inicio=5 y fin=15. Un resultado final serían los datos de las claves 10, 5, 8, 15, 12 (en cualquier orden).

*/

// Suponemos la estructura clásica del ABB
type nodoAbb[K comparable, V any] struct {
	clave K
	dato  V
	izq   *nodoAbb[K, V]
	der   *nodoAbb[K, V]
}

type abb[K comparable, V any] struct {
	raiz *nodoAbb[K, V]
	cmp  func(K, K) int
}

// Primitiva pública
func (arbol *abb[K, V]) RangoNiveles(M int, inicio, fin K) []V {
	var resultado []V
	// Empezamos la recursión pasándole la raíz y diciéndole que es el nivel 1
	arbol.rangoRec(arbol.raiz, M, 1, inicio, fin, &resultado)
	return resultado
}

// Función auxiliar recursiva
func (arbol *abb[K, V]) rangoRec(nodo *nodoAbb[K, V], M, nivel int, inicio, fin K, res *[]V) {
	// 1. CASO BASE: Si caímos en un nodo nulo, o superamos la profundidad M, podamos.
	if nodo == nil || nivel > M {
		return
	}

	cmpInicio := arbol.cmp(nodo.clave, inicio)
	cmpFin := arbol.cmp(nodo.clave, fin)

	// 2. PODA IZQUIERDA: Si mi clave es MAYOR al inicio del rango,
	// significa que a mi izquierda puede haber elementos válidos.
	if cmpInicio > 0 {
		arbol.rangoRec(nodo.izq, M, nivel+1, inicio, fin, res)
	}

	// 3. MI TRABAJO: Si estoy dentro del rango exacto, me guardo en la lista.
	if cmpInicio >= 0 && cmpFin <= 0 {
		*res = append(*res, nodo.dato)
	}

	// 4. PODA DERECHA: Si mi clave es MENOR al fin del rango,
	// significa que a mi derecha puede haber elementos válidos.
	if cmpFin < 0 {
		arbol.rangoRec(nodo.der, M, nivel+1, inicio, fin, res)
	}
}

/*

Justificación de la Complejidad (Leé esto con atención que te lo toman):
La complejidad temporal es O(min(N, 2^M)) (o simplemente se suele aceptar O(2^M) si M es pequeño).
¿Por qué? Porque el algoritmo en el peor de los casos visitará absolutamente todos los nodos hasta el nivel M. Como es un árbol binario, en M niveles puede haber a lo sumo 2^M - 1 nodos. Si el árbol tiene millones de elementos (N), pero te piden solo M=3 niveles, el algoritmo visitará como máximo 7 nodos.
Adicionalmente, gracias a la validación de las claves (Poda), descartamos ramas enteras que caigan fuera del rango [inicio, fin], lo que reduce drásticamente la cantidad de nodos visitados en la práctica.

*/
