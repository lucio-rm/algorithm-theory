package calculadora

import TDAPila "tdas/pila"

const ASOC_IZQUIERDA = "L"
const ASOC_DERECHA = "R"

const PREC_SUMA_RESTA = 1
const PREC_MULT_DIV = 2
const PREC_POTENCIA = 3

// pre condiciones: -
// post condiciones: define el comportamiento que deben tener todos los tokens
type Token interface {
	Valor() string
	Precedencia() int
	Asociatividad() string
	Procesar(pila TDAPila.Pila[Token], salida *[]string)
}

// tipo "operando"
type Operando struct {
	valor string
}

// pre condiciones: aca la estructura ya fue creada
// post condiciones: devuelve el valor en string del numero
func (o Operando) Valor() string {
	return o.valor
}

// pre condiciones: -
// post condiciones: devuelve 0 porque los numeros no tienen precedencia.
func (o Operando) Precedencia() int {
	return 0
}

// pre condiciones: -
// post condiciones: devuelve vacio porque los numeros no asocian
func (o Operando) Asociatividad() string {
	return ""
}

// pre condiciones: recibe la pila de operadores y el arreglo de salida
// post condiciones: manda el numero directo a la salida
func (o Operando) Procesar(pila TDAPila.Pila[Token], salida *[]string) {
	*salida = append(*salida, o.valor)
}

// creo el tipo "operador"
type Operador struct {
	valor string
	prec  int
	asoc  string
}

// pre condiciones: que la estructura haya sido creada
// post condiciones: devuelve el valor en string del operador
func (o Operador) Valor() string {
	return o.valor
}

// pre condiciones: -
// post condiciones: devuelve la precedencia del operador
func (o Operador) Precedencia() int {
	return o.prec
}

// pre condiciones: -
// post condiciones:devuelve "L" o "R".
func (o Operador) Asociatividad() string {
	return o.asoc
}

// pre condiciones: recibe la pila de operadores y el arreglo de salida
// post condiciones: desapila los operadores de >= precedencia a la salida, y despues se apila
func (o Operador) Procesar(pila TDAPila.Pila[Token], salida *[]string) {
	for !pila.EstaVacia() {
		tope := pila.VerTope()

		if tope.Valor() == "(" {
			break
		}

		precTope := tope.Precedencia()
		precNueva := o.prec

		if precTope > precNueva || (precTope == precNueva && o.asoc == ASOC_IZQUIERDA) {
			*salida = append(*salida, pila.Desapilar().Valor())
		} else {
			break
		}
	}
	pila.Apilar(o)
}

// creo el tipo "(" y le asigno su valor precedencia y asociatividad
type ParentesisApertura struct{}

func (p ParentesisApertura) Valor() string {
	return "("
}
func (p ParentesisApertura) Precedencia() int {
	return 0
}
func (p ParentesisApertura) Asociatividad() string {
	return ""
}

// pre condiciones: recibe la pila de operadores
// post condiciones: se apila a si mismo como un "bloqueador"
func (p ParentesisApertura) Procesar(pila TDAPila.Pila[Token], salida *[]string) {
	pila.Apilar(p)
}

// creo el tipo ")" y le asigno su valor precedencia y asociatividad
type ParentesisCierre struct{}

func (p ParentesisCierre) Valor() string {
	return ")"
}
func (p ParentesisCierre) Precedencia() int {
	return 0
}
func (p ParentesisCierre) Asociatividad() string {
	return ""
}

// pre condiciones: recibe la pila de operadores y el arreglo de salida
// post condiciones: desapila todo a la salida hasta encontrar el parentesis que abre y lo descarta
func (p ParentesisCierre) Procesar(pila TDAPila.Pila[Token], salida *[]string) {
	for !pila.EstaVacia() && pila.VerTope().Valor() != "(" {
		*salida = append(*salida, pila.Desapilar().Valor())
	}

	if !pila.EstaVacia() && pila.VerTope().Valor() == "(" {
		pila.Desapilar()
	}
}

// pre condiciones: recibe un string
// post condiciones: devuelve la estructura correcta que implementa la interfaz de Token
func CrearToken(str string) Token {
	switch str {
	case "+", "-":
		return Operador{valor: str, prec: PREC_SUMA_RESTA, asoc: ASOC_IZQUIERDA}

	case "*", "/":
		return Operador{valor: str, prec: PREC_MULT_DIV, asoc: ASOC_IZQUIERDA}

	case "^":
		return Operador{valor: str, prec: PREC_POTENCIA, asoc: ASOC_DERECHA}

	case "(":
		return ParentesisApertura{}
	case ")":
		return ParentesisCierre{}

	default:
		return Operando{valor: str}
	}
}
