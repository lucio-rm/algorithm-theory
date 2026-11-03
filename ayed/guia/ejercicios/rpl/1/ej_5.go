package rpl_1

/*
Implementar un algoritmo que reciba un arreglo de elementos genéricos y una función de comparación (*) de dicho tipo, y devuelva el elemento más grande dentro de dicho arreglo. Se puede asumir que el arreglo tiene al menos un elemento.

Ejemplo:

arr := make([]int, 10)
for i := 0; i < 10; i++ {
   arr[i] = i*i
}
val := Maximo(arr, func(a, b int) int {
   return a - b
})

// esperamos que val valga 81
(*) Una función de comparación es una función que recibe dos elementos del tipo a comparar, y devuelve igual a 0 si son iguales, menor a 0 si el primero es menor, mayor a 0 si el primero es mayor. Es decir:
if comparacion(a, b) > 0 es como preguntar if a > b de forma genérica.

Aclaración: ustedes no tienen que crear la función de comparación, ustedes la reciben por parámetro.
*/

// package max

func Maximo[T any](arr []T, comparacion func(T, T) int) T {
	return arr[0]
}
