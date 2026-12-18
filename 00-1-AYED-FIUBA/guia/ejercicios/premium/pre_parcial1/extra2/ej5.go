package extra2

/*
Ejercicio 5

Se tiene una cadena que se asegura que en caso de borrar algunos paréntesis la cadena será balanceada
. Se pide implementar una función func cantBorradosBalanceada(cadena string) int que dada una cadena de este tipo, devuelva la cantidad mínima de paréntesis que se deben borrar para que la cadena esté balanceada
. Indicar y justificar la complejidad del algoritmo
. Ejemplos:
cadena: '()' -> 0
cadena: ')(' -> 2
cadena: '(()' -> 1
cadena: ')(()' -> 2
*/
const (
	PARENT_A = '('
	PARENT_C = ')'
)

func CantBorradosBalanceada(cadena string) int {
	borrados := 0
	abiertos := 0

	for i := 0; i < len(cadena); i++ {
		char := cadena[i]

		if char == PARENT_A {
			// Un paréntesis abre: espera un cierre en el futuro
			abiertos++
		} else if char == PARENT_C {
			// Un paréntesis cierra: intentamos emparejarlo con uno abierto
			if abiertos > 0 {
				abiertos-- // Pareja exitosa, consumimos un abierto
			} else {
				borrados++ // No hay nadie que lo abra, este ')' se debe borrar
			}
		}
	}

	// Al final, los '(' que quedaron colgados sin su ')' también se deben borrar
	return borrados + abiertos
}

/*
===============================================================================
                       RESPUESTA TEÓRICA DEL EXAMEN
===============================================================================

JUSTIFICACIÓN DE LA COMPLEJIDAD

1. Complejidad Temporal: Es O(n) (Lineal), siendo 'n' la longitud de la cadena de
   caracteres. El algoritmo realiza un único recorrido secuencial de izquierda a
   derecha evaluando cada componente una sola vez. Dentro del ciclo, todas las
   operaciones son comparaciones lógicas e incrementos/decrementos numéricos de
   costo constante O(1). No es posible optimizar este orden, ya que es obligatorio
   inspeccionar cada caracter para determinar el estado de balanceo global.

2. Complejidad Espacial: Es O(1) (Constante). A diferencia de una resolución clásica
   de balanceo que utiliza una estructura de Pila (Stack) dinámica de costo O(n),
   al contar con un único tipo de delimitador podemos sustituirla eficazmente por
   dos variables contadoras ('borrados' y 'abiertos'). La memoria utilizada no
   escala en absoluto con el tamaño de la cadena de entrada.
*/
