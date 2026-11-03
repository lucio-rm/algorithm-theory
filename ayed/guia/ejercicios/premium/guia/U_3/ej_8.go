package u3

/*

pag 17 - 3.8:
(⋆⋆⋆⋆) Se quiere ordenar un arreglo de películas por su género. No se conoce
cuántos, ni cuáles son estos géneros, pero se sabe que son muy pocos comparando
con la cantidad de películas a ordenar. Diseñar un algoritmo que permita
ordenar las películas en tiempo lineal de la cantidad de películas y explique
ćomo funcionaría sobre las siguientes películas:
Donnie Darko (2001): Thriller psicológico
Juno (2007): Coming of age
The Shining (1980): Thriller psicológico
Labyrinth (1986): Fantasía
Ferris Bueller’s Day Off (1986): Coming of age

*/

/*
resolucion:
peliculas []string
generos []string
len(generos) < len(peliculas)

es un arreglo dentro de un arreglo? clave valor?
[pelicula: genero, pelicula2: genero2, ...]
arr[pelicula][genero] = asi accedo al genero?

recorro 1 vez el arreglo, y guardo todos los posibles generos en un array/slice nuevo (generos).
sé que en el peor de los casos, len(generos) = len(peliculas)

y despues tengo que hacer una funcion para optimizar, porque:
haria len(generos) recorridos, para ordenar todas las peliculas con respecto a su genero.
eso es O(n) + O(n) + ... = O(n) sigue siendo lineal. adentro de los for hago operaciones constantes.


func ordenoxGenero(pel, gen []string, cant int) int {
	contador := 0
	for peliculas := range pel {

	}

}
// hago un algoritmo parecido a Counting Sort (cuento los generos, lo ordeno en  base a su 'frecuencia' con las peliculas).
func Ord(arr []string) {
	cant_p := len(arr)
	generos := make([]string, cant_p)
	for peliculas := range arr {
		if arr[peliculas] not in generos { // para que no se repitan los generos
			generos := append(generos, arr[peliculas])
		}
	}
	cant_g := len(generos)

}



*/
// El algoritmo ideal para esto es un Bucket Sort implementado con un Diccionario.
// Cada clave del diccionario es el género (la "cubeta"), y el valor es una lista enlazada o slice dinámico con las películas que pertenecen a ese género.

type Pelicula struct {
	Nombre string
	Genero string
}

func OrdenarPorGenero(peliculas []Pelicula) {
	// 1. Creamos las cubetas usando una Tabla de Hash (map)
	cubetas := make(map[string][]Pelicula)

	// 2. Clasificamos cada película en su cubeta correspondiente
	for _, p := range peliculas {
		cubetas[p.Genero] = append(cubetas[p.Genero], p)
	}

	// 3. Reconstruimos el arreglo original
	// esto es O(K.n), siendo k la cantidad de generos (constante, no suma). en el peor de los casos que el enunciado aclaro que no pasa, k = n, O(n²).
	indice := 0
	for _, listaPeliculas := range cubetas {
		for _, p := range listaPeliculas {
			peliculas[indice] = p
			indice++
		}
	}
}
