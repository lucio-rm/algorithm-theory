package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"tp0/ejercicios"
)

/*
por que cada import:
. fmt -> mostrar en consola
. bufio -> para leer los archivos
. strconv -> para transformar strings en int ( o float) y viceversa
. os -> para abrir archivos, editarlos, etc.
. tp0/ejercicios -> para usar el package creado
*/

// pre condiciones: recibe como 'string' la ruta del archivo
// post condiciones: devuelve un array de enteros que tiene el archivo pasado
func leer_archivo(ruta string) []int {
	archivo, err := os.Open(ruta)
	if err != nil {
		fmt.Printf("Hubo un error %v al abrir el archivo %s.", ruta, err)
		return nil
	}
	defer archivo.Close()

	var numeros []int
	scanner := bufio.NewScanner(archivo)

	for scanner.Scan() {
		texto := scanner.Text()
		numero, _ := strconv.Atoi(texto)
		//ahí lo paso de string a int
		numeros = append(numeros, numero)

	}
	return numeros
}

func main() {
	array_1 := leer_archivo("archivo1.in")
	array_2 := leer_archivo("archivo2.in")

	// uso la funcion que creé para compararlos y despues determino cual es el ganador (el mayor)
	resultado := ejercicios.Comparar(array_1, array_2)

	var ganador []int
	if resultado == 1 {
		ganador = array_1
	} else if resultado == -1 {
		ganador = array_2
	} else {
		ganador = array_1
	}

	// ordeno con la funcion creada
	ejercicios.Seleccion(ganador)

	for _, num := range ganador {
		fmt.Println(num)
	}
}
