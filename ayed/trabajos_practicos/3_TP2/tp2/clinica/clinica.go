package clinica

import (
	"strings"
	"tdas/diccionario"
)

// creo un TDAClinica que maneja los tres diccionarios principales
type Clinica struct {
	pacientes      diccionario.Diccionario[string, *Paciente]
	doctores       diccionario.DiccionarioOrdenado[string, *Doctor]
	especialidades diccionario.Diccionario[string, *Especialidad]
	turnosPedidos  int
}

func CrearClinica() *Clinica {
	return &Clinica{
		pacientes:      diccionario.CrearHash[string, *Paciente](),
		doctores:       diccionario.CrearABB[string, *Doctor](strings.Compare),
		especialidades: diccionario.CrearHash[string, *Especialidad](),
		turnosPedidos:  0,
	}
}

// la primitiva AgregarEspecialidad inicializa de forma aislada la especialidad en O(1)
func (clinicaGeneral *Clinica) AgregarEspecialidad(nombre string) {
	if !clinicaGeneral.especialidades.Pertenece(nombre) {
		clinicaGeneral.especialidades.Guardar(nombre, CrearEspecialidad(nombre))
	}
}

func (clinicaGeneral *Clinica) ObtenerOCrearEspecialidad(nombre string) *Especialidad {
	if !clinicaGeneral.especialidades.Pertenece(nombre) {
		clinicaGeneral.especialidades.Guardar(nombre, CrearEspecialidad(nombre))
	}
	return clinicaGeneral.especialidades.Obtener(nombre)
}

func (clinicaGeneral *Clinica) AgregarPaciente(nombre string, anio int) {
	clinicaGeneral.pacientes.Guardar(nombre, CrearPaciente(nombre, anio))
}

func (clinicaGeneral *Clinica) AgregarDoctor(nombre, nombreEspecialidad string) {
	especialidad := clinicaGeneral.ObtenerOCrearEspecialidad(nombreEspecialidad)
	clinicaGeneral.doctores.Guardar(nombre, CrearDoctor(nombre, especialidad))
}

func (clinicaGeneral *Clinica) ExistePaciente(nombre string) bool {
	return clinicaGeneral.pacientes.Pertenece(nombre)
}

func (clinicaGeneral *Clinica) ExisteEspecialidad(nombre string) bool {
	return clinicaGeneral.especialidades.Pertenece(nombre)
}

func (clinicaGeneral *Clinica) ExisteDoctor(nombre string) bool {
	return clinicaGeneral.doctores.Pertenece(nombre)
}

func (clinicaGeneral *Clinica) PedirTurno(nombrePaciente, nombreEspecialidad, urgencia string) int {
	paciente := clinicaGeneral.pacientes.Obtener(nombrePaciente)
	especialidad := clinicaGeneral.especialidades.Obtener(nombreEspecialidad)

	clinicaGeneral.turnosPedidos++
	especialidad.EncolarPaciente(paciente, urgencia, clinicaGeneral.turnosPedidos)

	return especialidad.EnEspera()
}

func (clinicaGeneral *Clinica) AtenderSiguiente(nombreDoctor string) (string, string, int, bool) {
	doctor := clinicaGeneral.doctores.Obtener(nombreDoctor)

	pacienteAtendido, esperaRestante, exito := doctor.AtenderSiguientePaciente()
	if !exito {
		return "", "", 0, false
	}

	return pacienteAtendido.Nombre(), doctor.EspecialidadNombre(), esperaRestante, true
}

// InfoDoctor encapsula los datos a devolver para mantener el TDADoctor fuera de la vision de Barbara
type InfoDoctor struct {
	Nombre       string
	Especialidad string
	Atendidos    int
}

func (clinicaGeneral *Clinica) InformeDoctores(inicio, fin string) []InfoDoctor {
	var ptrInicio, ptrFin *string
	if inicio != "" {
		ptrInicio = &inicio
	}
	if fin != "" {
		ptrFin = &fin
	}

	iterador := clinicaGeneral.doctores.IteradorRango(ptrInicio, ptrFin)
	var resultado []InfoDoctor

	for iterador.HayAlgoMas() {
		_, doctorActual := iterador.VerActual()
		resultado = append(resultado, InfoDoctor{
			Nombre:       doctorActual.Nombre(),
			Especialidad: doctorActual.EspecialidadNombre(),
			Atendidos:    doctorActual.Atendidos(),
		})
		iterador.Avanzar()
	}
	return resultado
}
