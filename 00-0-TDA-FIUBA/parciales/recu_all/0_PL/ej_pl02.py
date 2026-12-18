"""
--------------------------------------------------------------------------------
[PL - EJERCICIO 2] Planificacion de Servidores con Arranque y Limite Termico
--------------------------------------------------------------------------------
Una empresa de computacion en la nube debe cubrir una demanda computacional
durante un horizonte de n horas consecutivas. Para cada hora i (1 <= i <= n)
se conoce la demanda minima requerida D_i.

La empresa cuenta con m servidores distintos. Para cada servidor j (1 <= j <= m)
se conoce:
- C_j: la capacidad computacional que aporta por cada hora que este encendido.
- O_j: el costo operativo por mantenerlo encendido durante una hora.
- E_j: el costo fijo de encendido cada vez que el servidor pasa de estar apagado
  en la hora i-1 a estar encendido en la hora i. (En la hora 0 todos los
  servidores se encuentran apagados; si un servidor se enciende en la hora 1,
  tambien paga su costo E_j).

Ademas, por seguridad termica, ningun servidor puede permanecer encendido mas de
K horas consecutivas (con K constante entera positiva; es decir, si estuvo
encendido K horas seguidas, la siguiente hora debe apagarse obligatoriamente).

Implementar un modelo de programacion lineal que determine en que horas debe
estar encendido cada servidor para satisfacer toda la demanda minimizando el
costo total (operacion + encendidos). Indicar la cantidad de inecuaciones
definidas en el modelo.

"""

"""
planteo:


1. Datos y constantes

- n: entero que representa la cantidad de horas, n ∈ [1, n]
- D_i: demanda requerida para cada hora i
- m: numero entero que representa la cantidad de servidores distintos, m ∈ [1, m]
    ∀ j ∈ [1, m]
    - C_j: la capacidad computacional que aporta por cada hora j que este encendido.
    - O_j: el costo operativo por mantenerlo encendido durante una hora j.
    - E_j: el costo fijo de encendido cada vez que el servidor pasa de estar apagado en la hora i-1 a estar encendido en la hora i.
- K: Constante entera positiva que representa la cantidad de horas consecutivas que un servidor puede estar prendido.

2. Variables

tengo que saber en qué horas tiene que estar encendido cada servidor para satisfacer toda la demanda minimizando el costo total (op + enc)

- X_i_j : Variable binaria entera, i∈{1..n}, j∈{1..m}
Vale 1 si el servidor j está encendido en la hora i, 0 si esta apagado.
- A_i_j : Variable binaria entera, ∀i∈{1..n}, j∈{1..m}
Vale 1 si el servidor j realiza un encendido en la hora i (pasa de 0 en i-1 a 1 en i), 0 en caso contrario.


3. Funcion Objetivo
. La idea es minimizar la cantidad de costo total que utilizo con cada servidor en todas las horas. si la maquina j fue elegida en la hora i, tengo que sumar su costo operativo  y el costo fijo de encendido.
      n  m
min ( ∑  ∑ (X_i_j . (O_j + E_j)))
     i=0 j=0


4. Restricciones
. En cada hora i se tiene que cubrir la demanda minima D_{i} 
             m
∀i ∈ {1..n}: ∑ C_j . X_i_j ≥ D_i
            j=1
. deteccion de encendido: si en la hora 1 esta prendido, paga encendido; para las horas que siguen, solo si esta prendido en i y apagado en i-1
∀j ∈ {1..m}:   A_1_j ≥ X_1_j
∀i ∈ {2..n}, ∀j ∈ {1..m}:   A_i_j ≥ X_i_j - X_(i-1)_j
. ningun servidor puede estar encendido mas de K horas conescutivas; en toda ventana de K+1 horas seguidas puede estar prendido a lo sumo K veces, para K<n
                       i+K
∀j∈{1..m}, ∀i∈{1..n-K}: ∑ X_t_j ≤ K
                       t=i

total de restricicones: n + m.n + m(n-K) inecuaciones (con K<n)
"""