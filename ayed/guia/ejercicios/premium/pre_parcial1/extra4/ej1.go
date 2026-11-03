package extra4

/*
Enunciado Ejercicio 1 (TDA Restringido):
Implementar un nuevo TDA llamado `PilaConMinimo` genérico para elementos comparables.
Debe comportarse exactamente igual que una Pila tradicional, pero además debe incluir una primitiva
`VerMinimo() T` que devuelva el elemento más chico almacenado actualmente.
Restricción: TODAS las primitivas (Apilar, Desapilar, VerTope, EstaVacia y VerMinimo) deben
funcionar en tiempo constante estricto O(1).
Definir la estructura interna necesaria para lograrlo y programar Apilar y VerMinimo.
*/

type pilaConMinimo[T any] struct {
	datos    []T
	minimos  []T // Pila paralela que almacena el mínimo histórico en cada nivel
	cantidad int
	cmp      func(T, T) int // Función de comparación: devuelve < 0 si A < B
}

func CrearPilaMin[T any](funcionComparacion func(T, T) int) *pilaConMinimo[T] {
	return &pilaConMinimo[T]{
		datos:    make([]T, 0),
		minimos:  make([]T, 0),
		cantidad: 0,
		cmp:      funcionComparacion,
	}
}

func (pila *pilaConMinimo[T]) EstaVacia() bool {
	return pila.cantidad == 0
}

func (pila *pilaConMinimo[T]) VerTope() T {
	if pila.EstaVacia() {
		panic("La pila no tiene elementos.")
	}
	return pila.datos[pila.cantidad-1] // El tope real es cantidad - 1
}

func (pila *pilaConMinimo[T]) Apilar(valor T) {
	// 1. Apilamos el valor real en la pila de datos usando append eficiente O(1) amortizado
	pila.datos = append(pila.datos, valor)

	// 2. Determinamos cuál es el nuevo mínimo histórico de este nivel
	if pila.cantidad == 0 {
		// Si es el primer elemento, él mismo es el mínimo actual
		pila.minimos = append(pila.minimos, valor)
	} else {
		minimoActual := pila.minimos[pila.cantidad-1]
		// Si el nuevo valor es menor que el mínimo que ya teníamos, él es el nuevo mínimo
		if pila.cmp(valor, minimoActual) < 0 {
			pila.minimos = append(pila.minimos, valor)
		} else {
			// Si no, el mínimo anterior se mantiene y se clona en este nivel
			pila.minimos = append(pila.minimos, minimoActual)
		}
	}

	pila.cantidad++
}

func (pila *pilaConMinimo[T]) Desapilar() T {
	if pila.EstaVacia() {
		panic("La pila esta vacia.")
	}

	// Guardamos el elemento que va a salir
	elementoTope := pila.datos[pila.cantidad-1]

	// Recortamos ambos slices eliminando el último elemento en O(1)
	pila.datos = pila.datos[:pila.cantidad-1]
	pila.minimos = pila.minimos[:pila.cantidad-1]

	pila.cantidad--

	return elementoTope
}

func (pila *pilaConMinimo[T]) VerMinimo() T {
	if pila.EstaVacia() {
		panic("La pila esta vacia.")
	}
	// El mínimo actual del árbol completo siempre está expuesto en el tope de la pila de mínimos
	return pila.minimos[pila.cantidad-1]
}

/*
===============================================================================
                       JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
===============================================================================
- Todas las primitivas requeridas ('Apilar', 'Desapilar', 'VerTope', 'EstaVacia'
  y 'VerMinimo') se ejecutan en tiempo constante estricto O(1).
- Esto se logra duplicando el espacio de almacenamiento: al mantener un historial
  sincronizado de los mínimos en una estructura paralela ('pila.minimos'), el
  algoritmo nunca tiene que recorrer el arreglo para buscar cuál es el elemento
  más chico actual.
- Al desapilar, el recorte de rebanada de Go ('slice[:nuevo_tamanio]') es una
  operación de punteros de costo O(1). Al apilar, el 'append' nativo duplica su
  capacidad internamente solo de forma geométrica, garantizando un costo constante
  amortizado O(1) por cada ingreso.
*/
