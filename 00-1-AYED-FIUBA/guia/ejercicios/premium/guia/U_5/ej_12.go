package u5

/*

pag 27 - 5.12:
(⋆⋆⋆⋆) Implementar una primitiva para el AB que reciba dos arreglos (o listas) de cadenas. El primer arreglo corresponde al preorder de un árbol binario. El segundo al inorder del mismo árbol (ambos arreglos tienen los mismos elementos, sin repetidos). La función debe devolver un árbol binario que tenga dicho preorder e inorder. Indicar y justificar el orden de la primitiva (tener cuidado con este punto).


*/

/*
recibe 2 arrays[]strings
array1 = preorder de un AB
array2 = inorder del mismo AB
len(arr1) = len(arr2). no hay elem repetidos.
la fun devuelve el AB a partir de esos dos arr.

preorder:
1ro - Padre
2do - Hijo Izquierdo
3ro - Hijo Derecho
inorder:
1ro - Hijo Izquierdo
2do - Padre
3ro - Hijo Derecho

ejemplo:

	       15
	    /      \
	   6        50
	  / \       / \
	 4   7     23 71
			    \
				24

arr1 = {15, 6, 4, 7, 50, 23, 24, 71}
arr2 = {4, 6, 7, 15, 23, 24, 50, 71}

sé que raiz = arr1[0]
1er hijo_izq = arr2[1] y arr1[1]
y el mas lejano a la derecha, arr[len(arr)]
*/
type nodoAb[K comparable] struct {
	clave     K
	izquierdo *nodoAb[K]
	derecho   *nodoAb[K]
}

type ab[K comparable] struct {
	raiz     *nodoAb[K]
	cantidad int
}

// Función principal (la que llama el usuario)
func ReconstruirAB[K comparable](preorder, inorder []K) ab[K] {
	return ab[K]{
		raiz:     reconstruirRec(preorder, inorder),
		cantidad: len(preorder),
	}
}

// Función recursiva oculta
func reconstruirRec[K comparable](preorder, inorder []K) *nodoAb[K] {
	// 1. Caso Base: Si el slice está vacío, llegamos al fondo (nil)
	if len(preorder) == 0 {
		return nil
	}

	// 2. La raíz siempre es el primero del preorder actual
	raizClave := preorder[0]
	nodo := &nodoAb[K]{clave: raizClave}

	// 3. Buscamos en qué índice está esta raíz dentro del inorder
	i := 0
	for ; i < len(inorder); i++ {
		if inorder[i] == raizClave {
			break
		}
	}

	// 4. Magia de Slices en Go: Partimos los arreglos y delegamos
	// El subárbol izquierdo tiene exactamente 'i' elementos.
	// Preorder de la izq: desde el índice 1 hasta el i (inclusive -> i+1)
	// Inorder de la izq: todo lo que está antes de 'i'
	nodo.izquierdo = reconstruirRec(preorder[1:i+1], inorder[:i])

	// El subárbol derecho es todo lo que sobra.
	// Preorder de la der: desde i+1 en adelante
	// Inorder de la der: desde i+1 en adelante
	nodo.derecho = reconstruirRec(preorder[i+1:], inorder[i+1:])

	return nodo
}

/*

La Justificación del Orden

El enunciado dice "(tener cuidado con este punto)".
Te están avisando de una trampa clásica de FIUBA.
Respuesta estándar O(N^2) (Aprobado):
La complejidad de este algoritmo es O(N^2) en el peor de los casos.
Por cada nodo (hay N nodos), hacemos una búsqueda lineal (el for) sobre el arreglo inorder para encontrar la raíz, lo cual cuesta O(N). Por el Teorema Maestro o sumatoria de costos, N búsquedas de costo N resultan en O(N^2) para árboles degenerados (tipo lista). En un árbol balanceado, la profundidad es log N, y la ecuación queda T(N) = 2T(N/2) + O(N), resultando en O(N log N).

Respuesta "God Level" O(N) (Nota 10):
Se puede optimizar a O(N) (lineal puro). Para evitar el for que busca el índice en cada llamada recursiva (que es lo que rompe la complejidad), podemos recorrer el arreglo inorder una única vez al principio y guardar las posiciones en un TDA Diccionario (Hash[K, int]), donde la clave es el elemento y el valor es su índice. De esta forma, buscar la partición i cuesta O(1), y construir los N nodos costaría estrictamente O(N).


*/
