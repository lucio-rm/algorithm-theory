package u2_test

import (
	"testing"
	"u2"

	"github.com/stretchr/testify/require"
)

// testeo la funcion de calcular la raiz de un numero (y quedarse sin los decimales)
func TestRaizEnteros(t *testing.T) {
	n1 := 10
	n2 := 25
	n3 := 49

	require.Equal(t, 3, u2.ParteEnteraRaiz(n1), "tuvo que haber dado 3")
	require.Equal(t, 5, u2.ParteEnteraRaiz(n2), "tuvo que haber dado 3")
	require.Equal(t, 7, u2.ParteEnteraRaiz(n3), "tuvo que haber dado 3")

}
