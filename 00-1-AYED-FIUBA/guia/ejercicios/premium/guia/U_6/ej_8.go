package u6

/*

pag 30 - 6.8: -
(***) Escribir una función en Go que, dado un arreglo de n cadenas y un entero positivo k, devuelva una lista con las k cadenas más largas. O(n + k log n).

*/

/*

pseudocodigo + pensamiento.

- array con n cadenas
	n = 3, arr[string]{"hola", "hola2", "hola3"}
- entero positivo k
	k = 2

- devuelve: las dos mas largas
	lista := {"hola2", "hola3"}

voy a marcar cada string, creando un nuevo tipo de dato, marcando cada cadena segun su cantidad de letras. y despues voy a crear un heap, haciendo downheap , y ya creando el heap.
siendo heapify (O(n)) y heapsort(O(logn)) eso quedaria O(n + logn)

y ya teniendo esto, desencolo k veces. siendo el total (O(n + k + logn)) o algo parecido xd.




*/
import "tdas/cola_prioridad"

func masLargas(arr []string, k int) []string {

	// 1. Armamos la función de comparación para crear un MAX-HEAP basado en la longitud.
	// Si 'a' es más largo que 'b', devuelve > 0, dándole mayor prioridad a las cadenas largas.
	cmpStrLen := func(a, b string) int {
		return len(a) - len(b)
	}

	// 2. MAGIA O(n): Usamos el constructor por arreglo (Heapify) que ya hace el trabajo pesado internamente.
	heap := cola_prioridad.CrearHeapArr(arr, cmpStrLen)

	// 3. O(k log n): Desencolamos los k elementos más grandes.
	var lista []string
	for i := 0; i < k; i++ {
		// Validación de seguridad por si nos piden más elementos (k) de los que hay en el heap (n)
		if heap.EstaVacia() {
			break
		}
		lista = append(lista, heap.Desencolar())
	}

	return lista
}
