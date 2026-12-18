package diccionario_test

import (
	"strings"
	"tdas/diccionario"
	"testing"

	"github.com/stretchr/testify/require"
)

func cmpInts(a, b int) int {
	return a - b
}

func generarArregloVolumen(volumen int) []int {
	arr := make([]int, volumen)
	actual := 0
	for i := 0; i < volumen; i++ {
		actual = (21*actual + 3) % volumen
		arr[i] = actual
		/*
			segun investigamos, para generar una secuencia sin un solo repetido en 10000 numeros (aunque salte para
			cualquier lado) usamos el Teorema de Hull-Dobell. Es una regla matemática que usa un multiplicador de 21 y suma un incremento impar (3), me asegura un periodo completo sin repetidos en base 10000.
		*/
	}
	return arr
}
func TestABBVacio(t *testing.T) {
	abb := diccionario.CrearABB[string, int](strings.Compare)

	require.EqualValues(t, 0, abb.Cantidad())

	require.False(t, abb.Pertenece("A"))

	require.PanicsWithValue(t, "La clave no pertenece al diccionario", func() { abb.Obtener("A") })
	require.PanicsWithValue(t, "La clave no pertenece al diccionario", func() { abb.Borrar("A") })
}

func TestABBInsertarYBuscar(t *testing.T) {
	abb := diccionario.CrearABB[int, string](cmpInts)

	abb.Guardar(10, "raiz")
	abb.Guardar(5, "Izquierda")
	abb.Guardar(15, "derecha")

	require.EqualValues(t, 3, abb.Cantidad())
	require.True(t, abb.Pertenece(10))
	require.True(t, abb.Pertenece(5))
	require.True(t, abb.Pertenece(15))

	require.EqualValues(t, "raiz", abb.Obtener(10))
	require.EqualValues(t, "Izquierda", abb.Obtener(5))
	require.EqualValues(t, "derecha", abb.Obtener(15))
}

func TestABBBorrarCasos(t *testing.T) {
	abb := diccionario.CrearABB[int, string](cmpInts)

	abb.Guardar(10, "A")
	abb.Guardar(5, "B") //hoja
	abb.Guardar(15, "C")
	abb.Guardar(12, "D") // 1 hijo
	abb.Guardar(18, "E")
	abb.Guardar(11, "F")

	require.EqualValues(t, "B", abb.Borrar(5))
	require.False(t, abb.Pertenece(5))
	require.EqualValues(t, 5, abb.Cantidad())

	require.EqualValues(t, "D", abb.Borrar(12))
	require.False(t, abb.Pertenece(12))
	require.True(t, abb.Pertenece(11))
	require.EqualValues(t, 4, abb.Cantidad())

	require.EqualValues(t, "C", abb.Borrar(15))
	require.False(t, abb.Pertenece(15))
	require.True(t, abb.Pertenece(18))
	require.True(t, abb.Pertenece(11))
	require.EqualValues(t, 3, abb.Cantidad())
}

// pruebas de RANGO
func TestIteradorInternoRangos(t *testing.T) {
	abb := diccionario.CrearABB[int, int](cmpInts)
	//insertamos random desordenado pero el ABB los ordena solos
	claves := []int{50, 30, 70, 20, 40, 60, 80}
	for _, c := range claves {
		abb.Guardar(c, c*10)
	}

	//iter todo (desde = nil, hasta = nil)
	var recorrido []int
	abb.IterarRango(nil, nil, func(c int, d int) bool {
		recorrido = append(recorrido, c)
		return true
	})
	require.Equal(t, []int{20, 30, 40, 50, 60, 70, 80}, recorrido, "deberia iterar todo en inorder")

	// itero con "desde" (desde = 40, hasta = nil)
	recorrido = nil
	desde := 40
	abb.IterarRango(&desde, nil, func(c int, d int) bool {
		recorrido = append(recorrido, c)
		return true
	})
	require.Equal(t, []int{40, 50, 60, 70, 80}, recorrido)

	//iterar con "hasta" (desde = nil, hasta = 60)
	recorrido = nil
	hasta := 60
	abb.IterarRango(nil, &hasta, func(c int, d int) bool {
		recorrido = append(recorrido, c)
		return true
	})
	require.Equal(t, []int{20, 30, 40, 50, 60}, recorrido)

	//itero con un rango cerrado (desde = 30, hasta = 70)
	recorrido = nil
	desdeCerrado := 30
	hastaCerrado := 70
	abb.IterarRango(&desdeCerrado, &hastaCerrado, func(c int, d int) bool {
		recorrido = append(recorrido, c)
		return true
	})
	require.Equal(t, []int{30, 40, 50, 60, 70}, recorrido)
}

