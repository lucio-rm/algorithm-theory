// package main
package pre_parcial

/*

ORDENAMIENTO NOTACION CIENTIFICA

Se tiene una larga lista de números de tres cifras abc que representan números en notación científica de la forma a,b⋅10c

Por ejemplo 123 se representaría como 1,2⋅103 es decir a=1 b=2 c=3

Diseñe un algoritmo para ordenar los números según su valor en notación científica. ¿De qué orden es?
Muestre cómo se ordena la siguiente lista de números con el algoritmo que diseñó:

[122,369,332,180,486,349,326,101]
estos representan:
[1,2⋅102;3,6⋅109;3,3⋅102;1,8⋅100;4,8⋅106;3,4⋅109;3,2⋅106;1,0⋅101] o
[120;3600000000;330;1,8;4800000;3400000000;3200000;10] en formato decimal

C > A > B
a
b
c

indice
valor -> n1n2n3 (123)
n1 = a, n2 = b -> a,b -> n1,n2 = n1 + n2*0.1
n3 = 10^c
valor[0] =
n1 = valor / 100 -> 1,22 -> 1
n2 = ( valor / 10 ) % 10 -> 2
n3 =  valor % 10 -> 3

F() =(a , b) x (10 ^ C)



modulo -> se queda con el resto





calcular la nueva lista

ordenar

C , A, B
C=1 < C= 2

1.
ordena la lista por B ->

2.
ordena la lista por A

3.
ordena la lista por C

"hola"
palabra[0] = h

1		2		3		4	...
113		025		038		646
412		222		139		547


[113, 412, 025, 222, 038, 139, 646, 547]


[[], [113, 412], [025, 222], [038, 139], [646, 547], [], [], [], [], []]
funcionemi (1 , 113)
*/

//hola

func funcionemi(lista *[]int, obtenerDigito func(int) int) []int {
	var bucket = make([][]int, 10)

	for _, valor := range *lista {
		pos := obtenerDigito(valor)
		bucket[pos] = append(bucket[pos], valor)
	}

	devuelvo := make([]int, 0, len(*lista))

	for _, val := range bucket {
		devuelvo = append(devuelvo, val...)
	}

	return devuelvo
}

func Ordenamiento_N_C(lista *[]int) {

	ordB := funcionemi(lista, func(valor int) int {
		return (valor / 10) % 10
	})

	ordA := funcionemi(&ordB, func(valor int) int {
		return valor / 100
	})

	ordC := funcionemi(&ordA, func(valor int) int {
		return valor % 10
	})

	*lista = ordC
}

/*
Justificación para la facultad:
Estás usando Radix Sort (específicamente la versión LSD). La complejidad temporal del Radix Sort es $O(d \cdot (N + K))$, donde $d$ es la cantidad de pasadas (3 dígitos), $N$ es el tamaño de la lista, y $K$ es el tamaño de la base o cantidad de cubetas (10). Como tanto $d$ como $K$ son constantes pequeñas, se desprecian asintóticamente, resultando en una complejidad final directamente proporcional a la cantidad de elementos: $O(N)$.

*/

func main() {
	lista := []int{122, 369, 332, 180, 486, 349, 326, 101}
	Ordenamiento_N_C(&lista)

	//fmt.Println("%d", lista)
}

/*
RESOLUCION PROFESOR:
package notacion_cientifica

import "strconv"

func countingSort[T any](arr []T, k int, f func(T) int) []T {
	frecuencias := make([]int, k)

	for _, e := range arr {
		frecuencias[f(e)]++
	}

	inicios := make([]int, k)

	for i := 1; i < k; i++ {
		inicios[i] = inicios[i-1] + frecuencias[i-1]
	}

	ordenado := make([]T, len(arr))

	for _, elem := range arr {
		pos := inicios[f(elem)]
		ordenado[pos] = elem
		inicios[f(elem)]++
	}

	return ordenado
}

func toInt(c uint8) int {
	num, _ := strconv.Atoi(string(c))
	return num
}

func OrdenarNotacionCientifica(arr []string) []string {
	const (
		a = iota
		b
		c
	)
	arr = countingSort(arr, 10, func(s string) int {
		return toInt(s[b])
	}) //  b
	arr = countingSort(arr, 9, func(s string) int {
		return toInt(s[a]) - 1
	}) // a
	arr = countingSort(arr, 10, func(s string) int {
		return toInt(s[c])
	}) // c

	return arr
}

*/
