"""

--------------------------------------------------------------------------------
[BT - EJERCICIO 1] Set Cover Minimo (Conformacion de Grupos)
--------------------------------------------------------------------------------
Dado un conjunto universo U de m elementos y una lista de n subconjuntos
S = [S_1, S_2, ..., S_n] (donde cada S_i es un subconjunto de U), implementar
un algoritmo por backtracking que obtenga la menor cantidad posible de
subconjuntos cuya union cubra por completo a U (devolviendo los subconjuntos
elegidos, o None si no existe cobertura posible).

Ejemplo: Con U = {A, B, C, D, E} y S = [{A, B, C}, {A, B}, {C, D}, {D, E},
{B, E}], una solucion optima usa 2 subconjuntos: {A, B, C} y {D, E}.

"""

"""
planteo:


"""

def min_set_cover(U, S):
    if not U or not S:
        return []

    solucion = _bt(U, S, 0, set(), set(), set())
    return list(solucion)

def _bt(U, S, indice, visitados, sol_parcial, sol_optima):
    # caso base
    if indice == len(S):
        # significa que ya recorri todos los posibles conjuntos
        cant_parcial = _contar(sol_parcial)
        cant_optima = _contar(sol_optima)
        if cant_parcial > cant_optima:
            return sol_parcial[:] # devuelvo una foto. porque puede seguir mejorando esta misma.
        else:
            return sol_optima
    else:
        # poda de optimalidad: si ni metiendo todos los que quedan no llego al optimo, devuelvo ese mismo.
        visitados_a = set()
        cant_parcial = 0
        for subc in sol_parcial:
            for elem in subc:
                if elem not in visitados_a:
                    visitados_a.add(elem)
                    cant_parcial+=1
        cuantos_quedan = 0
        indice_b = indice
        while indice_b < len(S):
            conjunto = S[indice_b]
            for elem in conjunto:
                if elem not in visitados_a:
                    cuantos_quedan += 1
            indice_b += 1
        
        cant_optima = _contar(sol_optima)

        if cant_parcial + cuantos_quedan <= cant_optima:
            return sol_optima

    # tendría 2 ramas: agrego el elemento o no.
    conjunto = S[indice]
    cont_z = 0
    for elem in conjunto:
        if elem in visitados:
            cont_z +=1
        else:
            visitados.add(elem)
    if cont_z == len(conjunto):
        # significa que NO AFECTA EN NADA meter a este conjunto, que ya estan todos los elementos visitados.
        return _bt(U, S, indice+1, visitados, sol_parcial, sol_optima)

    sol_optima = _bt(U, S, indice+1, visitados, sol_parcial.add(conjunto), sol_optima)

    # y ahora hago backtracking, deshago todo loq ue hice hasta ahora.
    for elem in conjunto:
        visitados.remove(elem)
    sol_optima = _bt(U, S, indice+1, visitados, sol_parcial.remove(conjunto), sol_optima)

    return sol_optima




def _contar(conjunto):
    contador = 0
    visitados = set()
    for subc in conjunto:
        for elem in subc:
            if elem not in visitados:
                visitados.add(elem)
                contador += 1
    return contador



# ahora que me di cuenta, las sol_parciales y optimas son conjuntos, nunca tuve que haber hecho un visitados_a, y eso. 



# CORRECCION:

"""
Ej. 1 (Set Cover): Es calcado al Molde 3 (cubiertos = {e: 0 for e in U}), usando una list para sol_parcial (porque guardás conjuntos S[indice]), sol_optima = None y sumando +1/-1 a los elementos de S[indice].
"""