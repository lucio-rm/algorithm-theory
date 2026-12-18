package rpl_1

/*
Implementar una función en Go que determine la posición en la que se encuentra un determinado elemento en un arreglo (ambos pasados por parámetro).
En caso de no encontrarse el elemento en el arreglo, devolver -1.
*/

// package busqueda

func BuscarElem(arr []int, elem int) int {
	tope := len(arr)
	for i := 0; i < tope; i++ {
		if elem == arr[i] {
			return i
		}
	}
	return -1
}
