package clinica

// Doctor modela al profesional y ahora tiene una referencia real a su especialidad
type Doctor struct {
	nombre       string
	especialidad *Especialidad
	atendidos    int
}

func CrearDoctor(nombre string, especialidad *Especialidad) *Doctor {
	return &Doctor{
		nombre:       nombre,
		especialidad: especialidad,
		atendidos:    0,
	}
}

func (doctor *Doctor) Nombre() string {
	return doctor.nombre
}

func (doctor *Doctor) EspecialidadNombre() string {
	return doctor.especialidad.Nombre()
}

func (doctor *Doctor) Atendidos() int {
	return doctor.atendidos
}

// AtenderSiguientePaciente delega la accion al propio doctor para que interactue con la especialidad
func (doctor *Doctor) AtenderSiguientePaciente() (*Paciente, int, bool) {
	if doctor.especialidad.EnEspera() == 0 {
		return nil, 0, false
	}

	pacienteAtendido := doctor.especialidad.DesencolarSiguiente()
	doctor.atendidos++

	return pacienteAtendido, doctor.especialidad.EnEspera(), true
}
