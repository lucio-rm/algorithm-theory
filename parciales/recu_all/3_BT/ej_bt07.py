"""

--------------------------------------------------------------------------------
[BT - EJERCICIO 7] Balanceo de Carga en M Servidores (K-Partition Min-Max)
--------------------------------------------------------------------------------
Se tienen n tareas con duraciones positivas T = [t_1, t_2, ..., t_n] y m
servidores identicos (con m >= 2). Todas las tareas deben ser asignadas a
exactamente un servidor. La carga de un servidor es la suma de las duraciones
de las tareas asignadas a el.

Implementar un algoritmo por backtracking que obtenga una asignacion de las n
tareas a los m servidores de forma tal que se minimice la carga del servidor
mas cargado (min max).

Ejemplo: Con T = [7, 5, 4, 4, 3, 1] y m = 3 servidores, el optimo logra una
carga maxima de 8: servidor 1 = [7, 1], servidor 2 = [5, 3], servidor 3 = [4, 4].

"""

"""
planteo:


"""

def balanceo(tareas, m):
    if not tareas or m == 0:
        return []
    posibles = [0] * len(tareas)
    acumulado = [float('inf')] * m
    return _bt(tareas, m, 0, posibles, acumulado, posibles, acumulado)

def _bt(tareas, m, indice, sol_parcial, m_parcial, sol_optima, m_optima):
    maximo_p = max(m_parcial)
    maximo_o = max(m_optima)
    
    if maximo_p < maximo_o:
        sol_optima = sol_parcial[:] # si la suma de la maquina com mayor carga de s_p es menor a s_o, entonces s_p tiene mejor eleccion de tareas hasta el momento.
        m_optima = m_parcial
    
    quedan = tareas[indice:] 
    if maximo_p + (sum(quedan) // m) >= maximo_o:
        # si ni en el mejor de los casos irreales (fraccionarios), que pongo a todos los que quedan ponderadamente, no legan a mejorar al mejor optimo, chau branch
        return sol_optima

    if indice == len(tareas):
        if maximo_p < maximo_o:
            return sol_parcial[:]
        else:
            return sol_optima

    tarea = tareas[indice]
    # pongo la tarea en uno de los m servidores. voy a tener m ramas distintas
    i = 0
    while i < m:
        sol_parcial[i].append(tarea)
        m_parcial[i] += tarea

        sol_optima = _bt(tareas, m, indice+1, sol_parcial, m_parcial, sol_optima, m_optima)

        # backtracking
        sol_parcial[i].remove(tarea)
        m_parcial[i] -= tarea
        
        i+=1


    # si o si tuve que haberla puesto en una, asi que no existe una rama en la que no pongo una tarea.
    return sol_optima




# CORRECCION:

def balanceo(tareas, m):
    if not tareas or m == 0:
        return []
    tareas_ord = sorted(tareas, reverse=True)  # acelera encontrar buen optimo rapido
    sol_parcial = [[] for _ in range(m)]
    cargas = [0] * m
    sol_optima, _ = _bt_balanceo(tareas_ord, m, 0, sol_parcial, cargas, None, float('inf'))
    return sol_optima

def _bt_balanceo(tareas, m, indice, sol_parcial, cargas, sol_optima, carga_optima):
    # 1. Caso base: recien aca estan TODAS las tareas asignadas
    if indice == len(tareas):
        max_actual = max(cargas)
        if max_actual < carga_optima:
            return [s[:] for s in sol_parcial], max_actual
        return sol_optima, carga_optima

    tarea = tareas[indice]

    for i in range(m):
        # 2. Poda de optimalidad (MIN): si al sumar aca ya empato o supero el record, salteo
        if cargas[i] + tarea >= carga_optima:
            continue

        estaba_vacio = (cargas[i] == 0)
        sol_parcial[i].append(tarea)
        cargas[i] += tarea

        sol_optima, carga_optima = _bt_balanceo(
            tareas, m, indice + 1, sol_parcial, cargas, sol_optima, carga_optima
        )

        cargas[i] -= tarea
        sol_parcial[i].pop()

        # 3. Poda de simetria: dos servidores vacios son identicos, no pruebo otro vacio
        if estaba_vacio:
            break

    return sol_optima, carga_optima

