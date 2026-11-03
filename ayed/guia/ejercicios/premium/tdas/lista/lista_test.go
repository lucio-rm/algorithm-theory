package lista_test

import (
	"tdas/lista"
	"testing"

	"github.com/stretchr/testify/require"
)

func TestListaVacia(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	require.True(t, lista.EstaVacia())
	require.Equal(t, 0, lista.Largo())
	require.PanicsWithValue(t, "La lista esta vacia", func() { lista.VerPrimero() })
	require.PanicsWithValue(t, "La lista esta vacia", func() { lista.VerUltimo() })
	require.PanicsWithValue(t, "La lista esta vacia", func() { lista.BorrarPrimero() })
}

func TestListaPrimero(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	require.True(t, lista.EstaVacia())
	require.EqualValues(t, 0, lista.Largo())
	require.Panics(t, func() { lista.VerPrimero() })
	require.Panics(t, func() { lista.BorrarPrimero() })
	require.Panics(t, func() { lista.VerUltimo() })

	lista.InsertarPrimero(1)
	require.EqualValues(t, 1, lista.Largo())
	require.False(t, lista.EstaVacia())
	require.EqualValues(t, 1, lista.VerPrimero())
	require.EqualValues(t, 1, lista.BorrarPrimero())
	require.True(t, lista.EstaVacia())
	require.EqualValues(t, 0, lista.Largo())
	require.Panics(t, func() { lista.VerPrimero() })
	require.Panics(t, func() { lista.BorrarPrimero() })
	require.Panics(t, func() { lista.VerUltimo() })
}

func TestListaUltimo(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	require.True(t, lista.EstaVacia())
	require.EqualValues(t, 0, lista.Largo())
	require.Panics(t, func() { lista.VerPrimero() })
	require.Panics(t, func() { lista.BorrarPrimero() })
	require.Panics(t, func() { lista.VerUltimo() })

	lista.InsertarUltimo(1)
	require.EqualValues(t, 1, lista.Largo())
	require.False(t, lista.EstaVacia())
	require.EqualValues(t, 1, lista.VerUltimo())
	require.EqualValues(t, 1, lista.BorrarPrimero())
	require.True(t, lista.EstaVacia())
	require.EqualValues(t, 0, lista.Largo())
	require.Panics(t, func() { lista.VerPrimero() })
	require.Panics(t, func() { lista.BorrarPrimero() })
	require.Panics(t, func() { lista.VerUltimo() })
}

func TestListaVolumenEnteros(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	require.True(t, lista.EstaVacia())
	require.EqualValues(t, 0, lista.Largo())
	require.Panics(t, func() { lista.VerPrimero() })
	require.Panics(t, func() { lista.BorrarPrimero() })
	require.Panics(t, func() { lista.VerUltimo() })

	for i := 500; i < 1000; i++ {
		lista.InsertarUltimo(i)
		require.EqualValues(t, i, lista.VerUltimo())
		require.False(t, lista.EstaVacia())
	}

	for i := 499; i >= 0; i-- {
		lista.InsertarPrimero(i)
		require.EqualValues(t, i, lista.VerPrimero())
		require.False(t, lista.EstaVacia())
	}

	for i := 0; i < 1000; i++ {
		require.False(t, lista.EstaVacia())
		require.EqualValues(t, i, lista.VerPrimero())
		require.EqualValues(t, i, lista.BorrarPrimero())
	}

	require.True(t, lista.EstaVacia())
	require.Panics(t, func() { lista.VerPrimero() })
	require.Panics(t, func() { lista.BorrarPrimero() })
}

