package literalmente1erparcial270426

/*

La empresa de cruceros MB SuperStar ha construido el crucero más grande jamás imaginado, el Cinatit. El mismo es tan grande que puede albergar a una cantidad de pasajeros mas grande de lo que la gente de marketing puede contar a lo largo de varias categorías.
Desde la misma, nos piden que ordenemos su lista de pasajeros para darles un orden para desembarcar. Debemos hacerlo lo más rápido posible ya que están por llegar al puerto. Para ordenarlos, nos dieron las siguientes estipulaciones:

Primero se organizarán los pasajeros según su categoría de mayor a menor importancia (BLUE/YELLOW, BLACK, TURISTA).

Para la categoría premium (BLUE/YELLOW), se ordenarán según la fecha en la que hayan empezado su suscripción, dada por el campo 'InicioSubscripcion'. La fecha tiene el formato AAAA-MM-DD.

Para la categoría medium (BLACK) se ordenaran también según su fecha de suscripción pero los más nuevos primero.

Para la categoría TURISTA, se ordenarán según que tan apurados estén por llegar a su casa (indicado por un coeficiente numérico, con el 0 indicando a los menos apurados). Mientras más apurados estén, más atrás en el orden estarán.

Asumir que se tiene el siguiente struct:

type Pasajero struct {
	Nombre string
	InicioSubscripcion stirng
	CoefApurado int8
	Categoria Categoria
}

indicar y justificar la elección del algoritmo por sobre otras alternativas, así como su complejidad. Desarrollar completamente cada complejidad, no se admitirán resultados parciales.

*/

type Categoria string

const (
	PREMIUM Categoria = "BLUE/YELLOW"
	MEDIUM  Categoria = "BLACK"
	TURISTA Categoria = "TURISTA"
)

type Pasajero struct {
	Nombre             string
	InicioSubscripcion string // Formato AAAA-MM-DD (10 chars)
	CoefApurado        int8   // 0 a 127
	Categoria          Categoria
}

// FUNCION PRINCIPAL
func OrdenarPasajeros(pasajeros []Pasajero) []Pasajero {
	var premium, medium, turista []Pasajero

	// 1. Separar en categorias O(N)
	for _, p := range pasajeros {
		if p.Categoria == PREMIUM {
			premium = append(premium, p)
		} else if p.Categoria == MEDIUM {
			medium = append(medium, p)
		} else {
			turista = append(turista, p)
		}
	}

	// 2. Ordenar Premium (Radix Sort - Ascendente) O(N)
	premium = radixSortFechas(premium)

	// 3. Ordenar Medium (Radix Sort - Descendente) O(N)
	medium = radixSortFechas(medium)
	invertirArreglo(medium)

	// 4. Ordenar Turista (Counting Sort - Ascendente) O(N)
	turista = countingSortApurados(turista)

	// 5. Juntar todo
	resultado := append(premium, medium...)
	resultado = append(resultado, turista...)

	return resultado
}

// --- FUNCIONES AUXILIARES ---

// Counting Sort clásico para valores pequeños (0 a 255)
func countingSortApurados(arr []Pasajero) []Pasajero {
	if len(arr) == 0 {
		return arr
	}

	// Como int8 llega hasta 127 (positivo), un arreglo de 256 nos sobra.
	frecuencias := make([]int, 256)

	for _, p := range arr {
		frecuencias[p.CoefApurado]++
	}

	sumas_acumuladas := make([]int, 256)
	for i := 1; i < 256; i++ {
		sumas_acumuladas[i] = sumas_acumuladas[i-1] + frecuencias[i-1]
	}

	resultado := make([]Pasajero, len(arr))
	for _, p := range arr {
		pos := sumas_acumuladas[p.CoefApurado]
		resultado[pos] = p
		sumas_acumuladas[p.CoefApurado]++
	}
	return resultado
}

// Radix Sort para strings de tamaño fijo (10 caracteres)
func radixSortFechas(arr []Pasajero) []Pasajero {
	// Iteramos de atrás para adelante (pos 9 hasta 0)
	for pos := 9; pos >= 0; pos-- {
		// Ignoramos los guiones de la fecha
		if pos == 4 || pos == 7 {
			continue
		}
		arr = countingSortCaracter(arr, pos)
	}
	return arr
}

// Counting sort auxiliar para el Radix, basado en 1 caracter
func countingSortCaracter(arr []Pasajero, pos int) []Pasajero {
	// Usamos tamaño 256 para cubrir toda la tabla ASCII
	frec := make([]int, 256)
	for _, p := range arr {
		charASCII := p.InicioSubscripcion[pos]
		frec[charASCII]++
	}

	sumas := make([]int, 256)
	for i := 1; i < 256; i++ {
		sumas[i] = sumas[i-1] + frec[i-1]
	}

	resultado := make([]Pasajero, len(arr))
	for _, p := range arr {
		charASCII := p.InicioSubscripcion[pos]
		posFinal := sumas[charASCII]
		resultado[posFinal] = p
		sumas[charASCII]++
	}
	return resultado
}

// Invierte un arreglo In-Place
func invertirArreglo(arr []Pasajero) {
	for i, j := 0, len(arr)-1; i < j; i, j = i+1, j-1 {
		arr[i], arr[j] = arr[j], arr[i]
	}
}
