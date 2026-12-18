package u4

/*

(⋆⋆⋆⋆⋆) Se quiere implementar un TDA Diccionario con las siguientes primitivas:
Obtener(x) devuelve el valor de x en el diccionario; Insertar(x, y) inserta
en el diccionario la clave x con el valor y (entero); Borrar(x) borra la entrada
de x; Add(x, n) le suma n al contenido de x; AddAll(m) le suma m a todos
los valores.
Proponer una implementación donde todas las operaciones sean O(1). Justificar
el orden de las operaciones.

*/
import "errors"

// SuperDiccionario implementa el TDA pedido cumpliendo la restricción de O(1)
type SuperDiccionario struct {
	hash       map[string]int // Representa el TDA Diccionario original
	sumaGlobal int            // Nuestra "pizarra"
}

// CrearSuperDiccionario inicializa la estructura
func CrearSuperDiccionario() *SuperDiccionario {
	return &SuperDiccionario{
		hash:       make(map[string]int),
		sumaGlobal: 0,
	}
}

// Insertar: inserta en el diccionario la clave x con el valor y
func (d *SuperDiccionario) Insertar(x string, y int) {
	// Truco: compensamos la suma global actual para que al Obtener() no se altere el valor insertado
	d.hash[x] = y - d.sumaGlobal
}

// Obtener: devuelve el valor de x en el diccionario
func (d *SuperDiccionario) Obtener(x string) (int, error) {
	valorAlmacenado, existe := d.hash[x]
	if !existe {
		return 0, errors.New("la clave no existe en el diccionario")
	}
	// Reconstruimos el valor real sumándole la pizarra global
	return valorAlmacenado + d.sumaGlobal, nil
}

// Borrar: borra la entrada de x
func (d *SuperDiccionario) Borrar(x string) {
	delete(d.hash, x)
}

// Add: le suma n al contenido de x
func (d *SuperDiccionario) Add(x string, n int) error {
	_, existe := d.hash[x]
	if !existe {
		return errors.New("la clave no existe en el diccionario")
	}
	// Sumamos n directamente al valor almacenado.
	// Al llamar a Obtener(), la matemática (valorAlmacenado + n) + sumaGlobal seguirá siendo correcta.
	d.hash[x] += n
	return nil
}

// AddAll: le suma m a todos los valores
func (d *SuperDiccionario) AddAll(m int) {
	// En lugar de iterar, actualizamos la variable global
	d.sumaGlobal += m
}

/*
Justificación del Orden (Complejidad)

AddAll(m) es O(1): En lugar de iterar por las N claves del diccionario (lo cual costaría $O(N)$), simplemente se realiza una operación aritmética de suma sobre una variable entera (sumaGlobal). Esta operación de asignación cuesta O(1).

Insertar(x, y) es O(1): Realiza una resta aritmética entre enteros (O(1)) y delega la inserción a la tabla de hash interna. Por definición, la primitiva de guardar en un Hash es O(1) (tiempo promedio).

Obtener(x) es O(1): Busca el valor en la tabla de hash (O(1)) y realiza una suma aritmética con la variable sumaGlobal (O(1)).

Borrar(x) es O(1): Delega directamente la eliminación a la tabla de hash interna, que elimina en tiempo constante O(1).

Add(x, n) es O(1): Accede a la clave x en la tabla de hash (O(1)), realiza una suma aritmética (O(1)) y actualiza el valor en el mismo espacio de memoria del hash (O(1)).
*/
