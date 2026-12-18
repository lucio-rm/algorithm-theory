/*

4. (⋆⋆) ♠ Implementar en Go el TDA
ComposiciónFunciones que emula la composición de funciones (i.e. f(g(h(x))). Se debe definir la estructura del TDA, y las siguientes primitivas:
CrearComposicion() ComposicionFunciones
AgregarFuncion(func (float64) float64)
Aplicar(float64) float64
Considerar que primero se irán agregando las funciones como se leen, pero tener en cuenta el correcto orden de aplicación. Por ejemplo: para emular f(g(x)), se debe hacer:
composicion.AgregarFuncion(f)
composicion.AgregarFuncion(g)
composicion.Aplicar(x)
Indicar el orden de las primitivas.

*/

package extra

import (
	"fmt"
)

// 1. LA ESTRUCTURA DEL TDA
// Una composición de funciones necesita guardar funciones.
// En Go, las funciones pueden guardarse en arreglos como si fueran números.
// El tipo de dato de nuestras funciones será "func(float64) float64"
type ComposicionFunciones struct {
	funciones []func(float64) float64
}

// 2. EL CONSTRUCTOR (Complejidad O(1))
// Devuelve una composición lista para usarse, con el arreglo interno vacío.
func CrearComposicion() ComposicionFunciones {
	return ComposicionFunciones{
		// Inicializamos el slice de funciones vacío
		funciones: make([]func(float64) float64, 0),
	}
}

// 3. PRIMITIVA: AgregarFuncion (Complejidad O(1) amortizado)
// Le pertenece a ComposicionFunciones, por eso usamos (c *ComposicionFunciones).
// OJO AL PUNTERO (*): Usamos puntero porque adentro vamos a modificar la estructura
// original agregándole cosas al slice con 'append'. Si no ponemos el '*', Go haría una
// copia y la función original no se guardaría.
func (c *ComposicionFunciones) AgregarFuncion(nuevaFuncion func(float64) float64) {
	c.funciones = append(c.funciones, nuevaFuncion)
}

// 4. PRIMITIVA: Aplicar (Complejidad O(n))
// 'n' es la cantidad de funciones que guardamos.
// Recibe un valor 'x' y lo va haciendo pasar por todas las funciones.
func (c *ComposicionFunciones) Aplicar(x float64) float64 {
	// Guardamos el valor inicial
	resultado := x

	// Recorremos el slice DE ATRÁS HACIA ADELANTE.
	// Si agregamos f, g, h (en ese orden), el arreglo es [f, g, h].
	// Para hacer f(g(h(x))), el ciclo arranca en la última posición (h),
	// luego baja a (g), y termina en la posición 0 (f).
	for i := len(c.funciones) - 1; i >= 0; i-- {
		funcionActual := c.funciones[i]
		// Le pasamos el resultado a la función y actualizamos el valor
		resultado = funcionActual(resultado)
	}

	return resultado
}

// -----------------------------------------------------------------
// MAIN PARA PROBARLO EN LA TERMINAL
func extra() {
	// Vamos a crear el TDA
	composicion := CrearComposicion()

	// Creamos una función f(x) = x * 2
	f := func(x float64) float64 {
		return x * 2
	}

	// Creamos una función g(x) = x + 3
	g := func(x float64) float64 {
		return x + 3
	}

	// Agregamos f y luego g
	composicion.AgregarFuncion(f)
	composicion.AgregarFuncion(g)

	// Queremos calcular f(g(5)).
	// Matemáticamente: g(5) = 5 + 3 = 8. Luego f(8) = 8 * 2 = 16.
	// El resultado debe ser 16.
	resultadoFinal := composicion.Aplicar(5)

	fmt.Printf("El resultado de f(g(5)) es: %.2f\n", resultadoFinal)
}