func TestIteradorExternoRangos(t *testing.T) {
	abb := diccionario.CrearABB[string, int](strings.Compare)

	abb.Guardar("B", 2)
	abb.Guardar("A", 1)
	abb.Guardar("D", 4)
	abb.Guardar("C", 3)
	abb.Guardar("E", 5)

	desde := "B"
	hasta := "D"

	iter := abb.IteradorRango(&desde, &hasta)

	require.True(t, iter.HayAlgoMas())
	c, v := iter.VerActual()
	require.Equal(t, "B", c)
	require.Equal(t, 2, v)

	iter.Avanzar()
	require.True(t, iter.HayAlgoMas())
	c, v = iter.VerActual()
	require.Equal(t, "C", c)
	require.Equal(t, 3, v)

	iter.Avanzar()
	require.True(t, iter.HayAlgoMas())
	c, v = iter.VerActual()
	require.Equal(t, "D", c)
	require.Equal(t, 4, v)

	iter.Avanzar()
	require.False(t, iter.HayAlgoMas())
	require.PanicsWithValue(t, "El iterador termino de iterar", func() { iter.VerActual() })
	require.PanicsWithValue(t, "El iterador termino de iterar", func() { iter.Avanzar() })
}

func TestIteradorInternoCorte(t *testing.T) {
	abb := diccionario.CrearABB[int, int](cmpInts)
	for i := 1; i <= 10; i++ {
		abb.Guardar(i, i)
	}

	suma := 0
	// aca iteramos todo el arbol pero cortamos cuando llegamos a sumar 15
	abb.Iterar(func(c int, d int) bool {
		suma += d
		return suma < 15 // Corta cuando devuelve false
	})

	// tendria que sumar 1 + 2 + 3 + 4 + 5 = 15 (y la condicion da false y corta, no suma el 6)
	require.Equal(t, 15, suma)
}

// creamos mas pruebas
func TestABBClaveDefault(t *testing.T) {
	abb := diccionario.CrearABB[string, string](strings.Compare)
	require.False(t, abb.Pertenece(""))

	require.PanicsWithValue(t, "La clave no pertenece al diccionario", func() { abb.Obtener("") })
	require.PanicsWithValue(t, "La clave no pertenece al diccionario", func() { abb.Borrar("") })

	abbNum := diccionario.CrearABB[int, string](cmpInts)
	require.False(t, abbNum.Pertenece(0))
	require.PanicsWithValue(t, "La clave no pertenece al diccionario", func() { abbNum.Obtener(0) })
	require.PanicsWithValue(t, "La clave no pertenece al diccionario", func() { abbNum.Borrar(0) })
}

func TestABBReemplazoDato(t *testing.T) {
	abb := diccionario.CrearABB[string, string](strings.Compare)

	abb.Guardar("Quilmes", "ElMasGrandeDelSur")
	abb.Guardar("Chacarita", "TodaviaEstanCorriendo")
	require.EqualValues(t, "ElMasGrandeDelSur", abb.Obtener("Quilmes"))
	require.EqualValues(t, 2, abb.Cantidad())

	abb.Guardar("Quilmes", "ElDecanoDelFutbolArg")
	abb.Guardar("Chacarita", "NiIdea")
	require.EqualValues(t, "ElDecanoDelFutbolArg", abb.Obtener("Quilmes"))
	require.EqualValues(t, "NiIdea", abb.Obtener("Chacarita"))
	require.EqualValues(t, 2, abb.Cantidad())

}

