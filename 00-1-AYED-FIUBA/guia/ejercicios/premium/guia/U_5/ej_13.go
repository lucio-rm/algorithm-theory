package u5

/*
pag 27 - 5.13:
(⋆⋆⋆⋆) Implementar una función que reciba un arreglo ordenado y devuelva un arreglo o lista con los elementos en orden para ser insertados en un ABB, de tal forma que al insertarlos en dicho orden se asegure que el ABB quede balanceado. ¿ Cómo cambiarías tu resolución sin en vez de querer guardarlos en un ABB se fueran a insertar en un AVL?





que onda profe, es trampa? chiclin
no cambio mi resolucion. porque al dividir a la mitad, sé que tengo la misma cantidad de altura (o distancias de la raiz hacia la hoja), en la parte de la izquierda y de la derecha.

| h_izq - h_der | <= 1 . siempre da menorigual a 1, porque hace la division de len(arr) / 2
*/

// ArregloABalanceado recibe un arreglo ordenado y devuelve un slice con
// el orden exacto en el que hay que insertar los elementos para que el ABB quede balanceado.
func ArregloABalanceado[T any](arr []T) []T {
	var resultado []T
	// Llamamos a nuestra función recursiva de división y conquista
	armarBalanceadoRec(arr, 0, len(arr)-1, &resultado)
	return resultado
}

func armarBalanceadoRec[T any](arr []T, inicio, fin int, resultado *[]T) {
	// 1. CASO BASE: Si el inicio supera al fin, el subarreglo está vacío. Cortamos.
	if inicio > fin {
		return
	}

	// 2. MI TRABAJO: Calculo el medio del subarreglo actual.
	// Ese elemento va a ser la "raíz" de este subárbol, así que lo guardo primero.
	medio := (inicio + fin) / 2
	*resultado = append(*resultado, arr[medio])

	// 3. DELEGAR:
	// Primero mando a procesar toda la mitad izquierda (hijos izquierdos)
	armarBalanceadoRec(arr, inicio, medio-1, resultado)

	// Luego mando a procesar toda la mitad derecha (hijos derechos)
	armarBalanceadoRec(arr, medio+1, fin, resultado)
}
