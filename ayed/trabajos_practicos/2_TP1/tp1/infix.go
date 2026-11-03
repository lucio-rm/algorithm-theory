package main

import (
	"bufio"
	"fmt"
	"infix/calculadora"
	"os"
)

// lee linea por linea, convierte a posfija y lo imprime.
func main() {
	scanner := bufio.NewScanner(os.Stdin)
	for scanner.Scan() {
		linea := scanner.Text()

		if len(linea) == 0 {
			continue
		}

		resultado := calculadora.ConvertirAPosfija(linea)
		fmt.Println(resultado)
	}
}