func TestReutilizarLista(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	lista.InsertarPrimero(1)
	lista.InsertarUltimo(2)
	require.EqualValues(t, 1, lista.VerPrimero())
	require.EqualValues(t, 2, lista.VerUltimo())
	require.EqualValues(t, 1, lista.BorrarPrimero())
	require.EqualValues(t, 2, lista.BorrarPrimero())
	require.True(t, lista.EstaVacia())
	require.EqualValues(t, 0, lista.Largo())
	require.Panics(t, func() { lista.VerPrimero() })
	require.Panics(t, func() { lista.BorrarPrimero() })
	require.Panics(t, func() { lista.VerUltimo() })

	lista.InsertarPrimero(3)
	lista.InsertarUltimo(4)
	require.EqualValues(t, 3, lista.VerPrimero())
	require.EqualValues(t, 4, lista.VerUltimo())
	require.EqualValues(t, 3, lista.BorrarPrimero())
	require.EqualValues(t, 4, lista.BorrarPrimero())
	require.True(t, lista.EstaVacia())
	require.EqualValues(t, 0, lista.Largo())
	require.Panics(t, func() { lista.VerPrimero() })
	require.Panics(t, func() { lista.BorrarPrimero() })
	require.Panics(t, func() { lista.VerUltimo() })
}

func TestVolumen(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	volumen := 1000

	for i := 0; i < volumen; i++ {
		lista.InsertarUltimo(i)
	}
	require.Equal(t, volumen, lista.Largo())
	require.Equal(t, 0, lista.VerPrimero())
	require.Equal(t, volumen-1, lista.VerUltimo())

	for i := 0; i < volumen; i++ {
		require.Equal(t, i, lista.BorrarPrimero())
	}
	require.True(t, lista.EstaVacia())
}

func TestIteradorInternoSumaTotal(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	for i := 1; i <= 5; i++ {
		lista.InsertarUltimo(i)
	}

	suma := 0
	lista.Iterar(func(v int) bool {
		suma += v
		return true
		// sin corte, que recorra todo
	})

	require.Equal(t, 15, suma) // 1 + 2 + 3 + 4 + 5 = 15
}

func TestIteradorInternoConCorte(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	for i := 1; i <= 10; i++ {
		lista.InsertarUltimo(i)
	}

	sumaPares := 0
	contadorPares := 0

	lista.Iterar(func(v int) bool {
		if contadorPares == 3 {
			return false
			//aca corta cuando ya sumó 3 numeros pares
		}
		if v%2 == 0 {
			sumaPares += v
			contadorPares++
		}
		return true
	})

	require.Equal(t, 12, sumaPares, "Che crack, tendría que sumar solo el 2, 4, y 6 (12).")
}

func TestIteradorExternoInsertar(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	iter := lista.Iterador()

	// inserto al principio con lista vacía
	iter.Insertar(10)
	require.Equal(t, 10, iter.VerActual())
	require.Equal(t, 10, lista.VerPrimero())
	require.Equal(t, 10, lista.VerUltimo())
	require.Equal(t, 1, lista.Largo())

	// inserto al principio con elementos
	iter = lista.Iterador()
	iter.Insertar(5)
	require.Equal(t, 5, iter.VerActual())
	require.Equal(t, 5, lista.VerPrimero()) //el 5 desplazó al 10

	// inserto en el medio
	iter.Avanzar()   // ahora el actual es 10
	iter.Insertar(7) // insertamos el 7 entre el 5 y el 10
	require.Equal(t, 7, iter.VerActual())
	require.Equal(t, 3, lista.Largo())

	// inserto al final
	iter.Avanzar() // Avanzamos al 10
	iter.Avanzar() // Avanzamos a nil (fin de la lista)
	iter.Insertar(20)
	require.Equal(t, 20, iter.VerActual())
	require.Equal(t, 20, lista.VerUltimo())
}

