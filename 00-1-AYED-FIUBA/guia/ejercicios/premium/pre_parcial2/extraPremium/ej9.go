package extraPremium

/*
ejercicio 9: Iterador Interno No Estandar (ABB)
Implementar una primitiva IterarHojas(visitar func(K, V) bool) para un Arbol Binario de Busqueda (ABB).
Esta funcion debe recorrer UNICAMENTE las hojas del arbol, visitandolas en orden ascendente (de menor a mayor clave). Si la funcion 'visitar' devuelve false, la iteracion debe detenerse inmediatamente.
Indicar la complejidad del algoritmo.
*/
/*
planteo:
"Recorrer UNICAMENTE las hojas en orden ascendente".
Orden ascendente en ABB = Recorrido In-Order (Izquierda, Yo, Derecha).
Te asusto la funcion visitar que recibe K y V. Pero es una tonteria: la funcion visitar "alguien" la escribio en el main (el usuario). A vos no te importa que hace adentro. Vos solo tenes que LLAMARLA pasandole nodo.clave y nodo.dato cuando encuentres una hoja.
Y OJO: la funcion visitar devuelve un bool. Si es false, tenes que propagar ese false hacia arriba como un chisme para que se corte toda la recursion al instante.
*/

func (arbol *abb[K, V]) IterarHojas(visitar func(K, V) bool) {
	if arbol.raiz == nil {
		return
	}
	iterarHojasRec(arbol.raiz, visitar)
}

func iterarHojasRec[K comparable, V any](nodo *nodoAbb[K, V], visitar func(K, V) bool) bool {
	if nodo == nil {
		return true // true significa "todo ok, sigamos recorriendo"
	}

	// 1. Voy a la IZQUIERDA (In-Order)
	if !iterarHojasRec(nodo.izquierdo, visitar) {
		return false // Si mi hijo izq me devuelve false, corto todo y devuelvo false
	}

	// 2. Proceso MI NODO. ¿Soy hoja?
	if nodo.izquierdo == nil && nodo.derecho == nil {
		// Soy hoja, entonces llamo a visitar con mi clave y mi dato
		if !visitar(nodo.clave, nodo.dato) {
			return false // Si el usuario decidio cortar aca, devuelvo false
		}
	}

	// 3. Voy a la DERECHA (In-Order)
	if !iterarHojasRec(nodo.derecho, visitar) {
		return false
	}

	return true // Si llegue hasta aca, todo salio bien
}

/*
Complejidad:
Temporal: O(N) en el peor de los casos.
Justificacion: Para poder encontrar todas las hojas en orden, estamos obligados a hacer un recorrido completo In-Order del arbol. Visitaremos cada nodo interno para poder llegar a sus hojas. Dado que visitamos cada uno de los N nodos una vez, la complejidad es lineal O(N). (Si la funcion cortar devuelve false prematuramente, el tiempo será proporcional a la cantidad de nodos visitados hasta ese momento).
*/
