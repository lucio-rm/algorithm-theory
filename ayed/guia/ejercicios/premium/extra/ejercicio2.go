/*
2. (⋆) Implementar el TDA NumeroComplejo.
Dicho TDA debe tener las siguientes primitivas, cuya documentación puede encontrarse aquí:

CrearComplejo(real float, img float) Complejo
Multiplicar(otro Complejo)
Sumar(otro Complejo)
ParteReal() float
ParteImaginaria() float
Modulo() float
Angulo() float
*/
package extra

import (
	"math"
)

// ESTRUCTURA: Usamos float64 porque los cálculos de módulo y ángulo devuelven decimales.
type Complejo struct {
	real float64
	imag float64
}

// CONSTRUCTOR: Devuelve un nuevo número complejo.
func CrearComplejo(real float64, imag float64) Complejo {
	return Complejo{
		real: real,
		imag: imag,
	}
}

// 3. PRIMITIVAS DE ACCESO (Getters): Devuelven las partes internas.
func (c Complejo) ParteReal() float64 {
	return c.real
}

func (c Complejo) ParteImaginaria() float64 {
	return c.imag
}

// 4. PRIMITIVAS MATEMÁTICAS:
// Suma: (a + bi) + (c + di) = (a+c) + (b+d)i
func (c Complejo) Sumar(otro Complejo) Complejo {
	nuevaReal := c.real + otro.real
	nuevaImag := c.imag + otro.imag
	return CrearComplejo(nuevaReal, nuevaImag)
}

// Multiplicación: (a + bi) * (c + di) = (ac - bd) + (ad + bc)i
func (c Complejo) Multiplicar(otro Complejo) Complejo {
	nuevaReal := (c.real * otro.real) - (c.imag * otro.imag)
	nuevaImag := (c.real * otro.imag) + (c.imag * otro.real)
	return CrearComplejo(nuevaReal, nuevaImag)
}

// Módulo: Raíz cuadrada de (real^2 + imag^2)
func (c Complejo) Modulo() float64 {
	// math.Sqrt saca la raíz, math.Pow eleva a la potencia
	sumaCuadrados := math.Pow(c.real, 2) + math.Pow(c.imag, 2)
	return math.Sqrt(sumaCuadrados)
}

// Ángulo: Arcotangente de imaginario sobre real
func (c Complejo) Angulo() float64 {
	// math.Atan2(y, x) es ideal para esto, nos da el ángulo en radianes.
	return math.Atan2(c.imag, c.real)
}

// 5. PROGRAMA PRINCIPAL PARA PROBAR
/*
func main() {
	c1 := CrearComplejo(3, 4) // 3 + 4i
	c2 := CrearComplejo(1, 2) // 1 + 2i

	fmt.Printf("Complejo 1: %.2f + %.2fi\n", c1.ParteReal(), c1.ParteImaginaria())
	fmt.Printf("Módulo de C1: %.2f\n", c1.Modulo())
	fmt.Printf("Ángulo de C1 (radianes): %.2f\n", c1.Angulo())

	suma := c1.Sumar(c2)
	fmt.Printf("Suma: %.2f + %.2fi\n", suma.ParteReal(), suma.ParteImaginaria())

	multiplicacion := c1.Multiplicar(c2)
	fmt.Printf("Multiplicación: %.2f + %.2fi\n", multiplicacion.ParteReal(), multiplicacion.ParteImaginaria())
}
*/
