package cola_prioridad_test

import (
	"tdas/cola_prioridad"
	"testing"

	"github.com/stretchr/testify/require"
)

func cmpInts(a, b int) int {
	return a - b
}

func TestHeapVacio(t *testing.T) {
	heap := cola_prioridad.CrearHeap[int](cmpInts)
	require.True(t, heap.EstaVacia())
	require.EqualValues(t, 0, heap.Cantidad())

	require.PanicsWithValue(t, "La cola esta vacia", func() { heap.VerMax() })
	require.PanicsWithValue(t, "La cola esta vacia", func() { heap.Desencolar() })

	// test base. validamos que devuelva 0 cantidad y que mande los panics
}

func TestHeapEncolarYVerMax(t *testing.T) {
	heap := cola_prioridad.CrearHeap[int](cmpInts)

	heap.Encolar(10)
	require.EqualValues(t, 10, heap.VerMax())
	require.EqualValues(t, 1, heap.Cantidad())

	heap.Encolar(20)
	require.EqualValues(t, 20, heap.VerMax())
	require.EqualValues(t, 2, heap.Cantidad())

	heap.Encolar(5)
	require.EqualValues(t, 20, heap.VerMax())
	require.EqualValues(t, 3, heap.Cantidad())
}

func TestHeapDesencolar(t *testing.T) {
	heap := cola_prioridad.CrearHeap[int](cmpInts)

	heap.Encolar(5)
	heap.Encolar(15)
	heap.Encolar(10)

	require.EqualValues(t, 15, heap.Desencolar())
	require.EqualValues(t, 10, heap.Desencolar())
	require.EqualValues(t, 5, heap.Desencolar())

	require.True(t, heap.EstaVacia())
	require.PanicsWithValue(t, "La cola esta vacia", func() { heap.Desencolar() })
	//termino de vaciar y corraboramos el panic
}

func TestHeapCrearArreglo(t *testing.T) {
	arreglo := []int{4, 2, 7, 10, 3, 8, 5}
	heap := cola_prioridad.CrearHeapArr(arreglo, cmpInts)

	require.False(t, heap.EstaVacia())
	require.EqualValues(t, 7, heap.Cantidad())

	require.EqualValues(t, 10, heap.Desencolar())
	require.EqualValues(t, 8, heap.Desencolar())
	require.EqualValues(t, 7, heap.Desencolar())
	require.EqualValues(t, 5, heap.Desencolar())
	require.EqualValues(t, 4, heap.Desencolar())
	require.EqualValues(t, 3, heap.Desencolar())
	require.EqualValues(t, 2, heap.Desencolar())
	//desencolamos n veces, si el heapify anduvo bien , la salida tuvo que haber salido bien.

	require.True(t, heap.EstaVacia())
}

func TestHeapSort(t *testing.T) {
	arreglo := []int{4, 2, 7, 10, 3, 8, 5}

	cola_prioridad.HeapSort(arreglo, cmpInts)

	require.Equal(t, []int{2, 3, 4, 5, 7, 8, 10}, arreglo)
}

func TestHeapVolumen(t *testing.T) {
	heap := cola_prioridad.CrearHeap[int](cmpInts)
	volumen := 10000

	for i := 0; i < volumen; i++ {
		heap.Encolar((i * 11) % volumen) // entran mezclados
	}
	require.EqualValues(t, volumen, heap.Cantidad())

	prev := heap.Desencolar()
	for i := 1; i < volumen; i++ {
		actual := heap.Desencolar()
		require.True(t, prev >= actual)
		prev = actual
	}

	require.True(t, heap.EstaVacia())
}

//vamos por mas tests

func TestHeapCrearArregloVacio(t *testing.T) {
	arr := []int{}
	heap := cola_prioridad.CrearHeapArr(arr, cmpInts)

	require.True(t, heap.EstaVacia())
	require.EqualValues(t, 0, heap.Cantidad())
	require.PanicsWithValue(t, "La cola esta vacia", func() { heap.VerMax() })

}

func TestHeapCrearArregloYEncolarNuevos(t *testing.T) {
	arreglo := []int{4, 2, 7}
	heap := cola_prioridad.CrearHeapArr(arreglo, cmpInts)

	heap.Encolar(11)
	heap.Encolar(1)

	require.EqualValues(t, 5, heap.Cantidad())
	require.EqualValues(t, 11, heap.Desencolar())
	require.EqualValues(t, 7, heap.Desencolar())
	require.EqualValues(t, 4, heap.Desencolar())
	require.EqualValues(t, 2, heap.Desencolar())
	require.EqualValues(t, 1, heap.Desencolar())

	require.True(t, heap.EstaVacia())
}

func TestHeapSortVacioYUnElemento(t *testing.T) {
	arrVacio := []int{}
	cola_prioridad.HeapSort(arrVacio, cmpInts)
	require.Equal(t, []int{}, arrVacio) //queda intacto

	arrUno := []int{42}
	cola_prioridad.HeapSort(arrUno, cmpInts)
	require.Equal(t, []int{42}, arrUno)

}

func TestHeapCrearARregloVolumen(t *testing.T) {
	volumen := 10000
	arr := make([]int, volumen)

	for i := 0; i < volumen; i++ {
		arr[i] = (i * 11) % volumen //mas que nada 11, porque es primo y mi num favorito
	}

	heap := cola_prioridad.CrearHeapArr(arr, cmpInts)
	require.EqualValues(t, volumen, heap.Cantidad())

	prev := heap.Desencolar()

	for i := 1; i < volumen; i++ {
		actual := heap.Desencolar()
		require.True(t, prev >= actual)
		// aca desencolamos de un heap(de maximos), el valor actual siempre tiene que ser menor o igual al previo
		prev = actual
	}

	require.True(t, heap.EstaVacia())
}

func TestHeapSortVolumen(t *testing.T) {
	volumen := 10000
	arr := make([]int, volumen)

	for i := 0; i < volumen; i++ {
		arr[i] = (i * 11) % volumen
	}

	cola_prioridad.HeapSort(arr, cmpInts)

	//heapsort de maximos deja el arreglo de menor a mayor
	for i := 0; i < volumen-1; i++ {
		require.True(t, arr[i] <= arr[i+1])
	}
}
