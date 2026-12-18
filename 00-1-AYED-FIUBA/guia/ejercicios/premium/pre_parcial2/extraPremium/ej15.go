package extraPremium

/*
ejercicio 15: Primitiva AB -> EsHeap
Implementar una primitiva para el Arbol Binario (AB) llamada EsHeapMinimo(cmp func(T,T) int) bool.
Esta primitiva debe verificar si el arbol binario sobre el cual se invoca cumple con TODAS las propiedades estructurales y de orden necesarias para ser considerado un Heap de Minimos valido.
Recordar que un Heap no solo debe cumplir el orden (padre menor a hijos), sino que ademas debe ser un arbol binario COMPLETO (o izquierdista).
Explicar que recorrido o estrategia utilizaste e indicar la complejidad del algoritmo.
*/
/*
planteo:
Aca nos dan un Arbol Binario cualquiera (con punteros izq y der) y nos piden verificar si tiene la ESTRUCTURA y el ORDEN de un Heap.
Orden: Para todo nodo, sus hijos deben ser mayores.
Estructura: Tiene que ser un arbol binario COMPLETO (o izquierdista). Esto significa que se llena de arriba hacia abajo y de izquierda a derecha sin dejar huecos nulos.

¿Como valido que un arbol es completo (izquierdista)?
Con un BFS (Por niveles).
En un BFS de un arbol completo, si alguna vez me encuentro con un nodo nulo/nil, SIGNIFICA QUE YA NO PUEDE HABER NINGUN NODO NO-NULO DESPUES.
Si me encuentro un nil, y en la proxima iteracion de la cola saco un nodo con datos, el arbol tiene huecos y devuelve false.
*/

import "tdas/cola"

func (arbol *ab[T]) EsHeapMinimo(cmp func(T, T) int) bool {
	if arbol == nil {
		return true
	}

	c := cola.CrearColaEnlazada[*ab[T]]()
	c.Encolar(arbol)

	// Esta flag (bandera) se activa la primera vez que veo un nil.
	// Si se activa, y despues veo un nodo real, significa que el arbol no es completo.
	encontreNulo := false

	for !c.EstaVacia() {
		nodoActual := c.Desencolar()

		if nodoActual == nil {
			encontreNulo = true
		} else {
			// Si ya habia visto un nulo antes, pero ahora tengo un nodo real: ¡Tiene huecos!
			if encontreNulo {
				return false
			}

			// Chequeo propiedad de ORDEN de Heap de minimos (Padre menor que hijos)
			if nodoActual.izquierda != nil {
				// cmp(A,B) > 0 significa A > B. Si padre (actual) > hijoIzq... rompe
				if cmp(nodoActual.dato, nodoActual.izquierda.dato) > 0 {
					return false
				}
			}
			if nodoActual.derecha != nil {
				if cmp(nodoActual.dato, nodoActual.derecha.dato) > 0 {
					return false
				}
			}

			// Encolo ambos hijos (incluso si son nulos, para que la logica del flag funcione)
			c.Encolar(nodoActual.izquierda)
			c.Encolar(nodoActual.derecha)
		}
	}

	return true
}

/*
Complejidad:
Temporal: O(N).
Explicacion: El algoritmo realiza un recorrido por niveles (BFS) utilizando una Cola auxiliar. En el peor de los casos (si el arbol efectivamente cumple la propiedad y no hay retornos tempranos), se encolara y desencolara cada uno de los N nodos exactamente una vez. Las operaciones sobre la cola, los checks de nulos y las comparaciones de datos toman tiempo constante O(1). Por ende, el recorrido completo toma O(N) proporcional a la cantidad de nodos en el arbol.
Espacial: O(N). Al ser un recorrido por niveles, en el nivel más bajo (las hojas), la cola almacenara a lo sumo (N/2)+1 elementos simultaneamente, lo cual escala de forma lineal respecto al tamaño de la entrada.
*/
