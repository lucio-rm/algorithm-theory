package literalmenteP1R1

/*
Enunciado Ejercicio1:
Se quiere implementar un nuevo TDA Pila de Prioridad que maneje 2 tipos de prioridades para sus elementos ("prioritario" y "no prioritario").
Las primitivas deben ser: EstaVacia, VerTope, Desapilar, ApilarPrioritario y ApilarNoPrioritario.
Al Desapilar, si hay algún elemento prioritario, este debe salir siempre antes que un elemento no prioritario (y VerTope debe mostrar el siguiente a ser desapilado dado el estado actual). Dentro de la misma prioridad, los elementos deben cumpllir con la propiedad LIFO. Implementar este TDA (incluyendo estructura interna) de tal forma que todas las primitivas funcionen en tiempo constante.
*/
type nodoPila[T any] struct {
	dato      T
	siguiente *nodoPila[T]
}

type pilaClasica[T any] struct {
	tope *nodoPila[T]
}

func (p *pilaClasica[T]) estaVacia() bool { return p.tope == nil }
func (p *pilaClasica[T]) apilar(elem T) {
	p.tope = &nodoPila[T]{dato: elem, siguiente: p.tope}
}
func (p *pilaClasica[T]) verTope() T { return p.tope.dato }
func (p *pilaClasica[T]) desapilar() T {
	aux := p.tope.dato
	p.tope = p.tope.siguiente
	return aux
}

// =========================================================================
//
//	ESTRUCTURA DEL NUEVO TDA SOLICITADO
//
// =========================================================================
type PilaPrioridad[T any] struct {
	prioritarios pilaClasica[T]
	comunes      pilaClasica[T]
}

func CrearPilaPrioridad[T any]() *PilaPrioridad[T] {
	return &PilaPrioridad[T]{}
}

func (p *PilaPrioridad[T]) EstaVacia() bool {
	return p.prioritarios.estaVacia() && p.comunes.estaVacia()
}

func (p *PilaPrioridad[T]) ApilarPrioritario(elem T) {
	p.prioritarios.apilar(elem)
}

func (p *PilaPrioridad[T]) ApilarNoPrioritario(elem T) {
	p.comunes.apilar(elem)
}

func (p *PilaPrioridad[T]) VerTope() T {
	if p.EstaVacia() {
		panic("La pila esta vacia")
	}
	// Si hay elementos prioritarios, el tope legítimo es el de ellos
	if !p.prioritarios.estaVacia() {
		return p.prioritarios.verTope()
	}
	return p.comunes.verTope()
}

func (p *PilaPrioridad[T]) Desapilar() T {
	if p.EstaVacia() {
		panic("La pila esta vacia")
	}
	// Priorizamos vaciar la pila de prioritarios primero
	if !p.prioritarios.estaVacia() {
		return p.prioritarios.desapilar()
	}
	return p.comunes.desapilar()
}

/*
===============================================================================
                       JUSTIFICACIÓN DE LA COMPLEJIDAD TEMPORAL
===============================================================================
- Todas las primitivas ('EstaVacia', 'ApilarPrioritario', 'ApilarNoPrioritario',
  'VerTope' y 'Desapilar') funcionan en tiempo constante estrictamente O(1).
- Esto es posible debido a que las operaciones se delegan de manera directa a
  dos estructuras internas de Pilas Enlazadas clásicas. Insertar o remover en la
  cabeza de una lista enlazada (pila.tope) no requiere recorridos lineales; solo
  reasignación de punteros O(1). La lógica de desvío ('if !p.prioritarios.estaVacia()')
  consiste en evaluaciones condicionales booleanas simples de costo O(1).
*/
