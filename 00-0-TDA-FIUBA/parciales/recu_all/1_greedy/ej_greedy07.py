"""
--------------------------------------------------------------------------------
[GREEDY T2 - EJERCICIO 7] Vigilancia de Tuneles sin Ciclos (Vertex Cover en Arbol)
--------------------------------------------------------------------------------
Una mina subterranea esta modelada como un grafo no dirigido que es un arbol
T = (V, E), donde los vertices son intersecciones y las aristas son tuneles.
Se desea instalar la menor cantidad posible de camaras de seguridad en las
intersecciones (vertices) de tal forma que todos los tuneles (aristas) queden
vigilados (un tunel queda vigilado si al menos uno de sus dos extremos tiene
una camara).

Implementar un algoritmo greedy que obtenga el conjunto minimo de intersecciones
donde colocar camaras en tiempo O(V).

Indicar y justificar la complejidad del algoritmo (el analisis debe estar
completo en funcion de V). Justificar por que es un algoritmo Greedy. ¿El
algoritmo da siempre la solucion optima? Justificar.

Ejemplo: Si T es un camino A - B - C - D, el optimo tiene 2 camaras (por ej.
en B y C, o en B y D). Si T es una estrella con centro R y 5 hojas, el optimo
es 1 camara en R.

"""

"""
planteo:

- arbol T = (V, E)
    . los vertices son intersecciones
    . aristas son tuneles
~ instalar la menor cantidad posible de camaras de seguridad en las intersecciones tal que todos los tuneles queden vigilados
    . uno tunel queda vigilado si al menos uno de sus dos extremos tiene una camara
~ implementar algoritmo greedy que obtenga el conjunto minimo de intersecciones donde colocar camaras en tiempo O(V).

--------------

despues de varias ideas,

llegue a una conclusion, todavia no formalizada.
Cada hoja del arbol tiene que estar cubierta si o si, y la manera de que eso pase es que ponga una camara en su adyacente.
pero despues de poner una camara en su adyacente, cubro a los adyacentes de ese mismo y a la hoja.
asi con cada hoja (siempre y cuando no este cubierta).

Ahora, que hago despues de eso? para que no me garche la complejidad?
si recalculo de vuelta las hojas, se me va todo al pingo.
por cada vertice, no me puedo fijar en sus adyacentes porque rompo la complejidad.

ahora, por cada vertice, empezando desde una hoja, 
.....




importante:
sé que a lo sumo, cada vértice va a tener 4 adyacentes.
es una cantidad constante conocida, por lo cual hacer un BFS o DFS o fijarme los adyacentes en un vertice no afecta nada (O(V + 4))


Entonces, la idea va a ser:

- me fijo quienes son las hojas (grado = 1)
- encolo a las hojas

- hago un BFS, con la cola de las  hojas.
    - pongo una camara en el primer adyacente que vea.
        - le resto 1 de grado (porque no tienen que cubrir mas esos tuneles) a los adyacentes de ese mismo
        + marco como visitados a los 4 adyacentes (+ hoja) que tenga.
        - encolo a cualquier adyacente que tenga grado 1.
.

"""

from collections import deque
def vigilancia_tuneles(arbol):
    if not arbol:
        return []
    
    cubiertos = set()
    CAMARAS = []
    
    hojas = deque()
    grados = {}
    for v in arbol.obtener_vertices():
        grados[v] = len(arbol.adyacentes(v))
        if grados[v] == 1:
            hojas.append(v)
        if grados[v] == 0:
            CAMARAS.append(v) # si o si tengo que poner una camara ahi, porque esta abstraida del arbol.

    while hojas:
        hoja = hojas.popleft()
        
        for vecino in arbol.adyacentes(hoja):
            if vecino in cubiertos:
                continue
            else:
                CAMARAS.append(vecino)
                for ady in arbol.adyacentes(vecino):
                    cubiertos.add(ady) # y aca va a incluir a la hoja
                    grados[ady] -= 1
                    if grados[ady] == 1:
                        hojas.append(ady)
                cubiertos.append(vecino)

    return CAMARAS


"""
Justificacion de la Complejidad y la Optimalidad:

Complejidad temporal:
. recorro todos los vertices del arbol para obtener los grados => O(V)
. por cada hoja temporal que desencolo, reviso a lo sumo 4 adyacentes, y del primer adyacente recorro sus 4 adyacentes. => O(V + 4 + 4) = O(V)
    . en el peor de los casos, porque tengo que fijarme las hojas cubiertas por las dudas que tenga algun adyacente no cubierto, voy a terminar haciendo O(3/2 V) recorridos (en el peor de los casos).
Complejidad temporal final: O(V)


Complejidad espacial: O(V).
hojas: a lo sumo va a tener O(V), cubiertos también. grados tambien. camaras tambien. O(4V) = O(V).



Optimalidad:
Por método absurdo:
si existe una solución S* con menos CAMARAS puestas que mi solución S, eso significa que en un momento que pude cubrir 5 intersecciones (peor caso: vertice + 4 adyacentes) elegí cubrir menos, y me quedó un vértice libre. Eso sería absurdo, ya que por cada vértice que elijo poner la cámara, de manera avariciosa trato de cubrir todos los posibles. y como empiezo desde los adyacentes de las hojas', siempre se cubren todas las intersecciones posibles.

hojas' = hojas literal del arbol original + las hojas que terminan siendo cuando bajo el grado.



¿ Por qué es Greedy ?

Porque en el estado actual (hoja en la que estoy parado / desencolado), me fijo en mi óptimo local que es ir a mi primer adyacente y aplico mi Regla Greedy: de manera avariciosa, elijo poner la camara en el primer adyacente no cubierto que vea a partir de mi hoja. Y en la sucesión de óptimos locales, logro mi óptimo global (que es, poner la menor cantidad de cámaras posibles).


"""

"""
CORRECCIONES:
 Tres correcciones clave sobre el tuyo: 
 (1) un árbol NO tiene máximo 4 adyacentes (puede ser una estrella de grado $V-1$), pero igual es $O(V)$ porque la suma de grados en un árbol es $2\vert{}E\vert{} = 2(V-1)$; 
 (2) un nodo aislado (grado == 0) no tiene aristas que vigilar, así que no lleva cámara; 
 (3) no marques como cubiertos a los vecinos del padre (ady), porque esos vecinos todavía tienen otras aristas sin cubrir —solo marcá como eliminados a la hoja y a su padre (vecino), y bajá el grado de los vecinos del padre.   
"""
from collections import deque

def vigilancia_tuneles(arbol):
    grados = {v: len(arbol.adyacentes(v)) for v in arbol.obtener_vertices()}
    hojas = deque(v for v, g in grados.items() if g == 1)
    eliminados = set()
    camaras = []

    while hojas:
        hoja = hojas.popleft()
        if hoja in eliminados or grados[hoja] == 0:
            continue
        # Busco su unico vecino activo (su padre)
        padre = next(w for w in arbol.adyacentes(hoja) if w not in eliminados)
        camaras.append(padre)
        eliminados.add(padre)
        for ady in arbol.adyacentes(padre):
            if ady not in eliminados:
                grados[ady] -= 1
                if grados[ady] == 1:
                    hojas.append(ady)
                elif grados[ady] == 0:
                    eliminados.add(ady)
    return camaras