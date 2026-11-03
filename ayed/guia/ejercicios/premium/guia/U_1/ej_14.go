package u1

/*
pag 4 - 1.14:
(⋆⋆⋆⋆⋆) Diseñar un TDA PilaConMáximo, que tenga las mismas primitivas de
la pila convencional, y además permita obtener el máximo de la pila. Todas
las primitivas deben funcionar en O(1). Explicar cómo implementarías el TDA
para que cumpla con todas las restricciones.
*/

import (
	"tdas/pila"
)

// PilaConMaximo envuelve dos pilas para mantener el máximo siempre a mano.
type PilaConMaximo[T any] struct {
	datos    pila.Pila[T]
	maximos  pila.Pila[T]
	comparar func(T, T) int // Devuelve >0 si el primero es mayor
}

// CrearPilaConMaximo recibe la función de comparación para manejar cualquier tipo T.
func CrearPilaConMaximo[T any](funcion_comparar func(T, T) int) *PilaConMaximo[T] {
	return &PilaConMaximo[T]{
		datos:    pila.CrearPilaDinamica[T](),
		maximos:  pila.CrearPilaDinamica[T](),
		comparar: funcion_comparar,
	}
}

func (p *PilaConMaximo[T]) EstaVacia() bool {
	return p.datos.EstaVacia()
}

func (p *PilaConMaximo[T]) VerTope() T {
	return p.datos.VerTope()
}

func (p *PilaConMaximo[T]) Apilar(elem T) {
	p.datos.Apilar(elem)

	// Si es el primer elemento o es mayor al máximo actual, lo apilamos en 'maximos'
	if p.maximos.EstaVacia() || p.comparar(elem, p.maximos.VerTope()) >= 0 {
		p.maximos.Apilar(elem)
	} else {
		// Si no es el nuevo máximo, repetimos el máximo anterior para mantener la misma altura
		p.maximos.Apilar(p.maximos.VerTope())
	}
}

func (p *PilaConMaximo[T]) Desapilar() T {
	p.maximos.Desapilar() // Mantenemos ambas pilas sincronizadas
	return p.datos.Desapilar()
}

func (p *PilaConMaximo[T]) ObtenerMaximo() T {
	if p.EstaVacia() {
		panic("La pila esta vacia")
	}
	// El máximo actual siempre está en el tope de la pila auxiliar
	return p.maximos.VerTope()
}
