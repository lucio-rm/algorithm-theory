package u5

/*

pag 24 - Ejercicio resuelto:
Se tiene un árbol binario de búsqueda con cadenas como claves y función de comparación strcmp. Implementar una primitiva func (abb *abb) Mayores(cadena string) Lista[string]. que, dados un ABB y una clave, devuelva una lista ordenada con las claves del árbol estrictamente mayores a la recibida por parámetro (que no necesariamente está en el árbol).
Implementar sin utilizar el iterador Interno del ABB. Suponer que la estructura del TDA es:
type abb struct {
        clave string
        izq *abb
        der *abb
}
Aclaración: se debe realizar la menor cantidad posible de comparaciones.



*/

/*

aver,
abb , sabes que es binario, y que el hijo de la izquierda es menor al de la derecha.

las claves = strings
funcion de comparacion = strings.Compare

me dan abb y clave

devuelve una lista ordenada solo con las claves > c (param)

*/
import (
	"strings"
	TDALista "tdas/lista"
)

type aBB struct {
	clave string
	izq   *aBB
	der   *aBB
}

func (arbol *aBB) Mayores(cadena string) TDALista.Lista[string] {
	lista := TDALista.CrearListaEnlazada[string]()
	buscoMayores(arbol, lista, cadena)
	return lista
}

func buscoMayores(nodo *aBB, lista TDALista.Lista[string], clave string) {
	if nodo == nil {
		return
	}
	comparacion := strings.Compare(nodo.clave, clave)

	if comparacion > 0 {
		// el nodo es mayor, pero puede haber un nodo en la izq
		// que sea menor al nodo actual y mayor a la clave
		buscoMayores(nodo.izq, lista, clave)

		//acá tendría todos los nodos en orden
		lista.InsertarUltimo(nodo.clave)

		buscoMayores(nodo.der, lista, clave) //mayores al nodo y a la clave. lo pongo
	} else {
		buscoMayores(nodo.der, lista, clave) // buscamos por la derecha hasta encontrar uno mayor.
	}

}
