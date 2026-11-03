package rpl_1

/*
Implementar una función que lea un archivo pasado por parámetro y cuenten la cantidad de caracteres alfanuméricos dentro del mismo (es decir, letras y números).
*/
// package alfanum
import (
	"bufio"
	"os"
)

func AlfanumericoEnArchivo(ruta string) int {
	archivo, err := os.Open(ruta)
	if err != nil {
		return 0
	}
	defer archivo.Close()

	contador := 0
	scanner := bufio.NewScanner(archivo)

	for scanner.Scan() {
		linea := scanner.Text()
		//cada caracter
		for _, char := range linea {
			// letra o numero
			if (char >= 'a' && char <= 'z') || (char >= 'A' && char <= 'Z') || (char >= '0' && char <= '9') {
				contador++
			}
		}
	}

	return contador
}
