package extraEm

/*
Implementar Potencia(base, exp int) int en O(logn) usando división y conquista.
Justificar con Teorema Maestro.
*/
func Potencia(base, exp int) int {
	if exp == 0 {
		return 1
	}

	mitad := Potencia(base, exp/2)

	if exp%2 == 0 {
		return mitad * mitad
	}

	return base * mitad * mitad
}
