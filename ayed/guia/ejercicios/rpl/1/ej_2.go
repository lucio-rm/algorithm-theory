package rpl_1

/*
Implementar un algoritmo que tome 2 arreglos ordenados y devuelva un nuevo arreglo con los elementos de ambos arreglos, también ordenado.

Ejemplos:

[1, 2, 3] ++ [4, 5, 6]            --> [1, 2, 3, 4, 5, 6]
[1, 4, 5] ++ [2, 3, 8]            --> [1, 2, 3, 4, 5, 8]
[1, 1, 1] ++ [0, 2, 4, 9, 12, 12] --> [0, 1, 1, 1, 2, 4, 9, 12, 12]
[]        ++ [1]                  --> [1]
*/

// package mergear

func Merge(arr1, arr2 []int) []int {
	n1, n2 := len(arr1), len(arr2)
	resultado := make([]int, n1+n2)
	i, j, k := 0, 0, 0

	//mientras tengan elementos
	for i < n1 && j < n2 {
		if arr1[i] <= arr2[j] {
			resultado[k] = arr1[i]
			i++
		} else {
			resultado[k] = arr2[j]
			j++
		}
		k++
	}

	//sobran de arr1
	for i < n1 {
		resultado[k] = arr1[i]
		i++
		k++
	}

	//si sobran de arr2
	for j < n2 {
		resultado[k] = arr2[j]
		j++
		k++
	}

	return resultado
}
