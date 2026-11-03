package rpl_1

/*
Implementar un programa que lea la entrada del usuario (es decir, entrada estándar) hasta que se ingrese una 's', e imprima la cantidad de líneas leídas.
*/

// package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	scanner := bufio.NewScanner(os.Stdin)
	contador := 0

	for scanner.Scan() {
		linea := scanner.Text()

		// para parar
		if linea == "s" {
			break
		}
		contador++
	}

	fmt.Println(contador)
}
