package literalmenteP1R1

/*

ENUNCIADO EJERCICIO 2:
Fulanito necesita automatizar la verificación de sus ejercicios de derivadas mediante una función implementada en Go que, dada una función continua f(x), encuentre un mínimo local dentro de un rango discreto [a, b]. Se garantiza que f'(x) = 0 en algún punto el rango ( y sucede en algún x entero) . Además se asegura que f'(a) < 0 y f'(b) > 0. Para todos los casos se trabajará con valores enteros.
Implementar una función que reciba la función 'f' y los valores 'a' y 'b' y devuelva un mínimo local dentro de la misma, en tiempo O(logn), siendo n = b - a (la longitud del rango).
Justificar la complejidad de la función)

*/

// BuscarMinimoLocal encuentra el x entero donde f'(x) == 0 en tiempo O(log n)
func BuscarMinimoLocal(fPrime func(int) int, a, b int) int {
	inicio := a
	fin := b

	for inicio <= fin {
		medio := (inicio + fin) / 2
		derivadaMedio := fPrime(medio)

		if derivadaMedio == 0 {
			return medio // ¡Mínimo local encontrado!
		} else if derivadaMedio < 0 {
			// Si la derivada es negativa, la curva decrece; el mínimo está a la derecha
			inicio = medio + 1
		} else {
			// Si la derivada es positiva, la curva crece; el mínimo está a la izquierda
			fin = medio - 1
		}
	}
	return inicio
}

/*
===============================================================================
                       JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
===============================================================================
Definimos N como la longitud del rango discreto (b - a).

La complejidad temporal de la función es O(log N). El algoritmo implementa una
estrategia de Búsqueda Binaria tradicional adaptada a las propiedades de los
signos de la derivada. En cada iteración del bucle, el rango de búsqueda física
[inicio, fin] se reduce exactamente a la mitad (N / 2). Las operaciones realizadas
dentro del bucle (cálculo de punto medio, evaluación de 'fPrime(medio)' y reasignación
de variables de control) toman tiempo constante O(1). Por lo tanto, el número máximo
de pasos necesarios para converger al punto donde f'(x) == 0 está acotado por log_2(N).
*/
