package final_130726

/*
Enunciado ejercicio 3:

Sabemos que, en Go, concatenar 2 strings (str1 + str2) es O(n + m) siendo n y m el largo de las cadenas. También sabemos que podemos obtener el array de caracteres (runes) que corresponde a un string( []rune(str)) en tiempo lineal, y podemos luego acceder a una posición de un arreglo en tiempo constante.
Asimismo, podemos obtener nuevamente el string en tiempo lineal (string(arrRuens)).

Queremos implementar un algoritmo que recibe un arreglo de k strings, y devuelva un string con todo junto, sin separaciones. Alan implementó el algoritmo del dorso, que efectivamente devuelve lo pedido. Bárbara lo utilizó, y demoraba *demasiado*, y le pidió "amablemente" que lo corrija. Indicar cuál es el problema del agloritmo, y cómo lo corregirías para que funcione en *un tiempo acorde*. Para tu análisis podés considerar que todas las cadenas son del mismo largo m (-> caracteres del arreglo final es n=k.m).

Aclaración: no usar strings.Join, por supuesto.

El codigo de Alan:
func join(cadenas []string) string {
	resultado := ""
	for _, cad := range cadenas {
		resultado += cad
	}
	return resultado
}

*/
/*
Comentario del planteo:
El problema en Go es que los strings son inmutables. Al hacer resultado += cad, internamente Go crea un arreglo nuevo, copia todo lo viejo y le pega lo nuevo. Esto hace que sumar K cadenas de tamaño M sea O(1 + 2 + 3... K) * M -> O(K^2 * M).
La solución bárbara es precalcular el tamaño total necesario, crear un arreglo subyacente de tamaño exacto O(1 llamada a memoria), y copiar las runes (letras) llenando los casilleros.
*/

func join(cadenas []string) string {
	if len(cadenas) == 0 {
		return ""
	}

	// 1. Calculamos el tamaño total para crear el arreglo una sola vez
	largoTotal := 0
	for _, cad := range cadenas {
		largoTotal += len([]rune(cad))
	}

	// 2. Pre-alojamos el arreglo de runes con el tamaño final
	resultadoRunes := make([]rune, largoTotal)

	// 3. Llenamos el arreglo linealmente
	indiceActual := 0
	for _, cad := range cadenas {
		runesCadena := []rune(cad)
		for _, caracter := range runesCadena {
			resultadoRunes[indiceActual] = caracter
			indiceActual++
		}
	}

	// 4. Convertimos a string al final (O(n) una única vez)
	return string(resultadoRunes)
}

/*
Complejidad:
Temporal: O(K * M) donde K es la cantidad de cadenas y M su longitud promedio (O(N) donde N es la cantidad total de caracteres). Recorremos cada cadena primero para sacar el largo, y luego para copiar char por char al arreglo. Todo es lineal.
Espacial: O(K * M) para crear el arreglo auxiliar resultadoRunes.
*/
