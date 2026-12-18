package final_090226

/*

Implementar un algoritmo que ordene un arreglo con puntos (valores (x, y)) que se encuentran dentro del cuadrado centrado en el origen, de lado 2, (es decir, ||x|| <= 1 ^ ||y|| <= 1), sabiendo que la distribucion de los puntos es *uniforme en dicho dominio*.
El criterio para ordenar es primero por coordenada 'x' y, en caso de igualdad, desempatar por coordenada 'y'. En cambos casos, de menor a mayor. Tener en cuenta que los números pueden tener "infinitos" decimales.
El algoritmo debe ejecutar en tiempo lineal a la cantidad de elementos del arreglo a ordenar.
Justificar la complejidad del algoritmo propuesto.

*/
/*
Planteo:
Acá leíste "infinitos decimales" y pensaste que Bucket no servía. ¡Es justo al revés!
Cuando en un enunciado te dicen "distribución uniforme" (están dispersos parejito en un espacio), es la palabra clave obligatoria de que tenés que usar Bucket Sort. Radix no sirve con infinitos decimales (floats).
El área es de 2x2 centrado en el origen. Esto significa que las coordenadas X van de [-1, 1].¿Cómo lo hacemos en O(n)?Creamos N baldes (buckets). Agarramos el valor "X" del punto, lo normalizamos de [-1, 1] a [0, 1] sumándole 1 y dividiendo por 2. Multiplicamos por N, y eso nos da el índice del balde.
Adentro de cada balde, como sabemos que hay distribución uniforme, estadísticamente va a haber 1 punto por balde (a lo sumo 2 o 3). Por lo tanto, si usamos un Insertion Sort (que cuesta O(M^2)) para ordenar adentro del balde, como el tamaño del balde M es constante (O(1)), ordenar el balde nos cuesta O(1). Luego vaciamos los baldes y listo.
*/

type Punto struct {
	x float64
	y float64
}

func OrdenarUniforme(puntos []Punto) {
	n := len(puntos)
	if n <= 1 {
		return
	}

	// 1. Creamos N buckets
	buckets := make([][]Punto, n)

	// 2. Repartimos los puntos según su coordenada X
	for _, p := range puntos {
		// Normalizamos x de [-1, 1] a un índice de 0 a n-1
		idx := int(((p.x + 1) / 2.0) * float64(n))
		if idx == n {
			idx = n - 1 // caso borde por si x == 1.0 exacto
		}
		buckets[idx] = append(buckets[idx], p)
	}

	// 3. Ordenamos cada bucket y volcamos al arreglo original
	indiceOriginal := 0
	for i := 0; i < n; i++ {
		// InsertionSort ordena el baldecito. El criterio: primero por X, luego por Y.
		insertionSortPuntos(buckets[i])

		for _, p := range buckets[i] {
			puntos[indiceOriginal] = p
			indiceOriginal++
		}
	}
}

// Función auxiliar simple
func insertionSortPuntos(balde []Punto) {
	for i := 1; i < len(balde); i++ {
		j := i
		for j > 0 {
			pActual := balde[j]
			pAnterior := balde[j-1]
			// Comparamos por X, si son iguales desempatamos por Y
			if pActual.x < pAnterior.x || (pActual.x == pAnterior.x && pActual.y < pAnterior.y) {
				balde[j], balde[j-1] = balde[j-1], balde[j]
				j--
			} else {
				break
			}
		}
	}
}

/*
Complejidad:

Temporal: O(n). Repartir los elementos en los baldes toma O(n). Al tener una distribución uniforme, cada balde contiene en promedio un número constante C de elementos (C aprox 1). Aplicar InsertionSort en un balde de tamaño C toma O(C^2) que equivale a O(1). Hacerlo para n baldes es n * O(1) = O(n). Concatenar los resultados toma O(n). Complejidad total: O(n).

Espacial: O(n) para crear el arreglo de buckets y sus slices internos.
*/
