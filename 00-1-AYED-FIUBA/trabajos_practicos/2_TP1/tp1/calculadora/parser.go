package calculadora

// pre condiciones: recibe un caracter en formato string
// post condiciones: devuelve true si es un +-*/^ o (), false si es un numero
func esOperadorOPar(c string) bool {
	return c == "+" || c == "-" || c == "*" || c == "/" || c == "^" || c == "(" || c == ")"
}

// pre condiciones: recibe la linea que fue leida de la consola
// post condiciones: devuelve un arreglo de "Tokens" para despues ser procesados
func Tokenizar(linea string) []Token {
	var tokens []Token
	buffer := ""

	for i := 0; i < len(linea); i++ {
		char := string(linea[i])

		if char == " " {
			if len(buffer) > 0 {

				tokens = append(tokens, CrearToken(buffer))
				buffer = ""
			}
			continue
		}

		if esOperadorOPar(char) {
			if len(buffer) > 0 {
				tokens = append(tokens, CrearToken(buffer))

				buffer = ""
			}
			tokens = append(tokens, CrearToken(char))
		} else {
			buffer += char
		}

	}

	if len(buffer) > 0 {
		tokens = append(tokens, CrearToken(buffer))

	}

	return tokens
}
