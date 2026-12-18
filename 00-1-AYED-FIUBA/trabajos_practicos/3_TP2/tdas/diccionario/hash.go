package diccionario

import (
	"fmt"
	"tdas/lista"
)

// elegimos 11 como tamaño inicial porque es numero primo y reduce la cantidad de colisiones
const (
	tamInicial        = 11
	factorRedimension = 2
	factorCargaMin    = 4
	factorCargaMax    = 2
)

type parClaveValor[K comparable, V any] struct {
	clave K
	dato  V
}

type hashAbierto[K comparable, V any] struct {
	tabla    []lista.Lista[parClaveValor[K, V]]
	cantidad int
	tamanio  int
}

// Iterador Externo (recorre todo el diccionario)
type iterHash[K comparable, V any] struct {
	hash      *hashAbierto[K, V]
	iterLista lista.IteradorLista[parClaveValor[K, V]]
	indice    int // en que posicion de la tabla estariamos parados
}

func convertirABytes[K comparable](clave K) []byte {
	return []byte(fmt.Sprintf("%v", clave))
}

/*
Implementación de djb2
elegimos djb2 por su buena distribución uniforme

usamos 5381 como base (numero primo) para inicializar el hash.

((hash << 5) + hash) + uint32(b) ---> (<< 5 es lo mismo que 2⁵ = 32)
hash * 32 + hash = hash * 33.
siendo 33 numero impar que ayuda a que cada bit de la clave afecte al resultado final (minimiza colisiones).
ademas, segun investigamos, para la CPU es mucho más rápido mover bits (con <<) que hacer una multiplicación tradicional.

Los números son fijos porque son los que el autor de la funcion (Dan J. Bernstein (el 2 del djb2 porque es la segunda versión)) probó que daban menos colisiones
*/
func funcionHash(bytes []byte, tamano int) int {
	var hash uint32 = 5381
	for _, b := range bytes {
		hash = ((hash << 5) + hash) + uint32(b) // hash * 33 + byte
	}
	return int(hash) % tamano
}

func CrearHash[K comparable, V any]() Diccionario[K, V] {
	arreglo := crearTabla[K, V](tamInicial)
	return &hashAbierto[K, V]{tabla: arreglo, tamanio: tamInicial}
}

func (dicc *hashAbierto[K, V]) Guardar(clave K, dato V) {
	/*
		redimension:
		a = n/m
		siendo n la cantidad de elementos realmente en la tabla, y "m" la capacidad de la tabla ("tamanio" en nuestro caso).
		a tiene que rondar entre 2 y 3.
		pusimos como criterio que cuando sea >= 2 tenga que redimensionar al doble
	*/
	if (dicc.cantidad / dicc.tamanio) > factorCargaMax {
		dicc.redimensionar(dicc.tamanio * factorRedimension)
	}

	pos, iter := dicc.buscarClave(clave)
	nuevoPar := parClaveValor[K, V]{clave: clave, dato: dato}

	if iter.HayAlgoMas() {
		//si existe lo pisamos
		iter.Borrar()
		iter.Insertar(nuevoPar)
	} else {
		// si no existe, va al final
		dicc.tabla[pos].InsertarUltimo(nuevoPar)
		dicc.cantidad++
	}
}

func (dicc *hashAbierto[K, V]) Pertenece(clave K) bool {
	_, iter := dicc.buscarClave(clave)
	return iter.HayAlgoMas()
}

func (dicc *hashAbierto[K, V]) Obtener(clave K) V {
	_, iter := dicc.buscarClave(clave)

	// si no está entra en "panic"
	if !iter.HayAlgoMas() {
		panic("La clave no pertenece al diccionario")
	}

	return iter.VerActual().dato
}

func (dicc *hashAbierto[K, V]) Borrar(clave K) V {
	/*
		vamos a redimensionar hacia abajo cuando borramos elementos.
		el factor de carga que declaramos va a ser cuando sea menos a  0.5 (un cuarto de la tabla)
		y siempre que no baje del tamaño inicial.
	*/
	_, iter := dicc.buscarClave(clave)

	if !iter.HayAlgoMas() {
		panic("La clave no pertenece al diccionario")
	}

	datoBorrado := iter.Borrar().dato
	dicc.cantidad--

	if dicc.tamanio > tamInicial && dicc.cantidad*factorCargaMin <= dicc.tamanio {
		dicc.redimensionar(dicc.tamanio / factorRedimension)
	}

	return datoBorrado
}

