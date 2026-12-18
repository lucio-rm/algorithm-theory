package extraPremium

/*
ejercicio 6: Primitiva de ABB (Propiedad de Orden)
Dado un Arbol Binario de Busqueda (ABB), implementar una primitiva CantidadEnRango(desde K, hasta K) int que devuelva la cantidad de elementos almacenados en el arbol cuyas claves se encuentren comprendidas en el intervalo cerrado [desde, hasta].
Restriccion: La complejidad DEBE ser O(log N + C), donde C es la cantidad de nodos dentro del rango. No se evaluara como correcto si el algoritmo recorre la totalidad de los nodos del arbol.
Justificar la complejidad.
*/

/*
planteo:
Aca el enunciado te dice: "No se evaluara como correcto si recorre la totalidad de los nodos". Esto es un grito de: ¡HACE PODA!
La Poda significa poner un IF antes de llamar a la recursion.
Si el rango que busco es [10, 20], y estoy parado en el nodo 5... ¿Tiene sentido que llame a mi hijo izquierdo? NO, porque todos los que estan a mi izquierda son menores a 5. Ahi te ahorraste de recorrer medio arbol.
*/

type nodoAbb[K comparable, V any] struct {
	clave     K
	dato      V
	izquierdo *nodoAbb[K, V]
	derecho   *nodoAbb[K, V]
}

type abb[K comparable, V any] struct {
	raiz     *nodoAbb[K, V]
	cantidad int
	cmp      func(K, K) int
}

func (arbol *abb[K, V]) CantidadEnRango(desde K, hasta K) int {
	if arbol.raiz == nil {
		return 0
	}
	return cuentoRangoRecursivo(arbol.raiz, desde, hasta, arbol.cmp)
}

// Ojo aca: La funcion auxiliar recibe un *nodoAbb, no el arbol completo.
func cuentoRangoRecursivo[K comparable, V any](nodo *nodoAbb[K, V], desde K, hasta K, cmp func(K, K) int) int {
	if nodo == nil {
		return 0
	}

	cantidad := 0

	// PODA IZQUIERDA: Solo voy a la izq si mi clave actual es MAYOR al limite inferior (desde).
	if cmp(nodo.clave, desde) > 0 {
		cantidad += cuentoRangoRecursivo(nodo.izquierdo, desde, hasta, cmp)
	}

	// ACCION EN MI NODO: ¿Estoy dentro del rango? Si es asi, sumo 1.
	if cmp(nodo.clave, desde) >= 0 && cmp(nodo.clave, hasta) <= 0 {
		cantidad += 1
	}

	// PODA DERECHA: Solo voy a la der si mi clave actual es MENOR al limite superior (hasta).
	if cmp(nodo.clave, hasta) < 0 {
		cantidad += cuentoRangoRecursivo(nodo.derecho, desde, hasta, cmp)
	}

	return cantidad
}

/*
Complejidad:
Temporal: O(log N + C) donde C es la cantidad de elementos dentro del rango.
Explicacion obligatoria para el parcial: Al aplicar la Poda (los IFs antes de las llamadas recursivas), el algoritmo descarta ramas enteras que matematicamente no pueden contener elementos del rango. En promedio, bajar por el arbol hasta encontrar los limites cuesta O(log N). Luego, recolectar (sumar) los C elementos validos cuesta O(C). Por lo tanto, no recorremos los N nodos, resultando en O(log N + C).
*/
