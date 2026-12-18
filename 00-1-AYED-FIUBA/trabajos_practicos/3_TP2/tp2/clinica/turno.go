package clinica

// turno asocia un paciente con un ID de llegada temporal para garantizar la estabilidad del Heap
type Turno struct {
	paciente *Paciente
	id       int
}

// CrearTurno instancia un turno para encolar
func CrearTurno(paciente *Paciente, id int) Turno {
	return Turno{
		paciente: paciente,
		id:       id,
	}
}

func (turno Turno) Paciente() *Paciente {
	return turno.paciente
}

// CompararPrioridad define el comportamiento base para el Heap
func (turno Turno) CompararPrioridad(otroTurno Turno) int {
	comparacionAntiguedad := turno.paciente.CompararAntiguedad(otroTurno.paciente)

	if comparacionAntiguedad != 0 {
		return comparacionAntiguedad
	}

	//desempate por orden de llegada (FIFO), el que tiene menor ID llego antes
	return otroTurno.id - turno.id
}

// cmpTurnos es la funcion de comparacion para el Heap
func cmpTurnos(turno1, turno2 Turno) int {
	return turno1.CompararPrioridad(turno2)
}
