package diccionario

import "tdas/pila"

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

type iteradorAbb[K comparable, V any] struct {
	pila  pila.Pila[*nodoAbb[K, V]]
	arbol *abb[K, V]
	desde *K
	hasta *K
}

func CrearABB[K comparable, V any](funcionCmp func(K, K) int) DiccionarioOrdenado[K, V] {
	return &abb[K, V]{
		raiz: nil,
		cmp:  funcionCmp,
	}
}

// con esto empezamos a buscar
func (arbol *abb[K, V]) buscarNodo(actual *nodoAbb[K, V], padre *nodoAbb[K, V], clave K) (*nodoAbb[K, V], *nodoAbb[K, V]) {
	if actual == nil {
		return nil, padre
	}
	comparacion := arbol.cmp(clave, actual.clave)
	if comparacion == 0 {
		return actual, padre
	} else if comparacion < 0 {
		return arbol.buscarNodo(actual.izquierdo, actual, clave)
	}
	return arbol.buscarNodo(actual.derecho, actual, clave)
}

func buscarReemplazo[K comparable, V any](nodo *nodoAbb[K, V]) *nodoAbb[K, V] {
	actual := nodo.derecho
	for actual.izquierdo != nil {
		actual = actual.izquierdo
	}
	return actual
}

// primitivas del diccionario
func (arbol *abb[K, V]) Guardar(clave K, dato V) {
	nodo, padre := arbol.buscarNodo(arbol.raiz, nil, clave)

	//si ya existe pisamos el dato y terminamos
	if nodo != nil {
		nodo.dato = dato
		return
	}

	//y si no existe lo creamos
	nuevoNodo := &nodoAbb[K, V]{clave: clave, dato: dato}

	if padre == nil {
		arbol.raiz = nuevoNodo
	} else if arbol.cmp(clave, padre.clave) < 0 {
		padre.izquierdo = nuevoNodo
	} else {
		padre.derecho = nuevoNodo
	}
	arbol.cantidad++
}

func (arbol *abb[K, V]) Pertenece(clave K) bool {
	nodo, _ := arbol.buscarNodo(arbol.raiz, nil, clave)
	return nodo != nil
}

func (arbol *abb[K, V]) Obtener(clave K) V {
	nodo, _ := arbol.buscarNodo(arbol.raiz, nil, clave)
	if nodo == nil {
		panic("La clave no pertenece al diccionario")
	}
	return nodo.dato
}

func (arbol *abb[K, V]) Borrar(clave K) V {
	nodo, padre := arbol.buscarNodo(arbol.raiz, nil, clave)
	if nodo == nil {
		panic("La clave no pertenece al diccionario")
	}

	datoBorrado := nodo.dato

	//caso 3: tiene 2 hijos
	if nodo.izquierdo != nil && nodo.derecho != nil {
		reemplazo := buscarReemplazo(nodo)
		claveReemplazo, datoReemplazo := reemplazo.clave, reemplazo.dato

		arbol.Borrar(claveReemplazo) //al borrar el reemplazo, la cantidad tendría que bajar ahí adentro

		nodo.clave, nodo.dato = claveReemplazo, datoReemplazo
		return datoBorrado
	}

	// caosos 1 y 2: 0 o un hijo
	var hijo *nodoAbb[K, V]
	if nodo.izquierdo != nil {
		hijo = nodo.izquierdo
	} else {
		hijo = nodo.derecho
	}

	if padre == nil {
		arbol.raiz = hijo
	} else if arbol.cmp(clave, padre.clave) < 0 {
		padre.izquierdo = hijo
	} else {
		padre.derecho = hijo
	}

	arbol.cantidad--
	return datoBorrado
}

func (arbol *abb[K, V]) Cantidad() int {
	return arbol.cantidad
}

// iteradores internos (en in-order)
func (arbol *abb[K, V]) Iterar(visitar func(clave K, dato V) bool) {
	arbol.IterarRango(nil, nil, visitar)
}

func (arbol *abb[K, V]) IterarRango(desde *K, hasta *K, visitar func(clave K, dato V) bool) {
	arbol.iterarRangoRecursivo(arbol.raiz, desde, hasta, visitar)
}

func (arbol *abb[K, V]) iterarRangoRecursivo(nodo *nodoAbb[K, V], desde *K, hasta *K, visitar func(clave K, dato V) bool) bool {
	if nodo == nil {
		return true
	}

	if desde == nil || arbol.cmp(nodo.clave, *desde) > 0 {
		if !arbol.iterarRangoRecursivo(nodo.izquierdo, desde, hasta, visitar) {
			return false
		}
	}

	if (desde == nil || arbol.cmp(nodo.clave, *desde) >= 0) && (hasta == nil || arbol.cmp(nodo.clave, *hasta) <= 0) {
		if !visitar(nodo.clave, nodo.dato) {
			return false
		}
	}

	if hasta == nil || arbol.cmp(nodo.clave, *hasta) < 0 {

		if !arbol.iterarRangoRecursivo(nodo.derecho, desde, hasta, visitar) {
			return false
		}
	}

	return true
}

// iteradores externos (en in-order)
func (arbol *abb[K, V]) Iterador() IterDiccionario[K, V] {
	return arbol.IteradorRango(nil, nil)
}

func (arbol *abb[K, V]) IteradorRango(desde *K, hasta *K) IterDiccionario[K, V] {
	iter := &iteradorAbb[K, V]{
		pila:  pila.CrearPilaDinamica[*nodoAbb[K, V]](),
		arbol: arbol,
		desde: desde,
		hasta: hasta,
	}
	iter.apilarIzquierdos(arbol.raiz)
	return iter
}

func (iter *iteradorAbb[K, V]) apilarIzquierdos(nodo *nodoAbb[K, V]) {
	// lo mejoramos
	if nodo == nil {
		return
	}
	if iter.desde != nil && iter.arbol.cmp(nodo.clave, *iter.desde) < 0 {
		iter.apilarIzquierdos(nodo.derecho)
	} else if iter.hasta != nil && iter.arbol.cmp(nodo.clave, *iter.hasta) > 0 {
		iter.apilarIzquierdos(nodo.izquierdo)

	} else {
		iter.pila.Apilar(nodo)
		iter.apilarIzquierdos(nodo.izquierdo)
	}
}

func (iter *iteradorAbb[K, V]) HayAlgoMas() bool {
	return !iter.pila.EstaVacia()
}

func (iter *iteradorAbb[K, V]) VerActual() (K, V) {
	if !iter.HayAlgoMas() {
		panic("El iterador termino de iterar")
	}
	nodo := iter.pila.VerTope()
	return nodo.clave, nodo.dato
}

func (iter *iteradorAbb[K, V]) Avanzar() {
	if !iter.HayAlgoMas() {
		panic("El iterador termino de iterar")
	}
	nodo := iter.pila.Desapilar()

	iter.apilarIzquierdos(nodo.derecho)
}
