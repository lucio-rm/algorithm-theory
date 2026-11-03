package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
	"tp2/clinica"
)

// CargarDoctores procesa el CSV y "delega" la creacion en la clinica
func CargarDoctores(ruta string, sistemaClinica *clinica.Clinica) error {
	archivo, errApertura := os.Open(ruta)
	if errApertura != nil {
		fmt.Printf(ENOENT_ARCHIVO, ruta)
		return errApertura
	}
	defer archivo.Close()

	scanner := bufio.NewScanner(archivo)
	for scanner.Scan() {
		linea := scanner.Text()
		partes := strings.Split(linea, ",")

		if len(partes) == 2 {
			sistemaClinica.AgregarDoctor(partes[0], partes[1])
		}
	}
	return scanner.Err()
}

// CargarPacientes abre el CSV, parsea el año de inscripcion y los guarda en el Hash
func CargarPacientes(ruta string, sistemaClinica *clinica.Clinica) error {
	archivo, errApertura := os.Open(ruta)
	if errApertura != nil {
		fmt.Printf(ENOENT_ARCHIVO, ruta)
		return errApertura
	}
	defer archivo.Close()

	scanner := bufio.NewScanner(archivo)
	for scanner.Scan() {
		linea := scanner.Text()
		partes := strings.Split(linea, ",")

		if len(partes) == 2 {
			//paso el año a enterio, y si falta es que el dato fue cualquier cosa ( y el sistema aborta)
			anio, errConversion := strconv.Atoi(partes[1])
			if errConversion != nil {
				fmt.Printf(ENOENT_ANIO, partes[1])
				return errConversion
			}
			sistemaClinica.AgregarPaciente(partes[0], anio)
		}
	}

	return scanner.Err()
}
