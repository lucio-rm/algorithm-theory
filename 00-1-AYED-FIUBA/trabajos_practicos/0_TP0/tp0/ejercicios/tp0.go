package ejercicios

// Swap intercambia dos valores enteros.
func Swap(x *int, y *int) {
	aux := *x
	*x = *y
	*y = aux
}

// Maximo devuelve la posición del mayor elemento del arreglo, o -1 si el el arreglo es de largo 0. Si el máximo
// elemento aparece más de una vez, se debe devolver la primera posición en que ocurre.
func Maximo(vector []int) int {
	if len(vector) == 0 {
		return -1
	}
	pos_mayor := 0
	tope := len(vector)

	for i := 1; i < tope; i++ {
		if vector[pos_mayor] < vector[i] {
			pos_mayor = i
		}
	}

	return pos_mayor
}

// Comparar compara dos arreglos de longitud especificada.
// Devuelve -1 si el primer arreglo es menor que el segundo; 0 si son iguales; o 1 si el primero es el mayor.
// Un arreglo es menor a otro cuando al compararlos elemento a elemento, el primer elemento en el que difieren
// no existe o es menor.
func Comparar(vector1 []int, vector2 []int) int {
	largo1 := len(vector1)
	largo2 := len(vector2)
	tope := largo1

	if largo2 < largo1 {
		tope = largo2
	}

	for i := 0; i < tope; i++ {
		if vector1[i] < vector2[i] {
			return -1
		}
		if vector1[i] > vector2[i] {
			return 1
		}
	}

	// aca serian iguales hasta el tope, entonces busco el que menos elementos tenga
	if largo1 < largo2 {
		return -1
	} else if largo1 > largo2 {
		return 1
	}

	return 0
}

// Seleccion ordena el arreglo recibido mediante el algoritmo de selección.
func Seleccion(vector []int) {
	// uso las funciones que ya creé para optimización
	max := len(vector)
	for i := max - 1; i > 0; i-- {
		pos_max := Maximo(vector[:i+1])
		Swap(&vector[i], &vector[pos_max])
	}

}

// Suma devuelve la suma de los elementos de un arreglo. En caso de no tener elementos, debe devolver 0.
// Esta función debe implementarse de forma RECURSIVA. Se puede usar una función auxiliar (que sea
// la recursiva).
func Suma(vector []int) int {
	if len(vector) == 0 {
		return 0
	}

	return vector[0] + Suma(vector[1:])
}

// EsCadenaCapicua devuelve si la cadena es un palíndromo. Es decir, si se lee igual al derecho que al revés.
// Esta función debe implementarse de forma RECURSIVA. Se puede usar una función auxiliar (que sea
// la recursiva).
func EsCadenaCapicua(cadena string) bool {
	c_letras := len(cadena)
	if c_letras == 0 || c_letras == 1 {
		return true
	}
	if cadena[0] != cadena[c_letras-1] {
		return false
	}

	return EsCadenaCapicua(cadena[1 : c_letras-1])
}
