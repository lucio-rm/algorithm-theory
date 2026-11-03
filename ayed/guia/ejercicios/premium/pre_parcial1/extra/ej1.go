package extra

/*

Ejercicio 1:
Se desea implementar una primitiva para la Cola Enlazada que permita “desencolar” el elemento del medio de la misma.
Implementar con la estructura de la cola tal cual se implementó durante la cursada.

Indicar y justificar la complejidad de la primitiva.
La firma debe ser func (cola *colaEnlazada[T]) EliminarMedio() T (en caso de no haber elementos, terminar con pánico, símil a Desencolar).
Explicar cómo deberías hacer para poder implementarla en tiempo constante O(1) si se pudiera modificar la estructura de la cola (y cómo deberían modificarse las demás primitivas para que el estado se mantenga correctamente)

*/

type nodoCola[T any] struct {
	dato      T
	siguiente *nodoCola[T]
}

type colaEnlazada[T any] struct {
	primero *nodoCola[T]
	ultimo  *nodoCola[T]
}

// EliminarMedio elimina y devuelve el elemento del medio de la cola en O(N).
func (cola *colaEnlazada[T]) EliminarMedio() T {
	if cola.primero == nil {
		panic("ERROR: no hay elementos en la cola")
	}

	// Caso especial 1: Solo hay 1 elemento en la cola
	if cola.primero == cola.ultimo {
		dato := cola.primero.dato
		cola.primero = nil
		cola.ultimo = nil
		return dato
	}

	// Caso especial 2: Hay exactamente 2 elementos
	// Se define por convención que el "medio" es el primero
	if cola.primero.siguiente == cola.ultimo {
		dato := cola.primero.dato
		cola.primero = cola.ultimo
		return dato
	}

	// Estrategia de punteros flotantes (Tortuga y Correcaminos) para N >= 3
	lento := cola.primero
	rapido := cola.primero
	var anterior *nodoCola[T] = nil

	// Avanzamos 'rapido' de a dos posiciones y 'lento' de a una
	for rapido != nil && rapido.siguiente != nil {
		rapido = rapido.siguiente.siguiente
		anterior = lento
		lento = lento.siguiente
	}

	// 'lento' quedó apuntando exactamente al nodo central
	datoEliminado := lento.dato

	// Desconectamos el nodo del medio haciendo el "puente"
	anterior.siguiente = lento.siguiente

	// Si el nodo eliminado hubiese sido el último (salvaguarda de estructura)
	if lento == cola.ultimo {
		cola.ultimo = anterior
	}

	return datoEliminado
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

1. JUSTIFICACIÓN DE LA COMPLEJIDAD (Estructura Actual)
-------------------------------------------------------------------------------
- COMPLEJIDAD TEMPORAL: Es O(N). Dado que la estructura clásica de la cola solo
  posee punteros al 'primero' y 'ultimo', no hay forma de saltar directamente al
  centro. El algoritmo debe realizar un recorrido secuencial de la estructura.
  Utilizando la técnica de punteros (rápido/lento), el bucle se ejecuta N/2 veces.
  Por principio de notación Big-O, las constantes se descartan, resultando en
  una complejidad lineal de O(N).
- COMPLEJIDAD ESPACIAL: Es O(1) (Constante). Solo se utilizan tres referencias
  temporales de punteros ('lento', 'rapido' y 'anterior') cuya ocupación de memoria
  no escala con la cantidad de elementos en la cola.


2. EXPLICACIÓN PARA IMPLEMENTACIÓN EN TIEMPO CONSTANTE O(1)
-------------------------------------------------------------------------------
Para poder resolver 'EliminarMedio' en O(1), es indispensable rediseñar por completo
la estructura interna tanto de la cola como de los nodos.

Modificaciones en la Estructura de Datos:
1. Nodos Doblemente Enlazados: Cada nodo debe poseer un puntero al 'siguiente' y
   otro al 'anterior'. Esto permite eliminar un nodo intermedio en O(1) sin tener
   que buscar el nodo previo mediante un recorrido lineal.
2. Puntero al Medio en la Cola: La estructura de la cola debe guardar un puntero
   directo al nodo del medio actual (*nodoCola[T]).
3. Contador de Largo: La cola debe mantener un entero 'largo' para saber en todo
   momento cuántos elementos hay almacenados.

Estructura ideal:
type nodoColaModificado[T any] struct {
    dato      T
    siguiente *nodoColaModificado[T]
    anterior  *nodoColaModificado[T]
}
type colaModificada[T any] struct {
    primero *nodoColaModificado[T]
    ultimo  *nodoColaModificado[T]
    medio   *nodoColaModificado[T]
    largo   int
}

Modificación y mantenimiento de las demás primitivas:
- Encolar(elemento):
  * Se incrementa 'largo' en 1.
  * Si el nuevo 'largo' altera la paridad (por ejemplo, pasa de un largo par a impar),
    el puntero 'medio' se actualiza moviéndose una posición hacia adelante
    (cola.medio = cola.medio.siguiente). En caso contrario, se queda quieto.
- Desencolar():
  * Se decrementa 'largo' en 1.
  * Si el nuevo 'largo' altera la paridad de forma inversa (de impar a par), el
    puntero 'medio' se ajusta retrocediendo o avanzando una posición según el criterio
    de redondeo elegido para mantener el centro simétrico.
- EliminarMedio():
  * Se accede directamente al nodo mediante 'cola.medio' en tiempo O(1).
  * Se realiza el puente de punteros utilizando los enlaces dobles:
    (medio.anterior.siguiente = medio.siguiente; medio.siguiente.anterior = medio.anterior) en O(1).
  * Se decrementa 'largo' en 1 y se desplaza el puntero 'medio' a su nodo adyacente
    adecuado en O(1) para restablecer la invariante del centro de la cola.
*/
