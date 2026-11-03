package cola_test

import (
	TDAcola "tdas/cola"
	"testing"

	"github.com/stretchr/testify/require"
)

// cola recien creada
func Test_Cola_RecienCreada_Vacia(t *testing.T) {
	cola := TDAcola.CrearColaEnlazada[int]()
	require.True(t, cola.EstaVacia(), "che crack una cola recien creada tendría que estar vacia.")
}

// casos borde (panic) al crear
func Test_Cola_RecienCreada_LanzaPanics(t *testing.T) {
	cola := TDAcola.CrearColaEnlazada[int]()
	require.PanicsWithValue(t, "La cola esta vacia", func() { cola.VerPrimero() }, "VerPrimero en cola vacia tiene que entrar en panic")
	require.PanicsWithValue(t, "La cola esta vacia", func() { cola.Desencolar() }, "Desencolar en cola vacia tiene que entrar en panic")
}

// testeo encolar
func Test_Encolar_Basico(t *testing.T) {
	cola := TDAcola.CrearColaEnlazada[string]()
	cola.Encolar("Lucio")
	require.False(t, cola.EstaVacia())
	require.Equal(t, "Lucio", cola.VerPrimero())

	cola.Encolar("Juan")
	require.Equal(t, "Lucio", cola.VerPrimero(), "El primero NO debe cambiar al encolar un segundo elemento")
}

// verifico el FIFO con distintos tipo de datos
func Test_Comportamiento_FIFO_Strings(t *testing.T) {
	cola := TDAcola.CrearColaEnlazada[string]()
	cola.Encolar("Lunes")
	cola.Encolar("Martes")
	cola.Encolar("Miercoles")

	require.Equal(t, "Lunes", cola.Desencolar())
	require.Equal(t, "Martes", cola.Desencolar())
	require.Equal(t, "Miercoles", cola.Desencolar())
	require.True(t, cola.EstaVacia())
}

func Test_Comportamiento_FIFO_int(t *testing.T) {
	cola := TDAcola.CrearColaEnlazada[int]()
	cola.Encolar(1)
	cola.Encolar(2)
	cola.Encolar(3)

	require.Equal(t, 1, cola.Desencolar())
	require.Equal(t, 2, cola.Desencolar())
	require.Equal(t, 3, cola.Desencolar())
	require.True(t, cola.EstaVacia())
}

func Test_Comportamiento_FIFO_float(t *testing.T) {
	cola := TDAcola.CrearColaEnlazada[float64]()
	cola.Encolar(54.20)
	cola.Encolar(66.11)
	cola.Encolar(87.33)

	require.Equal(t, 54.20, cola.Desencolar())
	require.Equal(t, 66.11, cola.Desencolar())
	require.Equal(t, 87.33, cola.Desencolar())
	require.True(t, cola.EstaVacia())
}

// despues de vaciarse, actua por separado
func Test_Cola_Vaciada_EstaVacia(t *testing.T) {
	cola := TDAcola.CrearColaEnlazada[int]()
	cola.Encolar(100)
	cola.Desencolar() //esta vacia

	require.True(t, cola.EstaVacia())
}

func Test_Cola_Vaciada_LanzaPanics(t *testing.T) {
	cola := TDAcola.CrearColaEnlazada[int]()
	cola.Encolar(100)
	cola.Desencolar() //esta vacia

	require.PanicsWithValue(t, "La cola esta vacia", func() { cola.VerPrimero() })
	require.PanicsWithValue(t, "La cola esta vacia", func() { cola.Desencolar() })
}

func Test_Cola_Vaciada_PermiteVolverAUsar(t *testing.T) {
	cola := TDAcola.CrearColaEnlazada[int]()
	cola.Encolar(100)
	cola.Desencolar() //esta vacia

	//verifico que se pueda volver a usar sin problemas.
	cola.Encolar(200)
	require.Equal(t, 200, cola.Desencolar())
}

// test de Volumen
func Test_Volumen(t *testing.T) {
	cola := TDAcola.CrearColaEnlazada[int]()
	for i := 1; i < 10001; i++ {
		cola.Encolar(i)
	}
	for i := 1; i < 10001; i++ {
		require.Equal(t, i, cola.VerPrimero(), "el primero tiene que ser i")
		require.Equal(t, i, cola.Desencolar(), "Tiene que salir en orden FIFO")
	}
	require.True(t, cola.EstaVacia(), "La cola tiene que estar vacía. La creé, Encolé 10000, Desencolé 10000")
}
