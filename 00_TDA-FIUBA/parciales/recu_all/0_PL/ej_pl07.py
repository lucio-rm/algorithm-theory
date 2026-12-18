"""
--------------------------------------------------------------------------------
[EJERCICIO 7] Sebastian, el Primo de Juan el Vago
--------------------------------------------------------------------------------
Sebastian es el primo de Juan (el vago), pero con una rutina distinta. Tiene un
arreglo de n valores donde g[i] indica la ganancia (positiva) que obtiene si
trabaja el dia i (para i = 1, ..., n).

Sebastian puede decidir que dias trabajar y que dias descansar, respetando las
siguientes reglas:
1. Para no quemarse, no puede trabajar mas de K dias consecutivos (con K entero
    positivo constante; es decir, si trabaja K dias seguidos, al dia siguiente
    debe descansar obligatoriamente).
2. Cada vez que comienza una nueva racha de trabajo —esto es, cuando trabaja un
    dia i habiendo descansado el dia i-1, o bien si decide trabajar el dia 1—
    debe pagar un costo fijo de preparacion y viaticos C (constante positiva).
    Si ya venia trabajando el dia anterior, no vuelve a pagar C.

Implementar un modelo de programacion lineal que determine que dias debe
trabajar Sebastian para maximizar su ganancia neta total (ganancias menos costos
de inicio de racha). Indicar la cantidad de inecuaciones definidas en el modelo.

Ejemplo: Con g = [10, 10, 10, 10], K = 2 y C = 4, si trabaja los dias 1, 2 y 4
gana (10+10+10) - 4 (racha dia 1) - 4 (racha dia 4) = 22.


"""
"""
planteo:

1. Datos y Constantes

- n valores, g[i] ganancia si trabaja el dia i
- C: valor constante fijo que paga en la preparacion del primer dia de trabajo (depsues de no haber trabajado el dia anterior)
- K: valor entero que representa que no puede trabajar mas de K dias consecutivos

~ determinar qué dias debe trabajar para maximizar la ganancia neta total (ganancias menos costos de inicio)


2. Variables

X_i: variable binaria ∈ {0, 1}. i ∈ [0, n]
valor 1 si Sebastian trabaja el dia i, 0 en caso contrario.
A_i: variable binaria ∈ {0, 1}. i ∈ [0, n]
valor 1 si en el dia i-1 no se trabajo y en el dia i si. 0 en caso contrario

3. Funcion Objetivo
Quiero maximizar la ganancia neta total (ganancias de los dias que si trabajo - los costos de incio (que hoy si trabajo && ayer no trabaje))
      n
max ( ∑ [ (X_i . g[i]) - (A_i.C) ] )
     i=1


4. Restricciones
. No puede trabajar más de K días consecutivos. entonces, por cada ventana [i-K] se fija que siempre sea menorigual a K la cantidad de dias trabajados. (que X_j este en 1)
               i+K
∀ i ∈ {1..n},   ∑ X_j ≤ K
               j=i
. saber si no trabajó el dia anterior y en el hoy si
        X_0 = 0
∀i∈{1..n}:      A_i ≥ X_i - X_{i-1}

total de restricciones: 2n inecuaciones.
"""
