package clinica

// paciente representa a un individuo
// exporto como TDA
type Paciente struct {
	nombre          string
	anioInscripcion int
}

func CrearPaciente(nombre string, anio int) *Paciente {
	return &Paciente{
		nombre:          nombre,
		anioInscripcion: anio,
	}
}

// Nombre y Anio son los metodos de consulta para exponer la info
func (paciente *Paciente) Nombre() string {
	return paciente.nombre
}

func (paciente *Paciente) Anio() int {
	return paciente.anioInscripcion
}

// CompararAntiguedad le da comportamiento al TDAPaciente, devuelve valor positivo si el paciente actual tiene mas prioridad (seria mas antiguo), negativo si es mas nuevo, o 0 si entraron el mismo año
func (paciente *Paciente) CompararAntiguedad(otroPaciente *Paciente) int {
	return otroPaciente.anioInscripcion - paciente.anioInscripcion
}
