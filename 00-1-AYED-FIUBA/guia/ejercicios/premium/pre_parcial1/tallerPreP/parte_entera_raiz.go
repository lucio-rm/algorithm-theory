package pre_parcial

/*
PARTE ENTERA DE LA RAIZ

Implementar una función que, por división y conquista, permita obtener la parte entera de la raíz cuadrada de un número N en tiempo O(log N).
Por ejemplo:
n = 10 -> debe devolver 3
n = 25 -> debe devolver 5
*/

func cuadrado(n int) int {
	return n * n
}

func parteEnteraRaiz(n, ini, fin int) int {
	if ini > fin {
		return fin
	}
	mitad := (ini + fin) / 2
	if cuadrado(mitad) == n {
		return mitad
	}
	if cuadrado(mitad) > n {
		return parteEnteraRaiz(n, ini, mitad-1)
	} else {
		return parteEnteraRaiz(n, mitad+1, fin)
	}
}

func ParteEnteraRaiz(n int) int {
	return parteEnteraRaiz(n, 0, n)
}
