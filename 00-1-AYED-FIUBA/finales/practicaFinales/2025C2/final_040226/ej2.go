package final040226

/*

Enunciado ejercicio 2:

Implementar la primitiva Invertir(igualdad func(V, V) bool) Diccionario [V, Lista[K]] tanto para el Hash Abierto como para el Hash Cerrado. Dicha primitiva debe devolver un nuevo hash que tenga como claves los valores del original, y como valores debe tener una lista con las claves que tuvieran dichos valores en el original. Si no se implementa para ambas implementaciones, el ejercicio no estará aprobable.
Indicar y justificar la complejidad del algoritmo implementado.

*/

/*
Planteo:
Como somos "Alan" (implementadores), tenemos que acceder al arreglo "tabla" directo, no usando iteradores externos.
El nuevo hash tiene que ser "hashAbierto[V, TDALista.Lista[K]]".
Recorremos todo. Si el valor "V" ya existe en el nuevo hash, obtenemos su lista y le hacemos un "InsertarUltimo". Si no existe, creamos la lista, metemos la clave, y lo guardamos.
En el cerrado es exactamente igual, pero solo leemos las celdas cuyo "estado == OCUPADO".
*/

// --------- HASH ABIERTO ---------
import TDALista "tdas/lista"

type parClaveValorHA[K comparable, V any] struct {
	clave K
	valor V
}
type hashAbierto[K comparable, V any] struct {
	tabla    []TDALista.Lista[parCalveValorHA[K, V]]
	cantidad int
	tamanio  int
}

func (dicc *hashAbierto[K, V]) Invertir(igualdad func(V, V) bool) *hashAbierto[V, TDALista.Lista[K]] {
	nuevoHash := CrearHashAbierto[V, TDALista.Lista[K]](igualdad)

	for i := 0; i < dicc.tamanio; i++ {
		iterLista := dicc.tabla[i].Iterador() // iteramos la lista enlazada de esa posicion
		for iterLista.HayAlgoMas() {
			par := iterLista.VerActual()

			if !nuevoHash.Pertenece(par.valor) {
				listaNueva := TDALista.CrearListaEnlazada[K]()
				listaNueva.InsertarUltimo(par.clave)
				nuevoHash.Guardar(par.valor, listaNueva)
			} else {
				listaExistente := nuevoHash.Obtener(par.valor)
				listaExistente.InsertarUltimo(par.clave)
			}
			iterLista.Avanzar()
		}
	}
	return nuevoHash
}

// --------- HASH CERRADO ---------
const (
	OCUPADO = "OCUPADO"
	VACIO   = "VACIO"
	BORRADO = "BORRADO"
)

type parClaveValorHC[K comparable, V any] struct {
	clave  K
	valor  V
	estado string
}
type hashCerrado[K comparable, V any] struct {
	tabla    []parClaveValorHC[K, V]
	cantidad int
	tamanio  int
}

func (dicc *hashCerrado[K, V]) Invertir(igualdad func(V, V) bool) *hashCerrado[V, TDALista.Lista[K]] {
	nuevoHash := CrearHashCerrado[V, TDALista.Lista[K]](igualdad)

	for i := 0; i < dicc.tamanio; i++ {
		if dicc.tabla[i].estado == OCUPADO {
			par := dicc.tabla[i]

			if !nuevoHash.Pertenece(par.valor) {
				listaNueva := TDALista.CrearListaEnlazada[K]()
				listaNueva.InsertarUltimo(par.clave)
				nuevoHash.Guardar(par.valor, listaNueva)
			} else {
				listaExistente := nuevoHash.Obtener(par.valor)
				listaExistente.InsertarUltimo(par.clave)
			}
		}
	}
	return nuevoHash
}

/*
Complejidad: O(N)
Donde N es la cantidad de elementos (pares clave-valor) originales.
Recorrer la tabla cuesta O(T) donde T es la capacidad. Como el Hash mantiene un factor de carga constante, T es proporcional a N, por ende recorrer es O(N).
Adentro del loop, Pertenece(), Guardar() y Obtener() del nuevo hash son O(1) promedio.
Crear e InsertarUltimo de la ListaEnlazada también es O(1).
En total, O(N).
*/
