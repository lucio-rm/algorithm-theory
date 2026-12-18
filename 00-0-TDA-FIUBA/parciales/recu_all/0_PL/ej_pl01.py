"""
--------------------------------------------------------------------------------
[PL - EJERCICIO 1] Coloreo con Conflictos Minimos (K-Coloreo Relajado)
--------------------------------------------------------------------------------
Dado un grafo no dirigido G = (V, E) y un entero positivo C (constante), se
desea pintar cada vertice del grafo con exactamente uno de los C colores
disponibles.

Como no siempre es posible lograr un coloreo propio con C colores, se permite
que existan aristas "en conflicto" (es decir, aristas cuyos dos extremos queden
pintados del mismo color). Sin embargo, queremos que la cantidad total de
aristas en conflicto sea la minima posible.

Implementar un modelo de programacion lineal que resuelva este problema.
Indicar la cantidad de inecuaciones definidas en el modelo en funcion de |V|,
|E| y C.

Ejemplo: Si G es un triangulo (K3) y C = 2, no existe un 2-coloreo propio, pero
el optimo tiene exactamente 1 arista en conflicto (por ejemplo, dos vertices de
color 1 y uno de color 2).


"""
"""
planteo:

1. Datos y Constantes:

- grafo G = (V, E)
- constante entera positiva C

2. Variables:

- X_{v}{c} = variable binaria entera ∈ {0, 1}, v ∈ V, c ∈ C
la cual va a valer 1 si el vertice v lo pude colorear con el color c, 0 en caso contrario.

- Y_{u}{v} = variable binaria entera ∈ {0, 1}, ∀ (u, v) ∈ E
Vale 1 si la arista (u, v) está en conflicto (ambos extremos tienen el mismo color), 0 si no.


3. Funcion Objetivo:

min ( ∑ Y_{u}{v} )
    (u,v)∈ E
El objetivo va a ser minimizar la cantidad total de aristas en conflicto.


4. Restricciones:
. Cada vertices se pueed pinter con exactamente 1 color
        C
∀v∈V:   ∑ X_{v}{c} = 1
       c=1
. Si dos vertices adyacentes reciben el mismo color c, la arista queda marcada en conflicto
∀(u, v) ∈ E, ∀c∈{1..C}:     X_{u}{c} + X_{v}{c} - 1 ≤ Y_{u}{v}


total de inecuaciones = |V| ecuaciones + |E|.C inecuaciones = 2|V| + |E|.C inecuaciones.
"""
