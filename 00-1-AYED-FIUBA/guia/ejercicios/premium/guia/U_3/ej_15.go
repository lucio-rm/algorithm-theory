package u3

/*

pag 18 - 3.15:
(⋆⋆⋆) ♠ Implementar un algoritmo de ordenamiento, que sea lineal, que permita
definir el orden en una fila de personas para comprar una Cajita CampeónFeliz
en un establecimiento de comida rápida. Los datos (structs) a ordenar cuentan
con edad (número), nombre (string) y nacionalidad (enumerativo, de 32 valores
posibles). Primero deben ir los niños (todos con edad menor o igual a 12), y
estos deben ordenarse por edad (de menor a mayor), independientemente de la
nacionalidad. Luego deben ir los “no niños”, que primero deben estar ordenados
por nacionalidad (segundo Francia, por ejemplo) y en caso de igualdad de
nacionalidad, por edad, también de menor a mayor. En caso de necesitar algún
ordenamiento auxiliar (en caso que una parte del algoritmo implique hacer
BucketSort o RadixSort), puede considerarse como ya implementado, pero
justificar (en caso de necesitar justificación) por qué puede utilizarse dicho
algoritmo dadas las condiciones del problema. Justificar la complejidad de la
función implementada. El desarrollo de la complejidad debe estar completo
para el problema en cuestión, no se aceptarán resultados parciales genéricos.

*/

type Persona struct {
	Nombre       string
	Edad         int
	Nacionalidad int // Va de 0 a 31
}

func OrdenarFilaCampeonFeliz(fila []Persona) []Persona {
	var ninos []Persona
	var adultos []Persona

	// 1. Separar en O(N)
	for _, p := range fila {
		if p.Edad <= 12 {
			ninos = append(ninos, p)
		} else {
			adultos = append(adultos, p)
		}
	}

	// 2. Ordenar Niños (Counting Sort por Edad: rango 0 a 12)
	//	ninos = CountingSort(ninos, func(p Persona) int { return p.Edad }, 13)

	// 3. Ordenar Adultos (Radix Sort de 2 pasadas)
	// Pasada 1 (LSB): Ordenamos por Edad (asumimos tope razonable de 150 años)
	//	adultos = CountingSort(adultos, func(p Persona) int { return p.Edad }, 151)

	// Pasada 2 (MSB): Ordenamos por Nacionalidad (rango 0 a 31)
	//	adultos = CountingSort(adultos, func(p Persona) int { return p.Nacionalidad }, 32)

	// 4. Unir
	var filaOrdenada []Persona
	filaOrdenada = append(filaOrdenada, ninos...)
	filaOrdenada = append(filaOrdenada, adultos...)

	return filaOrdenada
}

/*
Por qué se puede utilizar Counting/Radix Sort:
Se puede utilizar Counting Sort internamente porque cumple con la precondición matemática del algoritmo:
el conjunto de claves a ordenar pertenece a un rango discreto, conocido y acotado por constantes pequeñas (K).
Edades de niños: K = 13 (0 a 12).
Nacionalidades: K = 32 (0 a 31).
Edades de adultos: K ~ 150 (rango acotado biológicamente).

Como las constantes K son independientes y despreciables frente a un N suficientemente grande, Counting Sort garantiza ordenamiento lineal y estable.

Desarrollo de la Complejidad Temporal:
Llamemos N a la cantidad total de personas, donde N_n es la cantidad de niños y N_a la cantidad de adultos (O(N) = O(N_n) + O(N_a)).
Separación: Recorrer el arreglo original toma O(N)
.Ordenar Niños: Aplicar Counting Sort toma O(N_n + K_1). Como $K_1 = 13$, es O(N_n)
.Ordenar Adultos:
	* Primera pasada (Edad): Toma O(N_a + K_2). Con K_2 = 151, es O(N_a).
	Segunda pasada (Nacionalidad): Toma O(N_a + K_3). Con K_3 = 32, es O(N_a).

Total adultos: O(N_a) + O(N_a) = O(N_a).
Unión: La concatenación de arreglos toma O(N_n + N_a) = O(N).

Complejidad final: Sumando todas las etapas: O(N) + O(N_n) + O(N_a) + O(N).Como N_n + N_a = N, la suma total se reduce asintóticamente a O(N).
Por lo tanto, el algoritmo es de tiempo estrictamente lineal: O(N).


*/
