package calculadora

import (
	"strings"
	TDAPila "tdas/pila"
)

// pre condiciones: recibe una expresion en notacion infija de formato string
// post condiciones: devuelve la expresion convertida a notacion posfija
func ConvertirAPosfija(linea string) string {
	tokens := Tokenizar(linea)

	var salida []string
	pila := TDAPila.CrearPilaDinamica[Token]()

	// le mando al token que se procese a si mismo
	for i := 0; i < len(tokens); i++ {
		tokens[i].Procesar(pila, &salida)
	}

	for !pila.EstaVacia() {
		tope := pila.Desapilar()
		// me ahorro imprimir los parentesis que hayan quedado
		if tope.Valor() != "(" && tope.Valor() != ")" {
			salida = append(salida, tope.Valor())
		}
	}

	return strings.Join(salida, " ")
}
