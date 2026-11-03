package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
	"tp2/clinica"
)

/*
procesarComando parsea la linea que entra y la "enruta" a los metodos de la clinica
devuelve error solo si el formato de la entrada es cualquier cosa
*/
func procesarComando(sistemaClinica *clinica.Clinica, linea string) error {
	partes := strings.Split(linea, ":")
	if len(partes) != 2 {
		return ErrorFormato{Linea: linea}
	}

	comando := partes[0]
	parametrosStr := partes[1]

	switch comando {
	case "PEDIR_TURNO":
		parametros := strings.Split(parametrosStr, ",")
		if len(parametros) != 3 {
			return ErrorParametrosInvalidos{Comando: comando}
		}

		nombrePac := parametros[0]
		nombreEsp := parametros[1]
		urgencia := parametros[2]

		errPac := !sistemaClinica.ExistePaciente(nombrePac)
		errEsp := !sistemaClinica.ExisteEspecialidad(nombreEsp)
		errUrg := urgencia != "URGENTE" && urgencia != "REGULAR"

		if errPac {
			fmt.Printf(ENOENT_PACIENTE, nombrePac)
		}
		if errEsp {
			fmt.Printf(ENOENT_ESPECIALIDAD, nombreEsp)
		}
		if errUrg {
			fmt.Printf(ENOENT_URGENCIA, urgencia)
		}

		if errPac || errEsp || errUrg {
			return nil
		}

		espera := sistemaClinica.PedirTurno(nombrePac, nombreEsp, urgencia)
		fmt.Printf(PACIENTE_ENCOLADO, nombrePac)
		fmt.Printf(CANT_PACIENTES_ENCOLADOS, espera, nombreEsp)

	case "ATENDER_SIGUIENTE":
		parametros := strings.Split(parametrosStr, ",")
		if len(parametros) != 1 || parametros[0] == "" {
			return ErrorParametrosInvalidos{Comando: comando}
		}
		nombreDoc := parametros[0]

		if !sistemaClinica.ExisteDoctor(nombreDoc) {
			fmt.Printf(ENOENT_DOCTOR, nombreDoc)
			return nil
		}

		nombrePac, nombreEsp, espera, exito := sistemaClinica.AtenderSiguiente(nombreDoc)

		if !exito {
			fmt.Printf(SIN_PACIENTES)
			return nil
		}

		fmt.Printf(PACIENTE_ATENDIDO, nombrePac)
		fmt.Printf(CANT_PACIENTES_ENCOLADOS, espera, nombreEsp)

	case "INFORME":
		parametros := strings.Split(parametrosStr, ",")
		// si o si 2 parametros (tiene que haber exactamente 1 coma)
		if len(parametros) != 2 {
			return ErrorParametrosInvalidos{Comando: comando}
		}

		inicio := parametros[0]
		fin := parametros[1]

		doctoresFiltrados := sistemaClinica.InformeDoctores(inicio, fin)
		fmt.Printf(DOCTORES_SISTEMA, len(doctoresFiltrados))
		for i, doc := range doctoresFiltrados {
			fmt.Printf(INFORME_DOCTOR, i+1, doc.Nombre, doc.Especialidad, doc.Atendidos)
		}

	default:
		return ErrorComandoIncorrecto{Comando: comando}
	}

	return nil
}

func main() {
	if len(os.Args) != 3 { // aca abortamos si falta un parametro en el comienzo
		fmt.Printf(ENOENT_CANT_PARAMS)
		os.Exit(1)
	}

	sistemaClinica := clinica.CrearClinica()

	if errorDoctores := CargarDoctores(os.Args[1], sistemaClinica); errorDoctores != nil {
		os.Exit(1)
	}

	if errorPacientes := CargarPacientes(os.Args[2], sistemaClinica); errorPacientes != nil {
		os.Exit(1)
	}

	//proceso comando a comando
	scanner := bufio.NewScanner(os.Stdin)
	for scanner.Scan() {
		linea := scanner.Text()
		if linea == "" {
			continue
		}
		if err := procesarComando(sistemaClinica, linea); err != nil {
			fmt.Print(err.Error())
		}
	}
}
