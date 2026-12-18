package u2

/*
pag 11 - 2.11:
(⋆⋆⋆) ♠ Se tiene un arreglo tal que [1, 1, 1, ..., 0, 0, ...] (es decir,
unos seguidos de ceros). Se pide:
1. una función de orden O(log n) que encuentre el índice del primer 0. Si no
hay ningún 0 (solo hay unos), debe devolver -1.
2. demostrar con el Teorema Maestro que la función es, en efecto, O(log n).
Ejemplos:
[1, 1, 0, 0, 0] → 2
[0, 0, 0, 0, 0] → 0
[1, 1, 1, 1, 1] → -1
*/
const (
	CERO = 0
	UNO  = 1
)

// pre condiciones: se le pasa por parámetro un array de enteros, la posicion del inicio, y la del final.
// post condiciones: en orden O(logn) encuentra el índice del primer 0. si no hay ceros, devuelve -1
func DondeEsta0(arr []int, inicio int, fin int) int {
	if inicio > fin {
		return -UNO //acá no encontró los ceros
	}
	medio := (inicio + fin) / 2
	if arr[medio] == CERO {
		// si el primero del arreglo o el anterior es un 1
		if medio == CERO || arr[medio-UNO] == 1 {
			return medio
		}
		return DondeEsta0(arr, inicio, medio-1)
	}
	// si es un 1, busco a la derecha
	return DondeEsta0(arr, medio+1, fin)

}

/*
Funcion del maestro:
T(n) = A . T(n / B) + O(n^C), siendo A la cantidad de llamadas recursivas. B es en cuánto se divide el ejercicio y C es todo lo extra.
entonces, A = 1, B = 2, C = 0.
A es 1 porque aunque tenga 2 llamadas recursivas, si o si se ejecuta 1 y nunca las 2 juntas.
B es 2 porque se divide en 2 el arreglo pasado
C es 0 porque solo hago operaciones constantes (if) y no hay for.

la ecuacion de recurrencia de la funcion DondeEsta0 es:
T(n) = T(n/2) + O(1)
y como
logb(a) = C (0 = 0), -> la funcion va a tender a O(n^C logn) -> O(logn) , y es como me lo pedia la consigna.


*/
