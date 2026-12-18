"""

--------------------------------------------------------------------------------
[BT - EJERCICIO 2] Hitting Set Minimo
--------------------------------------------------------------------------------
Dado un conjunto universo U de n elementos y una lista de m subconjuntos no
vacios B = [B_1, B_2, ..., B_m] (cada B_j incluido en U), un Hitting Set es un
subconjunto H de U tal que H contiene al menos un elemento de cada B_j (es
decir, la interseccion de H con B_j es no vacia para todo j).

Implementar un algoritmo por backtracking que obtenga un Hitting Set de tamanio
minimo.

Ejemplo: Con U = {1, 2, 3, 4, 5} y B = [{1, 2}, {2, 3}, {3, 4}, {1, 4, 5}], el
optimo tiene tamanio 2 (por ejemplo, {1, 3} o {2, 4}).
"""

"""
planteo:


"""
def min_hitting_set(U, B):
    if not U or not B:
        return []

    solucion = _bt(U, B, 0, set(), set(), set())
    return list(solucion)

def _bt(U, B, indice, visitados, sol_parcial, sol_optima):
    # poda optimalidad
    # si con los elementos que quedan por visitar + los que ya tengo guardados, no obtengo mayor que la cantidad de la optima, retorno
    if indice == len(B):
        cubre_parcial = len(sol_parcial)
        cubre_optimo = len(sol_optima)
        if cubre_parcial <= cubre_optimo:
            return sol_optima
        else:
            return sol_parcial[:] # copio la sol_parcial, devuelvo esa copia. porque puede ir mejorando en una branch del futuro.
        
    else:    
        cubre_parcial = len(sol_parcial)
        cuantos_quedan = 0
        for elem in U:
            if elem not in sol_parcial:
                cuantos_quedan += 1
        cubre_optimo = len(sol_optima)

        if cubre_parcial + cuantos_quedan <= cubre_optimo:
            return sol_optima # inmejorable en esta branch.

    conjunto = B[indice]
    # si o si tengo que elegir uno del conjunto. ahora, cuál elijo tiene que ser las posibles ramas a partir de eso.
    for elem in conjunto:
        sol_optima = _bt(U, B, indice+1, visitados.add(elem), sol_parcial.add(elem), sol_optima)
        # backtracking
        visitados.delete(elem)
        sol_parcial.delete(elem)
    
    return sol_optima




# CORRECCION:


"""
Ej. 2 (Hitting Set): Mismo molde MIN (sol_optima = None, poda len(sol_parcial) >= len(sol_optima)). En indice, primero chequeás if any(e in sol_parcial for e in B[indice]): return _bt(..., indice + 1, ...) (si ya está hitteado, pasás directo sin tocar nada); recién si no está hitteado hacés for elem in B[indice]: con add $\to$ recursión $\to$ remove (ahí sabés 100% que elem no estaba antes, así que remove jamás borra un hit anterior).
"""