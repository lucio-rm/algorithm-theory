package u2_test

import (
	"testing"
	"u2"

	"github.com/stretchr/testify/require"
)

func TestFuncionCeros(t *testing.T) {

	arr1 := []int{1, 1, 0, 0, 0} // 2
	arr2 := []int{0, 0, 0, 0, 0} // 0
	arr3 := []int{1, 1, 1, 1, 1} // -1

	require.Equal(t, 2, u2.DondeEsta0(arr1, 0, 4), "Tiene que ser 2 la rta, pifiaste")
	require.Equal(t, 0, u2.DondeEsta0(arr2, 0, 4), "Tiene que ser 2 la rta, pifiaste")
	require.Equal(t, -1, u2.DondeEsta0(arr3, 0, 4), "Tiene que ser 2 la rta, pifiaste")

}
