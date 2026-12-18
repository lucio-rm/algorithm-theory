package extraPremium

/*
ejercicio 8: Primitiva Camino Mas Largo (AB)
Implementar una primitiva para un Arbol Binario (AB) llamada CaminoMasLargo() []T que devuelva un slice con los datos de los nodos que conforman el camino mas largo desde la raiz hasta alguna de sus hojas. Si hay empates, devolver cualquiera de ellos.
No llamar a funciones que calculen la altura de forma auxiliar.
Indicar y justificar la complejidad por Teorema Maestro.
*/
/*
planteo:
Aca tu error fue querer usar un TDA Pila. Si usas una Pila externa, se te complica ramificar (como bien te diste cuenta: "que hago cuando vuelvo atras").
Solucion: Usa la pila de ejecucion de la funcion recursiva.
Si le preguntas a tu hijo izquierdo: "Dame tu camino mas largo" (y te devuelve una lista).
Y le preguntas a tu derecho: "Dame tu camino mas largo" (te devuelve otra lista).
Vos, como padre, solo tenes que contar cual de las dos listas es mas grande, agarrar esa, ENCHUFARLE tu propio dato al principio de esa lista, y devolversela a TU padre. Magia.
*/

type ab[T any] struct {
	izquierda *ab[T]
	derecha   *ab[T]
	dato      T
}

func (arbol *ab[T]) CaminoMasLargo() []T {
	if arbol == nil {
		return []T{}
	}

	// Le pido a mis hijos sus respectivos caminos mas largos
	caminoIzq := arbol.izquierda.CaminoMasLargo()
	caminoDer := arbol.derecha.CaminoMasLargo()

	// Me fijo cual es mas largo
	if len(caminoIzq) > len(caminoDer) {
		// Si el izquierdo es mayor, creo un nuevo slice con MI dato, y le concateno el camino izquierdo
		return append([]T{arbol.dato}, caminoIzq...)
	}

	// Si el derecho es mayor (o hay empate), uso el derecho
	return append([]T{arbol.dato}, caminoDer...)
}

/*
Complejidad:
Temporal: O(N).
Justificacion por Teorema Maestro:
A = 2 (hago dos llamados recursivos, uno para cada hijo).
B = 2 (cada llamado recibe la mitad del problema asumiendo arbol balanceado).
C = 0 (comparar largos y hacer append cuesta tiempo proporcional al largo del camino, pero simplificando la operacion por nodo la consideramos base, dandonos O(N)).
De forma mas logica sin TM: El algoritmo visita TODOS y cada uno de los N nodos del arbol exactamente una vez. Por lo tanto, el tiempo de ejecucion crece linealmente con la cantidad de nodos: O(N).
*/
