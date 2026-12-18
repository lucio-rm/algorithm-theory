package u2

/*

pag 12 - 2.16:
(⋆⋆⋆⋆⋆) Implementar una función (que utilice división y conquista) de orden
O(n log n) que dado un arreglo de n números enteros devuelva true o false
según si existe algún elemento que aparezca más de la mitad de las veces.
Justificar el orden de la solución. Ejemplos:
[1, 2, 1, 2, 3] -> false
[1, 1, 2, 3] -> false
[1, 2, 3, 1, 1, 1] -> true
[1] -> true
Aclaración: Este ejercicio puede resolverse, casi trivialmente, ordenando el
arreglo con un algoritmo eficiente, o incluso se puede realizar más rápido
utilizando una tabla de hash. Para hacer interesante el ejercicio, resolver sin
ordenar el arreglo, sino puramente división y conquista. Por otro lado,
también puede resolverse en O(n) con división y conquista, pero resulta más
complicado y lo dejamos para la materia siguiente (Teoría de Algoritmos).

*/

// Función auxiliar para el paso de "Combinar".
// Cuenta cuántas veces aparece el candidato en el sub-arreglo actual.
func contarVotos(arr []int, candidato int) int {
	votos := 0
	for _, num := range arr {
		if num == candidato {
			votos++
		}
	}
	return votos
}

// Función recursiva principal de División y Conquista.
// Devuelve dos cosas: el número candidato, y un bool que dice si realmente es mayoría.
func buscarCandidato(arr []int) (int, bool) {
	// Casos Base
	if len(arr) == 0 {
		return 0, false
	}
	if len(arr) == 1 {
		return arr[0], true
	}

	// 1. Dividir
	medio := len(arr) / 2

	// 2. Conquistar
	candIzq, hayGanadorIzq := buscarCandidato(arr[:medio])
	candDer, hayGanadorDer := buscarCandidato(arr[medio:])

	// 3. Combinar
	// Si ambos tienen el mismo ganador, ese gana todo.
	if hayGanadorIzq && hayGanadorDer && candIzq == candDer {
		return candIzq, true
	}

	// Si hay ganadores distintos (o solo uno), hacemos el recuento en todo este arreglo
	votosIzq := 0
	if hayGanadorIzq {
		votosIzq = contarVotos(arr, candIzq)
	}

	votosDer := 0
	if hayGanadorDer {
		votosDer = contarVotos(arr, candDer)
	}

	// Verificamos si alguno de los candidatos superó la mitad
	mitadVotos := len(arr) / 2
	if votosIzq > mitadVotos {
		return candIzq, true
	}
	if votosDer > mitadVotos {
		return candDer, true
	}

	// Si los postulantes no llegaron a la mitad, no hay mayoría acá
	return 0, false
}

// Función envoltorio que pide el ejercicio (devuelve solo true o false)
func TieneMayoritaria(arr []int) bool {
	_, hayMayoritaria := buscarCandidato(arr)
	return hayMayoritaria
}