func (dicc *hashAbierto[K, V]) Cantidad() int {
	return dicc.cantidad
}

// iterador interno

func (dicc *hashAbierto[K, V]) Iterar(visitar func(clave K, dato V) bool) {
	for i := 0; i < dicc.tamanio; i++ {
		listaActual := dicc.tabla[i]

		// para saber si la iteracion corto usamos
		seguirCaminando := true

		listaActual.Iterar(func(par parClaveValor[K, V]) bool {
			seguirCaminando = visitar(par.clave, par.dato)
			return seguirCaminando // si la funcion de barbara dice false, cortamos la lista
		})

		if !seguirCaminando { // si barbara corto la lista, tambien dejamos de "caminar"
			break
		}
	}

}

func (dicc *hashAbierto[K, V]) Iterador() IterDiccionario[K, V] {
	iter := &iterHash[K, V]{
		hash:   dicc,
		indice: 0,
	}
	iter.saltearVacias()
	return iter
}

func (iter *iterHash[K, V]) HayAlgoMas() bool {
	// tendria que haber algo mas si no nos "caimos" del arreglo y el iterador de la lsita actual sigue vivo
	return iter.indice < iter.hash.tamanio && iter.iterLista != nil && iter.iterLista.HayAlgoMas()
}

func (iter *iterHash[K, V]) VerActual() (K, V) {
	if !iter.HayAlgoMas() {
		panic("El iterador termino de iterar")

	}
	parActual := iter.iterLista.VerActual()
	return parActual.clave, parActual.dato
}

func (iter *iterHash[K, V]) Avanzar() {
	if !iter.HayAlgoMas() {
		panic("El iterador termino de iterar")
	}
	iter.iterLista.Avanzar()

	if !iter.iterLista.HayAlgoMas() {
		iter.indice++
		iter.saltearVacias()
	}
}

// funcion auxiliar para redimensionar la tabla de hash
func (dicc *hashAbierto[K, V]) redimensionar(nuevoTamanio int) {
	//creamos el nuevo
	nuevaTabla := crearTabla[K, V](nuevoTamanio)

	//guardamos el viejo para vaciarlo
	tablaVieja := dicc.tabla

	//actualizamos los punteros de nuestro hash al nuevo
	dicc.tabla = nuevaTabla
	dicc.tamanio = nuevoTamanio
	dicc.cantidad = 0 // la ponemos en 0 porque cuando llamamos a "Guardar" se va a volver a sumar

	//por ultimo recorremos todo el viejo
	for i := 0; i < len(tablaVieja); i++ {
		listaVieja := tablaVieja[i]

		// cada par que haya en la lista vieja, volvemos a Guardar en nuestro hash
		listaVieja.Iterar(func(par parClaveValor[K, V]) bool {
			dicc.Guardar(par.clave, par.dato)
			return true // seguimos para la proxima
		})
	}
}

// funcion aux. para crear y preparar un arreglo de listas vacio
func crearTabla[K comparable, V any](tamanio int) []lista.Lista[parClaveValor[K, V]] {
	nuevaTabla := make([]lista.Lista[parClaveValor[K, V]], tamanio)
	for i := 0; i < tamanio; i++ {
		nuevaTabla[i] = lista.CrearListaEnlazada[parClaveValor[K, V]]()

	}
	return nuevaTabla
}

// funcion auxiliar unificada (calcula posición y busca)
func (dicc *hashAbierto[K, V]) buscarClave(clave K) (int, lista.IteradorLista[parClaveValor[K, V]]) {
	pos := funcionHash(convertirABytes(clave), dicc.tamanio)
	iter := dicc.tabla[pos].Iterador()
	for iter.HayAlgoMas() {
		if iter.VerActual().clave == clave {
			break
		}
		iter.Avanzar()
	}
	return pos, iter
}

// funcion auxiliar para el iterador externo
func (iter *iterHash[K, V]) saltearVacias() {
	for iter.indice < iter.hash.tamanio && iter.hash.tabla[iter.indice].EstaVacia() {
		iter.indice++
	}
	if iter.indice < iter.hash.tamanio {
		iter.iterLista = iter.hash.tabla[iter.indice].Iterador()
	} else {
		iter.iterLista = nil
	}
}
