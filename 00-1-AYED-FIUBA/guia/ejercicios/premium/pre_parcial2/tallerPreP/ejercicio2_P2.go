package tallerPreP

/*
Ej2: ¿Árbol paga ABL?

Implementar una primitiva para el Árbol Binario que determine si el mismo cumple propiedad de AVL.
Indicar y justificar la complejidad de algoritmo. Ojo, cuidado con la complejidad.
*/
type ab[T any] struct {
	izquierda *ab[T]
	derecha   *ab[T]
	dato      T
}

// EsAVL determina si el árbol actual cumple con las condiciones de balanceo de un AVL.
func (arbol *ab[T]) EsAVL() bool {
	esAVL, _ := validarAVLRec(arbol)
	return esAVL
}

// validarAVLRec devuelve si el subárbol es AVL y su altura actual.
func validarAVLRec[T any](nodo *ab[T]) (bool, int) {
	// Caso base: Árbol vacío está balanceado y su altura es 0
	if nodo == nil {
		return true, 0
	}

	// 1. Validamos el subárbol izquierdo
	esIzqAVL, alturaIzq := validarAVLRec(nodo.izquierda)
	if !esIzqAVL {
		return false, 0 // Si la izquierda ya falló, propagamos el falso sin calcular más
	}

	// 2. Validamos el subárbol derecho
	esDerAVL, alturaDer := validarAVLRec(nodo.derecha)
	if !esDerAVL {
		return false, 0 // Si la derecha ya falló, propagamos
	}

	// 3. Verificamos la propiedad de balanceo local de AVL
	// La diferencia de alturas absoluta entre el lado izquierdo y derecho no puede superar 1
	diferencia := alturaIzq - alturaDer
	if diferencia < -1 || diferencia > 1 {
		return false, 0 // Desbalanceado localmente
	}

	// 4. Calculamos la altura del nodo actual para sus ancestros
	// La altura de un nodo es 1 + la máxima altura entre sus hijos
	alturaActual := 1 + max(alturaIzq, alturaDer)

	return true, alturaActual
}

func max(a, b int) int {
	if a > b {
		return a
	}
	return b
}

/*
===============================================================================
                       JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
===============================================================================
Definimos N como la cantidad total de nodos en el árbol binario.

El algoritmo implementado tiene una complejidad temporal en el peor caso de O(N).
Esto se logra gracias a que es un recorrido Post-Order acoplado: en un único viaje
recursivo de abajo hacia arriba, cada nodo calcula su altura y se la transmite a
su padre directamente en los retornos de las funciones.

Se visitan exactamente los N nodos del árbol una única vez, realizando en cada
uno de ellos operaciones puramente constantes O(1) (restas lógicas y cálculos de
máximos). Por ende, el tiempo de ejecución escala de forma estrictamente lineal.
Cualquier solución que calcule la altura en una función separada llamándola por
cada nodo incurriría en un costo ineficiente de O(N^2) o O(N log N).
*/