func TestABBClaveVacia(t *testing.T) {
	abb := diccionario.CrearABB[string, string](strings.Compare)
	clave := ""
	abb.Guardar(clave, clave)

	require.True(t, abb.Pertenece(clave))

	require.EqualValues(t, 1, abb.Cantidad())
	require.EqualValues(t, clave, abb.Obtener(clave))

}

func TestABBValorNulo(t *testing.T) {
	abb := diccionario.CrearABB[string, *int](strings.Compare)
	clave := "CutiRomero"
	abb.Guardar(clave, nil)

	require.True(t, abb.Pertenece(clave))
	require.EqualValues(t, 1, abb.Cantidad())
	require.EqualValues(t, (*int)(nil), abb.Obtener(clave))
	require.EqualValues(t, (*int)(nil), abb.Borrar(clave))
	require.False(t, abb.Pertenece(clave))
}

type basico struct {
	a string
	b int
}

func cmpBasico(b1, b2 basico) int {
	cmpA := strings.Compare(b1.a, b2.a)
	if cmpA != 0 {
		return cmpA
	}
	return b1.b - b2.b
}

func TestABBConClavesStructs(t *testing.T) {
	abb := diccionario.CrearABB[basico, int](cmpBasico)

	b1 := basico{a: "MUNDIAL", b: 8}
	b2 := basico{a: "seVieneEl", b: 14}
	b3 := basico{a: "MUNDIAL", b: 10}

	abb.Guardar(b1, 0)
	abb.Guardar(b2, 1)
	abb.Guardar(b3, 2)

	require.True(t, abb.Pertenece(b1))
	require.True(t, abb.Pertenece(b2))
	require.True(t, abb.Pertenece(b3))

	require.EqualValues(t, 0, abb.Obtener(b1))
	require.EqualValues(t, 1, abb.Obtener(b2))
	require.EqualValues(t, 2, abb.Obtener(b3))

	abb.Guardar(b1, 5)
	require.EqualValues(t, 5, abb.Obtener(b1))
}

func TestABBVolumenTremendo(t *testing.T) {
	abb := diccionario.CrearABB[int, int](cmpInts)
	volumen := 10000

	claves := generarArregloVolumen(volumen)

	for _, clave := range claves {
		abb.Guardar(clave, clave)
	}

	require.EqualValues(t, volumen, abb.Cantidad(), "Ojo que la cantidad de elementos es incorrecta despues del volumen")

	for _, clave := range claves {
		require.True(t, abb.Pertenece(clave), "La clave que se inserto no pertenece")
	}

	for _, clave := range claves {
		abb.Borrar(clave)
		require.False(t, abb.Pertenece(clave), "Clave sigue perteneciendo despues de ser borrada")

	}
	require.EqualValues(t, 0, abb.Cantidad(), "La cantidad no es 0 despues de borrar el volumen")
}

func TestABBBorrarCasoDosHijos(t *testing.T) {
	abb := diccionario.CrearABB[int, string](cmpInts)

	// estructura donde el 15 tiene dos hijos (el 12 y 20)
	abb.Guardar(10, "raiz")
	abb.Guardar(5, "izq")
	abb.Guardar(15, "der")
	abb.Guardar(12, "hijoIzqDer")
	abb.Guardar(20, "hijoDerDer")

	//borramos el 15
	require.EqualValues(t, "der", abb.Borrar(15))
	require.False(t, abb.Pertenece(15))

	//y validamos que sus hijos sigan estando accesibles en el arbol
	require.True(t, abb.Pertenece(12))
	require.True(t, abb.Pertenece(20))
	require.EqualValues(t, 4, abb.Cantidad())

}

func TestABBBorrarRaizCompleja(t *testing.T) {
	abb := diccionario.CrearABB[int, string](cmpInts)

	abb.Guardar(10, "raiz")
	abb.Guardar(5, "izq")
	abb.Guardar(15, "der")

	//caso borde: borro la raiz teniendo dos hijos vivos
	require.EqualValues(t, "raiz", abb.Borrar(10))
	require.False(t, abb.Pertenece(10))

	//el arbol tiene que reorganizarse y mantener lo que queda intacto
	require.True(t, abb.Pertenece(5))
	require.True(t, abb.Pertenece(15))
	require.EqualValues(t, 2, abb.Cantidad())
}

