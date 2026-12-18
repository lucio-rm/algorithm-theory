package pila_test

import (
	TDAPila "tdas/pila"
	"testing"

	"github.com/stretchr/testify/require"
)

// pila recien creada
func Test_PilaRecienCreada_Vacia(t *testing.T) {
	pila := TDAPila.CrearPilaDinamica[int]()
	require.True(t, pila.EstaVacia(), "che crack una pila recien creada tendría que estar vacia.")
}

// cubro los casos borde (panic) al crear la pila
func Test_PilaRecienCreada_LanzaPanic(t *testing.T) {
	pila := TDAPila.CrearPilaDinamica[int]()
	require.PanicsWithValue(t, "La pila esta vacia", func() { pila.VerTope() }, "VerTope en pila vacia tiene que entrar en panic")
	require.PanicsWithValue(t, "La pila esta vacia", func() { pila.Desapilar() }, "Desapilar en pila vacia tieneq ue entrar en panic")
}

// pruebo el LIFO.
func Test_Accion_LIFO(t *testing.T) {
	pila := TDAPila.CrearPilaDinamica[string]()
	pila.Apilar("A")
	pila.Apilar("B")
	pila.Apilar("C")

	require.False(t, pila.EstaVacia())
	require.Equal(t, "C", pila.VerTope(), "Ojo que el tope debe ser C")

	// tiene que salir el ultimo que entró. Last In First Out.
	require.Equal(t, "C", pila.Desapilar(), "tiene que salir el 'C'.")
	require.Equal(t, "B", pila.Desapilar(), "tiene que desapilarse el 'B'.")
	require.Equal(t, "A", pila.Desapilar(), "tiene que ser el valor 'A'.")

	require.True(t, pila.EstaVacia(), "tiene que quedar vacía cuando desapila todo")
}

// comportamiento pila vacia = comportamiento pila nueva
func Test_PilaVaciada_SeComportaComoNueva(t *testing.T) {
	pila := TDAPila.CrearPilaDinamica[int]()

	// le apilo cualquier cosa, y lo desapilo
	pila.Apilar(10)
	pila.Apilar(20)
	pila.Desapilar()
	pila.Desapilar()

	// verifico que se comporte como recien creada
	require.True(t, pila.EstaVacia(), "Al desapilar todo, queda vacia")
	require.PanicsWithValue(t, "La pila esta vacia", func() { pila.VerTope() })
	require.PanicsWithValue(t, "La pila esta vacia", func() { pila.Desapilar() })
}

// testeo enteros
func Test_Apilar_int(t *testing.T) {
	pila := TDAPila.CrearPilaDinamica[int]()

	//apilo basico
	pila.Apilar(800)
	pila.Apilar(20)
	pila.Apilar(11)

	require.False(t, pila.EstaVacia())
	require.Equal(t, 11, pila.VerTope(), "Che, el tope debería ser 11.")
}

func Test_Desapilar_int(t *testing.T) {
	pila := TDAPila.CrearPilaDinamica[int]()
	pila.Apilar(800)
	pila.Apilar(20)
	pila.Apilar(11)

	//desapilo y espero el LIFO
	require.Equal(t, 11, pila.Desapilar(), "ojo que aca estoy esperando el '11'.")
	require.Equal(t, 20, pila.Desapilar(), "El valor desapilado tiene que ser el '20'.")
	require.Equal(t, 800, pila.Desapilar(), "Espero el '800'.")
	require.True(t, pila.EstaVacia(), "La pila debería estar vacia despues de desapilar todo.")
}

// testeo flotantes
func Test_Apilar_float(t *testing.T) {
	pila := TDAPila.CrearPilaDinamica[float64]()

	//apilo basico
	pila.Apilar(33.32)
	pila.Apilar(99.01)
	pila.Apilar(11.20)

	require.False(t, pila.EstaVacia())
	require.Equal(t, 11.20, pila.VerTope(), "Che, el tope debería ser '11.20'.")
}

func Test_Desapilar_float(t *testing.T) {
	pila := TDAPila.CrearPilaDinamica[float64]()
	pila.Apilar(33.32)
	pila.Apilar(99.01)
	pila.Apilar(11.20)

	//desapilo y espero el LIFO
	require.Equal(t, 11.20, pila.Desapilar(), "Espero el '11.20'.")
	require.Equal(t, 99.01, pila.Desapilar(), "Espero el '99.01'.")
	require.Equal(t, 33.32, pila.Desapilar(), "Espero el '33.32'")
	require.True(t, pila.EstaVacia(), "La pila debería estar vacia despues de desapilar todo.")
}

func Test_Volumen(t *testing.T) {
	pila := TDAPila.CrearPilaDinamica[int]()
	for i := 1; i < 10001; i++ {
		pila.Apilar(i)
	}
	for i := 10000; i > 0; i-- {
		require.Equal(t, i, pila.VerTope(), "el tope tendría que esta bien antes de desapilar")
		require.Equal(t, i, pila.Desapilar(), "El elemento desapilado deberia coincidir con el índice")
	}
	require.True(t, pila.EstaVacia(), "La pila tiene que estar vacía. La creé, Apilé 10000, Desapilé 10000")

}
