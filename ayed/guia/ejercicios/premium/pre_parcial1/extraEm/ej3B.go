package extraEm

/*

Dado un slice de strings, encontrar el primer string que se repite.
Implementar en O(n)

*/
import TDADiccionario "tdas/diccionario"

func PrimerString(arr []string) string {
	hash := TDADiccionario.CrearHashAbierto[string, bool]()

	for i := 0; i < len(arr); i++ {
		palabra := arr[i]

		if !hash.Pertenece(palabra) {
			hash.Guardar(palabra, true)
		} else {
			return palabra
		}

	}
	return ""
}

/*
===============================================================================
                       JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
===============================================================================
Definimos N como la cantidad total de strings en el slice de entrada.

1. Creación de la estructura: 'CrearHashAbierto' inicializa la tabla en tiempo
   constante O(1).
2. Bucle principal: En el peor de los casos (si el elemento repetido está al final
   o si no existe ningún duplicado), el ciclo se ejecuta exactamente N veces.
3. Operaciones internas: Por cada iteración se ejecutan los métodos 'Pertenece' y,
   potencialmente, 'Guardar'. Bajo la hipótesis de una buena función de hashing,
   ambas operaciones toman tiempo constante O(1) en el caso promedio.

Multiplicar N pasadas por un costo constante de O(1) por cada iteración resulta
en una complejidad temporal total en el caso promedio de: **O(N)** (Lineal).
*/