func TestIteradorExternoBorrar(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	lista.InsertarUltimo(10)
	lista.InsertarUltimo(20)
	lista.InsertarUltimo(30)
	lista.InsertarUltimo(40) // la lista queda como: [10, 20, 30, 40]

	iter := lista.Iterador()

	// borramos el primero
	require.Equal(t, 10, iter.Borrar())
	require.Equal(t, 20, iter.VerActual())
	require.Equal(t, 20, lista.VerPrimero())
	require.Equal(t, 3, lista.Largo())

	// borramos en el medio
	iter.Avanzar()
	require.Equal(t, 30, iter.Borrar())
	require.Equal(t, 40, iter.VerActual())
	require.Equal(t, 2, lista.Largo())

	//borramos el ultimo
	require.Equal(t, 40, iter.Borrar())
	require.False(t, iter.HayAlgoMas())
	require.Equal(t, 20, lista.VerUltimo()) // el 20 quedo como el último
	require.Equal(t, 1, lista.Largo())
	require.PanicsWithValue(t, "El iterador termino de iterar", func() { iter.Borrar() })
}

// correcciones

func TestIteradorExternoRecorridoCompletto(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	elementos := []int{10, 20, 30, 40, 50}

	for _, e := range elementos {
		lista.InsertarUltimo(e)
	}

	iter := lista.Iterador()
	indice := 0

	for iter.HayAlgoMas() {
		require.Equal(t, elementos[indice], iter.VerActual())
		iter.Avanzar()
		indice++
	}

	require.Equal(t, len(elementos), indice)
	require.PanicsWithValue(t, "El iterador termino de iterar", func() { iter.VerActual() })
	require.PanicsWithValue(t, "El iterador termino de iterar", func() { iter.Avanzar() })

}

func TestIteradorExternoInsertarSeguido(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	iter := lista.Iterador()

	// insertamos varios elementos en la misma posicion
	iter.Insertar(10)
	iter.Insertar(20)
	iter.Insertar(30) // la lista tiene que quedar como [30, 20, 10]

	require.Equal(t, 30, iter.VerActual())
	require.Equal(t, 30, lista.VerPrimero())
	require.Equal(t, 10, lista.VerUltimo())
	require.Equal(t, 3, lista.Largo())

	//verificamos
	require.Equal(t, 30, iter.VerActual())
	iter.Avanzar()
	require.Equal(t, 20, iter.VerActual())
	iter.Avanzar()
	require.Equal(t, 10, iter.VerActual())
}

func TestIteradorExternoBorrarHastaVaciar(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	lista.InsertarUltimo(1)
	lista.InsertarUltimo(2)
	lista.InsertarUltimo(3)

	iter := lista.Iterador()

	require.Equal(t, 1, iter.Borrar())
	require.Equal(t, 2, iter.VerActual())
	require.Equal(t, 2, lista.VerPrimero())
	require.Equal(t, 2, lista.Largo())

	require.Equal(t, 2, iter.Borrar())
	require.Equal(t, 3, iter.VerActual())
	require.Equal(t, 3, lista.VerPrimero())
	require.Equal(t, 1, lista.Largo())

	require.Equal(t, 3, iter.Borrar())
	require.False(t, iter.HayAlgoMas())
	require.True(t, lista.EstaVacia())
	require.Equal(t, 0, lista.Largo())
	require.PanicsWithValue(t, "La lista esta vacia", func() { lista.VerPrimero() })
	require.PanicsWithValue(t, "La lista esta vacia", func() { lista.VerUltimo() })
}

func TestIteradorExternoBorrarUnicoElemento(t *testing.T) {
	lista := lista.CrearListaEnlazada[int]()
	lista.InsertarUltimo(42)

	iter := lista.Iterador()

	require.Equal(t, 42, iter.Borrar())
	require.False(t, iter.HayAlgoMas())
	require.True(t, lista.EstaVacia())
	require.PanicsWithValue(t, "La lista esta vacia", func() { lista.VerPrimero() })
	require.PanicsWithValue(t, "La lista esta vacia", func() { lista.VerUltimo() })

	//insertamos despues de vaciar
	iter.Insertar(99)
	require.Equal(t, 99, iter.VerActual())
	require.Equal(t, 99, lista.VerPrimero())
	require.Equal(t, 99, lista.VerUltimo())
	require.Equal(t, 1, lista.Largo())
}
