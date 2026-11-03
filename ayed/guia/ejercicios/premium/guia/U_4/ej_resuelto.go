package u4

/*

1. Para un hash cerrado, implementar una primitiva func (hash hashCerrado[K,
V]) Claves() Lista[K] que reciba un hash y devuelva una lista con sus
claves, sin utilizar el iterador interno.
2. Repetir lo mismo para un hash abierto.
3. Implementar de nuevo la operación, en este caso como una función.

*/

/*
partiendo del punto 1., es importante notar que no podemos utilizar el iterador externo, ya que se trata de una primitiva para el hash ( y es una mala práctica que, dado que el iteradord ependa del hash, ahora hagamos que el hash dependa del iterador).

HASH CERRADO
para este punto, sólo es necesario iterar campo por campo, considerando únicamente aquellos que están ocupados.
*/
// func (hash hashCerrado[K, V]) Claves() Lista[K] {
// 	claves := CrearListaEnlazada[K]()
// 	for _, celda := range hash.tabla {
// 		if celda.estado == OCUPADO {
// 			claves.InsertarUltimo(celda.clave)
// 		}
// 	}
// 	return claves
// }

/*
es importante notar que en este ejercicio se está evaluando que sabemos trabajar internamente con el hash cerrado. Los puntos importantes:
- sabemos cuales son los campos de la estructura.
- sabemos que la tabla es de tipo []campo[K, V] o bien []celda[K, V], y no []*celda[K, V], puesto que es completamente innecesario otro grado de indirección (como se analiza en la respectiva clase práctica).
- Entendermos que el estado correcto a considerar es el de OCUPADO, que es un enumerativo. Cuanto mucho, una constante. Definitivamente no un "ocupado".

HASH ABIERTO
para este caso, consideramos todas las listas, las cuales podemos ir iterando utilizando el iterador externo o interno. Aquí mostrmoas una implementacion utilizandoe l iterador interno, no porque sea mejor implemencatacioń,.sino para que tengan un ejemplo de uso (ya que probablemente la primera idea que tengan ustedes será con el externo).
*/
// func (hash hashAbierto[K, V]) Claves() Lista[K] {
// 	claves := CrearListaEnlazada[K]()
// 	for _, lista := range hash.tabla {
// 		lista.Iterar(func(par parClaveValor[K, V]) bool {
// 			claves.InsertarUltimo(par.clave)
// 			return true
// 		})
// 	}
// 	return claves
// }

/*
Aclaración: hay quienes deciden implementar el hash abierto de tal forma que no tenga listas vacías (esto es, si una posición aun no ha sido utliizada, entonces se guarda nil y se crea la lista cuando sea necesaria). Esto es totalmente válido, y en todo caso con aclararlo en algún lado es suficiente (pero debe hacerse la validación contra nil en ese caso).

Función
En este caso, no sólo si'esta permitido utilizar el iterador externo del hash, sino que no nos queda otraopció, dado que no es posible acceder a los campos internos de la estructura. Además, en aprticular no se nos dice cuál es la implementación, cosa queno es necesario conocer.
Entonces simplemente iteramos utilizadno el iterador externo y guardamos en un alista.
*/

// func ClavesDiccionario(dic Diccionario) Lista[K] {
// 	claves := CrearListaEnlazada[K]()
// 	for iter := dic.Iterador(); iter.HaySiguiente(); iter.Siguiente() {
// 		clave, _ := iter.VerActual()
// 	}
// 	return claves
// }

// Utilizando el iterador interno. Ahora implementamos también  (ya sea como función o primitiva) utilizando el iterador interno exclusivamente:

// func (hash hashAbierto[K, V]) Claves() Lista[K] { // vale también para cerrado
// 	claves := CrearListaEnlazada[K]()
// 	hash.Iterar(func(clave K, valor V) bool {
// 		claves.InsertarUltimo(clave)
// 		return true
// 	})
// 	return claves
// }
