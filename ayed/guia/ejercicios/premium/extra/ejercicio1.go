/*
1. (⋆) Implementar el TDA Fracción. Dicho TDA debe tener las siguientes primitivas, cuya documentación puede encontrarse aquí: CrearFraccion(numerador,
2
denominador int) Fraccion Sumar(otra Fraccion) Fraccion
Multiplicar(otra Fraccion) Fraccion ParteEntera() int Representacion()
string

*/

/*
una fraccion tiene un numerador y un denominador, asi que pido 2 int
*/
package extra

// package ejercicio1_fracciones

import (
	"fmt"
)

// estructura: Definimos qué es una Fraccion por dentro.
type Fraccion struct {
	numerador   int
	denominador int
}

// constructor: Es una función normal que recibe los datos y te devuelve el TDA armado.
func CrearFraccion(numerador int, denominador int) Fraccion {
	return Fraccion{
		numerador:   numerador,
		denominador: denominador,
	}
}

// LOS MÉTODOS (Las primitivas)
// Fijate en el "(f Fraccion)" antes del nombre de la función.
// Eso le dice a Go: "Esta función le pertenece a la estructura Fraccion, y adentro de
// la función me voy a referir a la fracción actual usando la letra 'f'".

func (f Fraccion) Sumar(otra Fraccion) Fraccion {
	nuevoNum := (f.numerador * otra.denominador) + (otra.numerador * f.denominador)
	nuevoDen := f.denominador * otra.denominador

	// Como la primitiva devuelve una Fraccion, llamamos al constructor
	return CrearFraccion(nuevoNum, nuevoDen)
}

func (f Fraccion) Multiplicar(otra Fraccion) Fraccion {
	nuevoNum := f.numerador * otra.numerador
	nuevoDen := f.denominador * otra.denominador

	return CrearFraccion(nuevoNum, nuevoDen)
}

func (f Fraccion) ParteEntera() int {
	// En Go, si dividís dos enteros, automáticamente trunca los decimales (división entera)
	return f.numerador / f.denominador
}

func (f Fraccion) Representacion() string {
	// Sprintf funciona igual que Printf (formatea texto), pero en vez de
	// imprimirlo en la consola, te lo devuelve como un string.
	return fmt.Sprintf("%d/%d", f.numerador, f.denominador)

}

// 4. EL MAIN PARA PROBARLO
/*
func main() {
	f1 := CrearFraccion(1, 2) // 1/2
	f2 := CrearFraccion(3, 4) // 3/4

	suma := f1.Sumar(f2)
	multiplicacion := f1.Multiplicar(f2)

	fmt.Println("Fracción 1:", f1.Representacion())
	fmt.Println("Fracción 2:", f2.Representacion())
	fmt.Println("Suma:", suma.Representacion())
	fmt.Println("Multiplicación:", multiplicacion.Representacion())

	f3 := CrearFraccion(5, 2) // 5/2 (es decir, 2.5)
	fmt.Println("Parte entera de 5/2:", f3.ParteEntera())
}
*/
