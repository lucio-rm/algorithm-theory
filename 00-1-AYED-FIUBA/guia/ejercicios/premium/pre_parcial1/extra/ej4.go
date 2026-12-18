package extra

/*
Ejercicio 4:
Implementar una primitiva para el hash cerrado filtro(func(V) bool) que elimine del hash todas las claves del mismo que tengan asociado un valor para el cual la función pasada por parámetro devuelva false.

Indicar y justificar la complejidad de la primitiva implementada.
*/
const (
	CRITERIO_REDIM = 0.7
	VACIO          = "VACIO"
	BORRADO        = "BORRADO"
	OCUPADO        = "OCUPADO"
)

type celdaHash[K comparable, V any] struct {
	clave  K
	dato   V
	estado string
}
type hashCerrado[K comparable, V any] struct {
	tabla    []celdaHash[K, V]
	cantidad int
	tamanio  int
}

func (hash *hashCerrado[K, V]) Filtro(f func(V) bool) {
	// Recorremos con índice para modificar la tabla real, no una copia
	for i := 0; i < hash.tamanio; i++ {
		// Evaluamos ÚNICAMENTE las celdas que realmente tienen un dato válido
		if hash.tabla[i].estado == OCUPADO {
			if !f(hash.tabla[i].dato) {
				// Cambiamos el estado a BORRADO (esencial en hash cerrado para no romper búsquedas)
				hash.tabla[i].estado = BORRADO
				hash.cantidad--
			}
		}
	}

	// Se hace AL FINAL de todo el recorrido para no alterar los índices mientras iteramos.
	if hash.tamanio > 11 { // Suponiendo un tamaño mínimo inicial
		factor := float64(hash.cantidad) / float64(hash.tamanio)
		if factor <= CRITERIO_REDIM {
			//hash.redimensionar(hash.tamanio / 2) // Función hipotética de redimensión
		}
	}
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DE LA COMPLEJIDAD

1. Complejidad Temporal: Es O(N) en el caso promedio y peor caso, siendo N el
   tamaño total de la tabla (hash.tamanio), NO la cantidad de elementos ocupados.
   Esto se debe a que la primitiva está obligada a inspeccionar secuencialmente
   cada uno de los casilleros del arreglo de la tabla para verificar su estado
   y aplicar la función de filtro.
   Las operaciones dentro del bucle (chequeo de estado, ejecución de f(v) y
   cambio a BORRADO) toman tiempo constante O(1).
   *Nota sobre redimensión:* Si se incluye la redimensión al final, al ser un
   proceso de O(N) que ocurre de manera muy esporádica (amortizado), no altera
   el orden lineal O(N) de la función.

2. Complejidad Espacial: Es O(1) (Constante). No se crean estructuras de datos
   auxiliares que dependan del volumen de elementos del hash; el filtrado y
   marcado de borrado se realiza "In-Place" sobre la misma tabla existente.
*/
