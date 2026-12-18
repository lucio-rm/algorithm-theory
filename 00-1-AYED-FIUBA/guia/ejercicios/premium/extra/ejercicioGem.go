package extra

//ya puse los import

// crear una funcion usando Division y conquista

/*
Consigna:
Llega un arreglo enorme con los nombres de los pacientes mezclados (ej: ["Lucio", "Ana", "Carlos", "Beatriz"]).
Tenés que hacer una función llamada 'AtenderPacientes' que haga lo siguiente:

	División y Conquista: Tomar ese arreglo desordenado y, usando el algoritmo Merge Sort o Quick Sort (que vimos en el Tema 6 y están en la guía), ordenar a los pacientes alfabéticamente.

	Ingreso (Cola): Una vez que el arreglo está ordenado alfabéticamente, vas a agarrar uno por uno y meterlos en tu Cola de pacientes.

	Control de Errores (Pila): De repente, el hospital te dice que ingresaste mal los datos. Te piden que saques a todos los pacientes de la Cola, pero quieren que el registro final quede invertido (que el último paciente alfabéticamente sea el primero en la lista final). Vas a usar tu Pila para sacar a los pacientes de la cola, "invertirlos", y devolver un nuevo arreglo (slice) final.

	Requisitos estrictos:
- Debés escribir el código completo en Go.
- En el archivo ejercicioGem.go, arriba de cada función que crees (tanto el ordenamiento como la función principal), tenés que comentar cuál es la Complejidad Temporal (Big-$\mathcal{O}$) y Espacial, justificando brevemente por qué.
- Debés usar el Teorema Maestro para justificar la complejidad de tu función de División y Conquista.


*/

//type algo() struct {}

//cheat: usar lista enlazada

/*

type listaEnlazada[T any] struct {
    primero *nodoLista[T] // Flecha hacia el vagón 1
    ultimo  *nodoLista[T] // Flecha hacia el vagón final
    largo   int
}

*/
