package extra3

/*
Implementar la función 'InvertirAgrupando' con la siguiente firma:
func InvertirAgrupando( dicc Diccionario[K, V], cmpValores func(V, V) bool) Diccionario[V, Lista[K]]

La función debe devolver un nuevo diccionario, cumpliendo las siguientes condiciones:

1. Las claves del nuevo diccionario serán los valores V del diccionario original.
2. El valor para cada clave será una lista de las claves k originales que estaban asociadas a ese valor V (no importa el orden en el que quede).

Ejemplo:
Si el diccionario original es: {'Ana': 10, 'Beto': 20, 'Carla': 10, 'Dani': 20, 'Facu': 40}

El nuevo diccionario tendría las siguientes claves asociadas a las correspondientes listas:
{10: ['Ana', 'Carla'], 20: ['Beto', 'Dani'], 40: ['Facu']}

Indicar y Justificar la complejidad temporal del algoritmo implementado.
*/
import (
	TDADiccionario "tdas/diccionario"
	TDALista "tdas/lista"
)

// Las firmas y structs que te da el enunciado son informativos de cómo están hechas las estructuras por dentro.
// Como te pasan la interfaz en la firma de la función, debés usar los métodos del TDA.

func InvertirAgrupando[K comparable, V any](dicc TDADiccionario.Diccionario[K, V], cmpValores func(V, V) bool) TDADiccionario.Diccionario[V, TDALista.Lista[K]] {

	// Creamos el nuevo diccionario donde la clave es el valor V original, y el dato es una Lista de K
	nuevoDicc := TDADiccionario.CrearHash[V, TDALista.Lista[K]]()

	// Creamos el iterador para recorrer de punta a punta el diccionario original
	iter := dicc.Iterador()

	for iter.HayAlgoMas() {
		claveOriginal, valorOriginal := iter.VerActual()

		// Caso A: El valor todavía no está en el nuevo diccionario
		if !nuevoDicc.Pertenece(valorOriginal) {
			// Creamos una lista NUEVA e independiente para esta clave
			listaNueva := TDALista.CrearListaEnlazada[K]()
			listaNueva.InsertarUltimo(claveOriginal)

			// Guardamos la lista nueva asociada a ese valor
			nuevoDicc.Guardar(valorOriginal, listaNueva)
		} else {
			// Caso B: El valor ya existía (ej: ya estaba el 10 de Ana, y ahora viene Carla)
			// Obtenemos la lista que ya estaba guardada en el nuevo diccionario
			listaExistente := nuevoDicc.Obtener(valorOriginal)

			// Le agregamos la nueva clave al final
			listaExistente.InsertarUltimo(claveOriginal)

			// NOTA DE GO: Al ser la lista un TDA que se maneja por punteros internamente,
			// no hace falta volver a hacer un nuevoDicc.Guardar, la modificación impacta directo.
		}

		// Nunca te olvides de avanzar el iterador para evitar bucles infinitos
		iter.Avanzar()
	}

	return nuevoDicc
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL

Definamos N como la cantidad de elementos (pares clave-valor) en el diccionario original.

1. Creación de Estructuras: Crear el hash vacío toma tiempo constante O(1).
2. Iteración Principal: El bucle 'for' se ejecuta exactamente N veces ya que el
   iterador del diccionario recorre secuencialmente todas las celdas de la tabla.
3. Operaciones Internas del Bucle (Caso Promedio):
   - 'iter.VerActual()' y 'iter.Avanzar()' toman tiempo constante O(1).
   - 'nuevoDicc.Pertenece()' toma tiempo constante O(1) bajo la hipótesis de
     una buena función de hashing en el caso promedio.
   - 'TDALista.CrearListaEnlazada()' e 'InsertarUltimo()' toman tiempo constante O(1)
     (las listas enlazadas de la cátedra mantienen un puntero al último nodo,
     permitiendo inserciones al final sin recorrer la lista).
   - 'nuevoDicc.Guardar()' y 'nuevoDicc.Obtener()' toman tiempo constante O(1)
     en el caso promedio del hash.

Complejidad Temporal Total (Caso Promedio):
Al realizar operaciones de costo O(1) dentro de un ciclo que itera N veces, la
complejidad temporal final del algoritmo es de orden lineal: O(N).

*Nota sobre la función de comparación (cmpValores):* El enunciado te da un parámetro
'cmpValores func(V, V) bool'. Dado que estamos utilizando una estructura de Diccionario
(Hash) para agrupar los datos en tiempo lineal O(N), esta función de comparación no
es necesaria para resolver el problema ni altera la complejidad, ya que la asignación
y validación de las claves se delega directamente a la función de hashing interna del TDA.
*/