func TestIteradorRangoCasosBorde(t *testing.T) {
	abb := diccionario.CrearABB[int, int](cmpInts)

	//caso borde 1: itero rango en un arbol completamente vacio
	desde, hasta := 10, 20
	iterVacio := abb.IteradorRango(&desde, &hasta)
	require.False(t, iterVacio.HayAlgoMas())

	abb.Guardar(10, 10)
	abb.Guardar(20, 20)

	//caso borde 2: rango invertido/cruzado (desde mayo a hasta), no tendria que iterar nada.
	desdeCruzado, hastaCruzado := 25, 5
	iterCruzado := abb.IteradorRango(&desdeCruzado, &hastaCruzado)
	require.False(t, iterCruzado.HayAlgoMas())
}

// borro 2 hijos y el reemplazante no es una hoja
func TestABBBorrarCasoDosHijosReemplazanteConHijo(t *testing.T) {
	abb := diccionario.CrearABB[int, string](cmpInts)

	abb.Guardar(50, "raiz")
	abb.Guardar(30, "izq")
	abb.Guardar(70, "nodoABorrar")
	abb.Guardar(60, "hijoIzq70")
	abb.Guardar(90, "hijoDer70")
	abb.Guardar(80, "reemplazanteDe70")
	abb.Guardar(85, "hijoDe80")

	require.EqualValues(t, "nodoABorrar", abb.Borrar(70))
	require.False(t, abb.Pertenece(70))

	require.True(t, abb.Pertenece(85))
	require.EqualValues(t, "hijoDe80", abb.Obtener(85))
	require.EqualValues(t, 6, abb.Cantidad())

}

// it externo sin limites (con nil nil)
func TestIteradorExternoRangoNil(t *testing.T) {
	abb := diccionario.CrearABB[int, int](cmpInts)

	abb.Guardar(20, 20)
	abb.Guardar(10, 10)
	abb.Guardar(30, 30)

	// tendria que iterar todo en orden
	iter := abb.IteradorRango(nil, nil)

	require.True(t, iter.HayAlgoMas())
	c, _ := iter.VerActual()
	require.Equal(t, 10, c)

	iter.Avanzar()
	c, _ = iter.VerActual()
	require.Equal(t, 20, c)

	iter.Avanzar()
	c, _ = iter.VerActual()
	require.Equal(t, 30, c)

	iter.Avanzar()
	require.False(t, iter.HayAlgoMas())
}

// itero con claves que no estan en el arbol
func TestIteradorRangoClavesInexistentes(t *testing.T) {
	abb := diccionario.CrearABB[int, int](cmpInts)

	abb.Guardar(10, 10)
	abb.Guardar(20, 20)
	abb.Guardar(30, 30)

	desde, hasta := 15, 25 //ninguna esta en el arbol
	iter := abb.IteradorRango(&desde, &hasta)

	//se tendria que parar en el 20 y morir ahi
	require.True(t, iter.HayAlgoMas())
	c, _ := iter.VerActual()
	require.Equal(t, 20, c)

	iter.Avanzar()
	require.False(t, iter.HayAlgoMas())
}

func TestIteradorInternoRangoConCorte(t *testing.T) {
	abb := diccionario.CrearABB[int, int](cmpInts)
	for i := 1; i <= 10; i++ {
		abb.Guardar(i, i)
	}

	desde, hasta := 2, 8
	cantidadIterada := 0

	//iteramos en el rango [2, 8] pero cortamos apenas pasen 3 elementos
	abb.IterarRango(&desde, &hasta, func(c int, d int) bool {
		cantidadIterada++
		return cantidadIterada < 3 //aca devuelve false en la tercera iteracion
	})

	require.Equal(t, 3, cantidadIterada)
}
