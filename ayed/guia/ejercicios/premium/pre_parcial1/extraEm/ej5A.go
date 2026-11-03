package extraEm

/*

Hacer el seguimiento completo de Merge Sort y Radix Sort sobre un array dado.
¿Es estable? Justificar.


*/
// la concha de tu madre

/*

arr = [42,7,83,15,99,2,64,11,28,55]

Merge Sort:
divide a la mitad, recursivamente.

len(arr) = 10
mitad = 5

arri = [42, 7, 83, 15, 99]
arrd = [2, 64, 11, 28, 55]
len(arri) == len(arrd) = 5
mitad = 2


[42, 7][83, 15, 99] - [2, 64][11, 28, 55]
2 elem = 1 elem y 1 elem
3 elem = 1 elem y 2 elem.

[42][7] . [83][15, 99] - [2][64] . [11][28, 55]

[42][7].[83].[15][99] - [2][64].[11].[28][55]     -> ya estan solos.

ahora comparo los menores y voy creando subarreglos ya ordenados.
cuando comparo con otro subarreglo, agarro los dos primeros y voy creando otro arreglo
que conforma los anteriores dos, mechando lso primeros mas minimos.

7 es menorigual a 42, subArri ordenado
83 esta solo, subArri2 ordenado
15 es menorigual a 99, subArri3 ordenado

2 es menorigual a 64, subArrd ordenado
11 esta solo, subArrD2 ordenado
28 es menorigual a 55, subArrD3 ordenado
--> [7, 42] . [83] . [15, 99] - [2, 64] . [11] . [28, 55]

comparo con los primeros de cada arreglo y el minimo va a ir primero a un nuevo subarrreglo

. entre subArri y subArri2 - 7 <= 83, va 7. 42 <= 83, va 42. terminó subArri entonces se llena elnuevo con lo que resta del subArri2
subArri3 queda como estaba, para ser comparado de vuelta posteriormente.

. entre subArrD y subArrD2 - 2 <= 11, va 2. 64 > 11, va 11. queda 64, va 64.
subArrD3 queda como está.

cuando digo "va xNum", es que va a un nuevo subArreglo , mas grande (de largo len(subArr) + len(subArr2))
[7, 42, 83].[15, 99] - [2, 11, 64].[28, 55]

subArrI - 7 <= 15, va 7. 42 > 15, va 15. 42 <= 99, va 42. 83 <= 99, va 83. queda 99, va 99.
subArrD - 2 <= 28, va 2. 11 <= 28, va 11. 64 > 28, va 28. 64 > 55, va 55. queda 64, va 64.
[7, 15, 42, 83, 99] - [2, 11, 28, 55, 64]


tengo las dos mitades ordenadas, sigo haciendo las mismas comparaciones.

7 > 2, va 2. 7 <= 11, va 7. 15 > 11, va 11. 15 <= 28, va 15. 42 > 28, va 28.
42 <= 55, va 42. 83 > 55, va 55. 83 > 64, va 64. queda [83, 99]. agrego losh dosh.

arrOrenado = [2, 7, 11, 15, 28, 42, 55, 64, 83, 99].



COMPLEJIDAD Y PROPIEDADES DEL MERGE SORT:
el Ordenamiento Comparativo Merge Sort es un algoritmo:
- ESTABLE. por la propiedad del menorigual, si es que hay 2 numeros iguales, va a respetar su posición con respecto al primero que aparezca en el arreglo original (de izquierda a derecha).
- In-Place. NO es in-place. durante la fase de combinación (merge) necesitás crear obligatoriamente arreglos temporales adicionales para ir copiando y ordenando los números antes de devolverlos al arreglo original. Su complejidad de espacio extra es O(n)

- Complejidad. analizo la complejidad utilizando el Teorema Maestro: T(n) = AO(n/B) + O(n^C)
B = 2. divide el arreglo en 2. izquierda y derecha. y asi consecutivamente para cada subArreglo.
A = 2. hace 2 llamadas recursivas, una para la parte izquierda y otra para la derecha.
C = 1. el resto de operaciones es constante a pesar de un for (INCHEQUEABLE, A VERIFICAR).

T(n) = 2 O(n/2) + O(n) --------> log2(2) = 1, logA(B) = C -----> esto tiende a -> O(n^Clogn) = O(nlogn)


Complejidad final = O(nlogn)


*/
// MergeSort divide el arreglo recursivamente
func MergeSort(arr []int) []int {
	if len(arr) <= 1 {
		return arr
	}

	mid := len(arr) / 2
	// Llamadas recursivas para izquierda y derecha
	left := MergeSort(arr[:mid])
	right := MergeSort(arr[mid:])

	// Fusiona las dos mitades ordenadas
	return merge(left, right)
}

// merge combina dos slices ordenados en uno solo
func merge(left, right []int) []int {
	size := len(left) + len(right)
	result := make([]int, size)

	i, j, k := 0, 0, 0

	// Compara elementos "mechando" los más chicos primero
	for i < len(left) && j < len(right) {
		if left[i] <= right[j] { // Propiedad de estabilidad
			result[k] = left[i]
			i++
		} else {
			result[k] = right[j]
			j++
		}
		k++
	}

	// Copia los elementos restantes si quedaron en la izquierda
	for i < len(left) {
		result[k] = left[i]
		i++
		k++
	}

	// Copia los elementos restantes si quedaron en la derecha
	for j < len(right) {
		result[k] = right[j]
		j++
		k++
	}

	return result
}
