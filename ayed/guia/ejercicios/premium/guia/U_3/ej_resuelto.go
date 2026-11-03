package u3

/*

Se tiene un arreglo de cadenas que representan fechas de la forma YYYYMMDD (ej:
20110626 representa el 26/06/2011). Implementar un algoritmo lineal que las ordene
de forma creciente.

*/

/*
resolucion :
MSB     LSB
YYYY MM DD

palabra[0:4] -> Y
palabra[4:6] -> M
palabra[6:] -> D

Algoritmo tiene que ser O(n)
hago 3 for, implemento una funcion en cambio. y la paso Y M D por parametro

func OrdFechas(arr []string) {
	cant_f = len(arr)
	for _, palabra := range arr {
		Y := palabra[0:4]
		M := palabra[4:6]
		D := palabra[6:]

	}

}
y hasta ahi llegue
*/
/*
func OrdenarFechas(fechas []string) {
	ordenarPorTiempo(fechas, 31, 6, 8);
	ordenarPorTiempo(fechas, 12, 4, 6);
	ordenarPorTiempo(fechas, 10000, 0, 4);
}
func ordenarPorTiempo(fechas []string, largo int, indiceIni int, indiceFin int) {
	tiempos := make([]Lista[string], largo)
	for i := 0; i < largo; i++ {
		tiempos[i] = CrearListaEnlazada[string]()
	}

	for fecha := range fechas {
		tiempo = int(fecha[indiceIni:indiceFin])
		tiempos[tiempo].InsertarUltimo(fecha)
	}

	indice := 0
	for lista := range dias {
		for iter := lista.Iterador(); iter.HaySiguiente(); iter.Siguiente(), indice {
			fechas[indice] = iter.VerActual()
		}
	}
}
*/
