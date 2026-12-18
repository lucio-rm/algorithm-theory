package extra

/*

Ejercicio 5:
El banco Castilla está auditando una serie de transacciones. Cada transacción tiene un monto entero (positivo o negativo). Quieren saber si existen dos transacciones cuyo monto combinado sea exactamente igual a un valor objetivo K.
Dado un slice de transacciones y un entero K, implementar una función existenTransacciones(transacciones []int, K int) bool, que devuelva si existen dos valores distintos cuya suma sea exactamente K.

Indicar y justificar la complejidad del algoritmo implementado.


*/
/*

tengo pensado crear un diccionario, guardar cada valor.
una vez guardado me fijo si existe algun valor que cumpla:

MONTO + (MONTO2) = K, K - MONTO =  (MONTO2) -> monto1 o 2 pueden ser +-
*/
import TDADiccionario "tdas/diccionario"

func ExistenTransacciones(transacciones []int, K int) bool {
	montos := TDADiccionario.CrearHash[int, int]()
	for i := 0; i < len(transacciones); i++ {
		valor := transacciones[i]
		// k - valor = valor2, existe ese valor2?
		busqueda := K - valor
		if montos.Pertenece(busqueda) {
			return true
		}
		montos.Guardar(valor)
	}
	return false // acá paso por todas las transacciones buscando el valor ideal y no lo encontró.
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DE LA COMPLEJIDAD

1. Complejidad Temporal:
- El algoritmo realiza un único recorrido lineal sobre el slice de transacciones,
  lo que toma tiempo O(N), siendo N la cantidad de elementos en el arreglo.
- En cada iteración del bucle se realizan dos operaciones sobre la estructura de
  Hash (búsqueda con 'Pertenece/existe' e inserción con 'Guardar').
  Por definición de las tablas de Hash, tanto la búsqueda como la inserción toman
  tiempo constante O(1) en el caso promedio.
- Al realizar operaciones de costo O(1) dentro de un ciclo que se ejecuta N veces,
  la complejidad temporal total en el caso promedio es O(N) (Lineal).
- *Nota sobre el peor caso:* En el peor caso teórico del Hash (donde todas las claves
  colisionan en una misma lista), las operaciones tomarían O(N), haciendo que el
  total sea O(N²). Sin embargo, bajo la hipótesis de una buena función de hashing,
  asumimos el caso promedio de O(N).

2. Complejidad Espacial:
- Es O(N) (Lineal). En el peor de los casos (por ejemplo, si la función devuelve
  false o la pareja buscada está al final), el Hash terminará almacenando casi
  la totalidad de los N elementos del arreglo original, requiriendo un espacio de
  memoria extra que escala proporcionalmente con el tamaño de la entrada.
*/
