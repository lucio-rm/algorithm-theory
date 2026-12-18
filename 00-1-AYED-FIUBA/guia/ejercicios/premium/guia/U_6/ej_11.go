package u6

/*

pag 30 - 6.11: -
(⋆⋆⋆⋆⋆) Diseñar el TDA Mediana. Dicho TDA debe poder recibir un flujo de números y, en cualquier momento, debe poder consultársele cuál es la mediana de todos los elementos vistos hasta ese momento. La primitiva para agregar un nuevo número debe poder hacerse en O(log n) mientras que la operación de consultar la mediana debe ser O(1). Recordar que la mediana de una secuencia de números es el elemento que se encontraría a la mitad si la secuencia se encontrara ordenada (en caso de ser una cantidad par, se puede definir como el promedio entre ambos valores adyacentes del medio, o como uno de los dos de ellos de forma arbitraria).


*/
import "tdas/cola_prioridad"

// 1. EL TDA
type TdaMediana struct {
	chicos  cola_prioridad.ColaPrioridad[int] // MAX-HEAP (Mitad izquierda)
	grandes cola_prioridad.ColaPrioridad[int] // MIN-HEAP (Mitad derecha)
}

func CrearMediana() *TdaMediana {
	cmpMax := func(a, b int) int { return a - b } // El más grande sube
	cmpMin := func(a, b int) int { return b - a } // El más chico sube

	return &TdaMediana{
		chicos:  cola_prioridad.CrearHeap[int](cmpMax),
		grandes: cola_prioridad.CrearHeap[int](cmpMin),
	}
}

// 2. AGREGAR (Debe ser O(log n))
func (m *TdaMediana) Agregar(num int) {
	// A) Decisión de entrada
	// Si "chicos" está vacío o el número es menor/igual al rey de los chicos, va a la izquierda.
	if m.chicos.EstaVacia() || num <= m.chicos.VerMax() {
		m.chicos.Encolar(num)
	} else {
		// Sino, es un número grande, va a la derecha.
		m.grandes.Encolar(num)
	}

	// B) Rebalanceo (Acá está el secreto para que no se desarmen las mitades)
	// Si "chicos" tiene 2 elementos más que "grandes"...
	if m.chicos.Cantidad() > m.grandes.Cantidad()+1 {
		// Le robamos el rey a los chicos y se lo damos a los grandes
		m.grandes.Encolar(m.chicos.Desencolar())

		// Si "grandes" tiene 2 elementos más que "chicos"...
	} else if m.grandes.Cantidad() > m.chicos.Cantidad()+1 {
		// Le robamos el rey a los grandes y se lo damos a los chicos
		m.chicos.Encolar(m.grandes.Desencolar())
	}
}

// 3. CONSULTAR MEDIANA (Debe ser O(1))
func (m *TdaMediana) VerMediana() int {
	if m.chicos.EstaVacia() && m.grandes.EstaVacia() {
		panic("No hay elementos vistos todavía")
	}

	// Si hay cantidad impar de elementos en total, el heap más grande tiene la mediana exacta
	if m.chicos.Cantidad() > m.grandes.Cantidad() {
		return m.chicos.VerMax()
	} else if m.grandes.Cantidad() > m.chicos.Cantidad() {
		return m.grandes.VerMax()
	}

	// Si hay cantidad par, ambos heaps tienen la misma cantidad.
	// El enunciado nos deja elegir: "se puede definir como el promedio... o uno arbitrario"
	// Para hacerlo O(1) directo sin hacer cuentas, devolvemos arbitrariamente el de los chicos.
	return m.chicos.VerMax()
}

/*

Justificación de Complejidad (Lo que te aprueba el oral)
Agregar(num): Adentro hace un Encolar (en el peor de los casos, un Desencolar y otro Encolar extra para rebalancear). Todas estas operaciones en un Heap cuestan O(log n). Por lo tanto, Agregar es estrictamente O(log n).

VerMediana(): Solo hace un par de if comparando cantidades y llama a VerMax(). La primitiva VerMax de un Heap cuesta O(1) porque solo lee la posición 0 del arreglo interno. Por lo tanto, VerMediana es estrictamente O(1).

¿Ves cómo las piezas encajan? El rebalanceo asegura que la diferencia de tamaño entre la mitad izquierda y la mitad derecha jamás sea mayor a 1. Eso te garantiza que el centro de todos los números ingresados siempre va a estar asomando en la cima de alguno de los dos Heaps.

*/
