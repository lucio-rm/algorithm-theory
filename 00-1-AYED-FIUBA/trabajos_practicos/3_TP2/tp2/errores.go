package main

import "fmt"

type ErrorComandoIncorrecto struct {
	Comando string
}

func (errorCmd ErrorComandoIncorrecto) Error() string {
	return fmt.Sprintf(ENOENT_CMD, errorCmd.Comando)
}

type ErrorParametrosInvalidos struct {
	Comando string
}

func (errorCmd ErrorParametrosInvalidos) Error() string {
	return fmt.Sprintf(ENOENT_PARAMS, errorCmd.Comando)
}

type ErrorFormato struct {
	Linea string
}

func (errorCmd ErrorFormato) Error() string {
	return fmt.Sprintf(ENOENT_FORMATO, errorCmd.Linea)
}
