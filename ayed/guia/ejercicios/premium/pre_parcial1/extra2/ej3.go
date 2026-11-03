package extra2

/*

Ejercicio 3

En un diccionario todas las claves tienen que ser diferentes, no así sus valores
. Escribir en Go una primitiva para el hash cerrado func (dicc *hashCerrado[K, V]) CantidadValoresDistintos() int que, sin usar el iterador interno, dado un hash devuelva la cantidad de valores diferentes que almacena
. Se puede suponer que el tipo V (el genérico de los valores) en este caso también es comparable, como lo son las claves
. Indicar y justificar el orden del algoritmo


*/
import "tdas/diccionario"

const (
	VACIO   = "VACIO"
	OCUPADO = "OCUPADO"
	BORRADO = "BORRADO"
)

type nodoClaveValor[K comparable, V comparable] struct {
	estado string
	clave  K
	dato   V
}
type hashCerrado[K comparable, V comparable] struct {
	tabla    []nodoClaveValor[K, V]
	cantidad int
	tamanio  int
}

func (dicc *hashCerrado[K, V]) CantidadValoresDistintos() int {
	if dicc.cantidad == 0 {
		return 0
	}

	// 1. Instanciamos el hash auxiliar de la biblioteca.
	// La CLAVE del nuevo hash es el VALOR (V) del hash original.
	// El VALOR del nuevo hash puede ser un bool (actúa como Set).
	valoresUnicos := diccionario.CrearHash[V, bool]()

	// 2. Recorremos la tabla física del hash cerrado
	for i := 0; i < dicc.tamanio; i++ {
		if dicc.tabla[i].estado == OCUPADO {
			// 3. Guardamos SOLAMENTE el dato (V) en nuestro "Set"
			// No hace falta validar con Pertenece, Guardar() lo pisa automáticamente
			valoresUnicos.Guardar(dicc.tabla[i].dato, true)
		}
	}

	// 4. La cantidad de elementos en el hash auxiliar es tu respuesta
	return valoresUnicos.Cantidad()
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DE LA COMPLEJIDAD

1. Complejidad Temporal: Es O(M) en el caso promedio, siendo M el tamaño físico
   de la tabla del diccionario (dicc.tamanio). El algoritmo realiza un único
   recorrido lineal por el arreglo de celdas para inspeccionar el estado de cada
   una. Por cada celda en estado OCUPADO, realiza una operación de inserción en
   un mapa nativo de Go, el cual por debajo utiliza una estructura de Hash Abierto.
   Dado que las operaciones de inserción en una tabla de Hash toman tiempo constante
   O(1) en el caso promedio, el costo total del ciclo se mantiene lineal respecto
   al tamaño total del arreglo contenedor.

2. Complejidad Espacial: Es O(N) en el peor de los casos, siendo N la cantidad de
   elementos efectivos almacenados (dicc.cantidad). En el escenario de que todos
   los valores del diccionario sean diferentes, el mapa auxiliar 'valoresUnicos'
   deberá almacenar una clave por cada elemento ocupado, requiriendo un espacio de
   memoria extra que escala de manera lineal con el volumen de datos reales.
*/
