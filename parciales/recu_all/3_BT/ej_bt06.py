"""

--------------------------------------------------------------------------------
[BT - EJERCICIO 6] La Mochila con K Bolsillos
--------------------------------------------------------------------------------
Se dispone de n elementos, donde cada elemento i tiene un peso positivo p_i y
un valor positivo v_i, y de una mochila con k compartimientos independientes,
donde cada compartimiento j tiene una capacidad maxima de peso W_j.

Cada elemento puede guardarse en a lo sumo un compartimiento (no se pueden
repetir ni fraccionar elementos, y no es obligatorio guardar todos), sin
superar la capacidad W_j de ningun compartimiento.

Implementar un algoritmo por backtracking que obtenga la asignacion de
elementos a cada compartimiento que maximice la suma total de valores
guardados.

Ejemplo: Con elementos [(p=4, v=10), (p=3, v=7), (p=3, v=6), (p=5, v=9)] y
k = 2 bolsillos de capacidades W = [5, 6], el optimo logra valor 23 guardando
el elemento de peso 4 en el bolsillo 1 y los dos de peso 3 en el bolsillo 2.

"""

"""
planteo:


"""


def knapsack_k(elementos, bolsillos):
    if not elementos or not bolsillos:
        return []
    posibles = [0] * len(bolsillos)
    solucion = _bt(elementos, bolsillos, 0, posibles, 0, 0, posibles, 0)
    return solucion

def _bt(elementos, bolsillos, indice, sol_parcial, suma_parcial, peso_usado, sol_optima, suma_optima):
    if suma_parcial > suma_optima:
        # si ya esta superando al optimo, saco foto.
        sol_optima = sol_parcial[:] # no retorno, porque puede seguir mejorando
        suma_optima = suma_parcial
    
    quedan = elementos[indice:]
    contador_a = sum(e[1] for e in quedan) # sumo el valor de todos los que quedan
    # me fijo , si en el mejor de los casos (que pueda meter a todos los elementos que quedan), voy a llegar a superar al optimo.
    if contador_a <= suma_optima:
        return sol_optima

    # caso base
    if indice == len(elementos):
        if suma_parcial > suma_optima:
            return sol_parcial[:]
        else:
            return sol_optima

    elemento = elementos[indice]
    peso, valor = elemento[0], elemento[1]
    # posibles ramas: k ramas. osea si el elemento puedo meterlo en 'x' bolsillo, tengo que ver si me convenia ponerlo en otro. o directamente ni ponerlo.
    i = 0
    while i < len(bolsillos):
        w = bolsillos[i]
        peso_parcial = peso_usado[i] # peso_usado, es que en el 'i' bolsillo, está ocupado ese peso
        if peso <= (w - peso_parcial) and peso <= w:
            # si puede entrar en el posible bolsillo
            sol_parcial[i].append(elemento)
            peso_usado[i].append(elemento)
            sol_optima = _bt(elementos, bolsillos, indice+1, sol_parcial, suma_parcial+valor, peso_usado, sol_optima, suma_optima )
            # backtracking
            sol_parcial[i].pop(elemento)
            peso_usado[i].pop(elemento)
        i+=1

    # otra rama: no poner ese elemento en ningun bolsillo
    sol_optima = _bt(elementos, bolsillos, indice, sol_parcial, suma_parcial, peso_usado, sol_optima, suma_optima )

    return sol_optima
