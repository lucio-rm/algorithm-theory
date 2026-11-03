package clinica

import (
	"tdas/cola"
	"tdas/cola_prioridad"
)

type Especialidad struct {
	nombre    string
	urgentes  cola.Cola[*Paciente]
	regulares cola_prioridad.ColaPrioridad[Turno]
	enEspera  int
}

// CrearEspecialidad inicializa la cola en O(1) y el heap en O(logN)
func CrearEspecialidad(nombre string) *Especialidad {
	return &Especialidad{
		nombre:    nombre,
		urgentes:  cola.CrearColaEnlazada[*Paciente](),
		regulares: cola_prioridad.CrearHeap[Turno](cmpTurnos),
		enEspera:  0,
	}
}

func (especialidad *Especialidad) Nombre() string {
	return especialidad.nombre
}

func (especialidad *Especialidad) EnEspera() int {
	return especialidad.enEspera
}

// EncolarPaciente asume la responsabilidad de derivar al paciente a la fila correcta
func (especialidad *Especialidad) EncolarPaciente(paciente *Paciente, urgencia string, idLlegada int) {
	if urgencia == "URGENTE" {
		especialidad.urgentes.Encolar(paciente)
	} else {
		especialidad.regulares.Encolar(CrearTurno(paciente, idLlegada))
	}
	especialidad.enEspera++
}

// DesencolarSiguiente maneja la prioridad de las colas internamente
func (especialidad *Especialidad) DesencolarSiguiente() *Paciente {
	if especialidad.enEspera == 0 {
		return nil
	}
	especialidad.enEspera--

	if !especialidad.urgentes.EstaVacia() {
		return especialidad.urgentes.Desencolar()
	}

	turnoExtraido := especialidad.regulares.Desencolar()
	return turnoExtraido.Paciente()
}
