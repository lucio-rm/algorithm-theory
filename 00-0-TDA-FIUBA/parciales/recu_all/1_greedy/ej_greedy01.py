"""
--------------------------------------------------------------------------------
[GREEDY - EJERCICIO 1] Proyectos Freelance con Deadlines y Ganancias
--------------------------------------------------------------------------------
Un desarrollador independiente recibe una lista de n propuestas de proyectos.
Cada proyecto i tarda exactamente 1 dia completo en realizarse, tiene una fecha
limite entera d_i >= 1 (debe completarse a mas tardar al finalizar el dia d_i)
y otorga una ganancia g_i > 0.

El desarrollador solo puede trabajar en a lo sumo un proyecto por dia
(comenzando el dia 1) y puede elegir que proyectos aceptar y cuales rechazar.

Implementar un algoritmo greedy que devuelva el conjunto de proyectos que debe
aceptar el desarrollador para maximizar su ganancia total, con una complejidad
temporal de O(n log n).

Indicar y justificar la complejidad del algoritmo. Justificar por que es un
algoritmo Greedy. ¿El algoritmo da siempre la solucion optima? Si lo hace,
justificar; si no, dar un contraejemplo.

Ejemplo: Para proyectos (deadline, ganancia) = [(2, 100), (1, 19), (2, 27),
(1, 25), (3, 15)], la ganancia optima es 142 aceptando los proyectos de ganancias
100, 27 y 15 (haciendo el de 27 el dia 1, el de 100 el dia 2, y el de 15 el
dia 3).


"""

"""
planteo:

- n propuestas de proyectos. 
    - cada proyecto i 
        - tarda 1 dia.
        - tiene un limite d_{i} ≥ 1 (tiene que completarse a mas tardar al finalizar el dia d_{i})
        - otorga ganancia g_{i} > 0.
.

- solo se puede trabajar en a lo sumo un proyecto por dia. 
- se puede elegir qué pryectos aceptar y cuáles rechazar.



i'm thinking.

estoy pensando en:

ordenar por ganancia. de mayor a menor claramente.
entonces creo un diccionario de dias.

voy a crear un Heap con el arreglo de pryectos. dandole prioridad a los que tengan mayor ganancia.
entonces, por cada Desencolar que haga (n en total) va a ser un costo de O(logn) = O(nlogn).

Cada vez que desencole, voy a desencolar el de mayor ganancia.
Y lo que voy a hacer es meterlo a cada uno en el día i. 
    . si el día i es menor igual a su limite, todo ok y lo acepto el proyecto.
    . si el dia i es mayor al limite, lo rechazo.
.


(
#nota: esto se me ocurrio pero no se si va a dejar de ser greedy. por el hecho de que me estoy "arrepintiendo" de una decisión, lo cual greedy no lo hace nunca.
poder darle otra pasada final, y fijarme si el proyecto 'i' tiene "espacio" o posibilidad de pasarlo a más tarde (otro dia posterior) y fijarme si uno de los que rechacé entran ahi.
sería una sola pasadovich.
)


prio 1, limite 20 = 1/20
prio 2, limite 2 = 2/2 = 1
prio 3, limite 2 = 3/2 = 1.5
prio 4, limite 5 = 4/5 = ...


"""
# siendo proyectos: (d_i, g_i)
def mayor_ganancia(proyectos):
    if not proyectos:
        return {}, 0

    ordenados = sorted(proyectos, key=lambda x: x[1], reverse=True)

    indice = 0
    n = len(ordenados)
    dia = 0
    ELEGIDOS = {}
    total_ganancia = 0
    
    while indice < n:
        limite, ganancia = ordenados[indice]
        if dia <= limite:
            ELEGIDOS[dia] = ordenados[indice]
            total_ganancia += ganancia
            dia += 1
        indice +=1

    return ELEGIDOS, total_ganancia


"""
Justificacion de la complejidad y optimalidad:

complejidad temporal: 
. ordeno = O(nlogn), siendo n la cantidad de proyectos
. recorro todos los proyectos = O(n)
costo_total = O(n) + O(nlogn) = O(n.logn)

complejidad espacial:
ordenados va a tener n elementos
ELEGIDOS, a lo sumo va a tener n elemetnos
complejidad espacial total = O(n)


Optimalidad:
NO es un algoritmo OPTIMO, no se me ocurrió uno por el momento que mantenga las propiedades de un algoritmo Greedy.
Contraejemplo:
proyectos: [(10000, 1), (2, 1000), (1, 1000)]
El algoritmo lo que va a ser es ordenarlo, y va a quedar: o = [(2, 1000), (1, 1000), (10000, 1)]
Y va  elegir ese primer proyecto primero, anulando el segundo y eligiendo el 3ero.
La solución optima era elegir todos.


No es siempre optimo. es una 2-aproximación. la ganancia que pudimos haber ganado es a lo sumo el doble que el óptimo.
si la solucion optima es S*
nuestro peor caso sería el de un proyecto de tipo:
o = [(i+1, n_1), (i, n_1), (i+3, n_2), (i+2, n_2), ...(n, n_n)] (# (limite, ganancia))
el cual eligiendo siempre un proyecto 'i+1', estamos anulando el siguiente proyecto que pudimos haber elegido ese día.
Tiene que tener la misma ganancia, porque por absurdo: Si el proyecto siguiente (dia i) tuviera una ganancia mayor a la del primer poyecto elegido (limite i+1), al tener una ganancia mayor es mentira que hubieramos elegido el proyecto con limite i+1 antes que éste. porque antes de elegir, lo ordenamos por ganancia.

Entonces, por cada proyecto 'x' elegido, con ganancia 'y', estoy perdiendo otra ganancia 'y'.
S = y
S* = 2y

la sumatoria de todos los proyectos 'x' elegidos, con ganancias y, y', y'' van a anular otros proyectos que pudimos elegir en conjunto con tambien ganancia y, y', y''.
S, siendo la solucion greedy: S = ∑ x = C, siendo C = ∑ y, ∀ y ∈ proyecto[x][1] (la sumatoria de cada proyecto elegido en S)

entonces, como sé que S anula por completo un proyecto siguiente, que S* lo hubiera elegido, me queda como que S* hubiera obtenido el *DOBLE* de ganancia que S:
S* = 2C = 2S, elige el doble de la cantidad de proyectos, c/u con la misma ganancia por cada par de proyectos.

Va a terminar siendo una 2-Aproximación.




¿Por qué es un algoritmo Greedy?

Porque por la secuencia de cada óptimo local (optimo local = el proyecto del indice 'i'), tengo mi regla Greedy: elijo avariciosamente al primero que su limite sea mayor al día 'j', ignorando al resto. En cada optimo local aplico la regla, lo cual me va a llevar a mi óptimo global, que es conseguir la mayor ganancia posible (demostrada que es en el peor de los casos la mitad del caso S*).


"""




"""
Correcciones:

* **Ej 1 (Deadlines y Ganancias — Óptimo en $O(n \log n)$):**
Cada deadline mayor a $n$ equivale a $n$ (nunca podés hacer más de $n$ proyectos). Agrupás los proyectos por `min(d_i, n)` y recorrés los días **hacia atrás** desde `t = n` hasta `1`. En cada día `t`, metés en un **Max-Heap** todos los proyectos que vencen en `t` y desencolás el de **mayor ganancia** para hacerlo ese día. (Cero "arrepentimientos", 100% Greedy, $O(n \log n)$).

"""