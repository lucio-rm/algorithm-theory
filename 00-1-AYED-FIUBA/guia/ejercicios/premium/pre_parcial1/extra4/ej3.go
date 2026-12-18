package extra4

/*
Enunciado Ejercicio 3 (Hash - Uso externo / Bárbara):
Dado un texto representado como un slice de palabras (strings), se desea encontrar la PRIMERA
palabra que aparece repetida a lo largo de la lectura secuencial del slice.
Implementar una función que reciba el slice y devuelva dicho string en tiempo O(n),
utilizando el TDA Diccionario/Hash como estructura auxiliar. Justificar claramente por qué
la complejidad temporal y espacial es la solicitada.
*/

import (
	TDADiccionario "tdas/diccionario"
)

// EncontrarPrimeraRepetida busca la primera palabra que vuelve a aparecer en el texto.
// Si no se detectan palabras duplicadas, retorna un string vacío "".
func EncontrarPrimeraRepetida(palabras []string) string {
	// Inicializamos un Hash Abierto como estructura de conjunto (Set) externa.
	// La clave es la palabra (string) y el dato es un booleano (bool) sin relevancia.
	conjunto := TDADiccionario.CrearHashAbierto[string, bool]()

	// Recorremos secuencialmente el texto de izquierda a derecha
	for i := 0; i < len(palabras); i++ {
		palabraActual := palabras[i]

		// Si la palabra ya pertenece al conjunto, encontramos el primer duplicado temporal
		if conjunto.Pertenece(palabraActual) {
			return palabraActual // Cortamos el bucle y retornamos inmediatamente
		}

		// Si es la primera vez que la leemos, la registramos en nuestro conjunto
		conjunto.Guardar(palabraActual, true)
	}

	return "" // Caso de que todas las palabras sean únicas en el texto
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DE LAS COMPLEJIDADES SOLICITADAS

Definimos N como la cantidad total de palabras presentes en el slice de entrada.

1. COMPLEJIDAD TEMPORAL: Es O(N) (Lineal) en el caso promedio.
   - Creación de la estructura: 'CrearHashAbierto' inicializa la tabla interna en
     un tiempo constante O(1).
   - Ciclo principal: En el peor escenario posible (si el elemento repetido está
     en la última posición del arreglo o si no existe ningún duplicado en el texto),
     el bucle 'for' se ejecuta exactamente N veces.
   - Operaciones internas: En cada una de las N iteraciones, el código invoca
     externamente a los métodos 'Pertenece' y 'Guardar'. Bajo la hipótesis de
     una buena función de hashing que distribuya las claves de manera uniforme,
     ambas operaciones operan en tiempo constante O(1) en el caso promedio.
   Multiplicar las N pasadas del ciclo por el costo constante O(1) de las consultas
   al diccionario da como resultado un orden de complejidad temporal lineal O(N).

2. COMPLEJIDAD ESPACIAL: Es O(N) (Lineal) en el peor caso.
   - El algoritmo requiere memoria auxiliar para alojar la estructura del Hash
     'conjunto'. En el escenario adverso de que todas las palabras del texto sean
     completamente distintas, el diccionario se verá obligado a almacenar una clave
     por cada uno de los N elementos del slice de entrada.
   - El espacio de almacenamiento extra requerido por la tabla de hashing escala
     de forma perfectamente lineal y proporcional con respecto al volumen de
     datos del flujo de entrada, es decir, O(N).
*/
