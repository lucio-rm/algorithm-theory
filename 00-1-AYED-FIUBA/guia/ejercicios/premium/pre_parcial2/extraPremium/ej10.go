package extraPremium

/*
ejercicio 10: Primitiva Quiebres (AB)
Definimos un "quiebre" en un camino descendente cuando la direccion cambia: por ejemplo, bajamos de un padre a su hijo izquierdo, y de ese hijo izquierdo bajamos a su hijo derecho (o viceversa).
Implementar una primitiva CantidadQuiebres() int para un Arbol Binario (AB) general que contabilice la cantidad TOTAL de quiebres que existen en todo el arbol.
Indicar la complejidad mediante el Teorema Maestro.
*/
/*
planteo:
Aca tu intuicion estuvo muy bien. Es recorrer todo el arbol, pero necesitas "recordar de donde venis".
Como el TDA AB basico no guarda a su padre, la UNICA forma de saber de donde venis es que tu padre te lo pase por parametro.
Por eso, tenes que crear una funcion envoltorio (wrapper) auxiliar.
Direcciones: 0 = soy la raiz (no vengo de ningun lado), 1 = vengo bajando por la izquierda, 2 = vengo bajando por la derecha.
*/

func (arbol *ab[T]) CantidadQuiebres() int {
	// Llamo a la auxiliar. Al arbol principal le paso direccion 0.
	return quiebresAux(arbol, 0)
}

func quiebresAux[T any](nodo *ab[T], direccion_previa int) int {
	if nodo == nil {
		return 0
	}

	quiebres_totales := 0

	// Si voy a bajar hacia mi izquierda:
	if nodo.izquierda != nil {
		// Me fijo de donde venia yo. Si yo venia bajando por la derecha (2), y ahora voy a la izq... ¡HAY QUIEBRE!
		if direccion_previa == 2 {
			quiebres_totales += 1
		}
		// Acumulo lo que encuentre mi hijo izquierdo, avisandole que bajo por la izq (1)
		quiebres_totales += quiebresAux(nodo.izquierda, 1)
	}

	// Si voy a bajar hacia mi derecha:
	if nodo.derecha != nil {
		// Si yo venia bajando por la izquierda (1), y ahora voy a la der... ¡HAY QUIEBRE!
		if direccion_previa == 1 {
			quiebres_totales += 1
		}
		// Acumulo lo que encuentre mi hijo derecho, avisandole que bajo por la der (2)
		quiebres_totales += quiebresAux(nodo.derecha, 2)
	}

	return quiebres_totales
}

/*
Complejidad:
Temporal: O(N).
Justificacion (Teorema Maestro):
La ecuacion de recurrencia es T(N) = 2 T(N/2) + O(1).
A = 2 (se realizan dos llamadas recursivas por nodo, una a la izq y otra a la der).
B = 2 (cada llamado procesa aproximadamente la mitad de los nodos).
C = 0 (las operaciones dentro de la funcion son solo if's y sumas constantes O(1)).
Como Log_B(A) = Log_2(2) = 1, y 1 > 0 (C), la complejidad es O(N^1) -> O(N).
Se visita cada nodo exactamente una vez.
*/
