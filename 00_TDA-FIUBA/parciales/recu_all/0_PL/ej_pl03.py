"""
--------------------------------------------------------------------------------
[PL - EJERCICIO 3] Guardias Equitativas con Incompatibilidades
--------------------------------------------------------------------------------
Un hospital debe distribuir n tareas medicas entre m medicos durante una semana.
Cada tarea i tiene una duracion d_i (en horas) y debe ser asignada a exactamente
un medico.

Se dispone de la siguiente informacion adicional:
- No todos los medicos estan capacitados para todas las tareas: para cada medico
  k se conoce el conjunto P_k de tareas que puede realizar.
- Existen pares de tareas incompatibles (por ejemplo, por superponerse en el
  horario): se recibe una lista I de pares (i, j) tales que la tarea i y la
  tarea j no pueden ser asignadas al mismo medico.

La direccion del hospital busca minimizar la carga horaria del medico que mas
horas trabaje. Adicionalmente, por convenio gremial, la diferencia entre las
horas asignadas al medico que mas trabaja y las horas asignadas al medico que
menos trabaja no puede superar un umbral constante U.

Implementar un modelo de programacion lineal que obtenga una asignacion valida
cumpliendo todas las restricciones y el objetivo planteado. Indicar la cantidad
de inecuaciones definidas en el modelo.


"""
"""
planteo:


1. Datos y constantes

- n: numero entero, representando la cantidad de tareas
- m: numero entero, representando la cantidad de medicos
cada tarea:
    - d_i: numero entero, duracion (en horas)
    - solo tiene que ser asignada a uno medico.
    - I: lista de pares(i, j) tales que la tarea i y la tarea j no pueden ser asignadas al mismo medico.
cada medico:
    - P_k: para cada medico k, P_k es el conjunto de tareas que puede realizar.
- U: numero entero positivo, representa que  entre el medico que mas trabaja y el que menos, no puede tener una diferencia U

~ minimizar la carga horaria del medico que mas horas trabaje.

2. Variables

- X_i_k ∈ {0, 1}: variable binaria, ∀k ∈ {1..m}, i ∈ {1..n}
Vale 1 si la tarea i se asigna al médico k, 0 si no.
- A: variable continua
Cota superior de la carga horaria (horas del médico que más trabaja)
- B: variable continua
Cota inferior de la carga horaria (horas del médico que menos trabaja)


3. Funcion Objetivo
minimizar la cantidad de horas que trabaja el medico que mas horas trabaja
min A


4. Restricciones
. Por cada tarea, tiene que estar asignada a uno solo medico.
            m
∀i ∈ n,     ∑ X_i_j = 1
           j=0
. ningun medico puede recibir tareas para las que no está capacitado
∀k ∈ {1..m}:    ∑ X_i_k = 0
              i !∈ P_k
. Ningun par de tareas incompatibles puede asignarse al mismo medico
∀(i, j) ∈ I, ∀k ∈ {1..m}:   X_i_k + X_j_k ≤ 1
. A es al menos la carga horaria de cada medico, y B es a lo sumo la carga horaria de cada medico
                n
∀k ∈ {1..m}:    ∑ d_i . X_i_k ≤ A
               i=1
                n
∀k ∈ {1..m}:    ∑ d_i . X_i_k ≥ B
               i=1
. La diferencia entre el medico mas cargaco y el menos cargado no supera U
A - B ≤ U

total de retricciones:
n + m ecuaciones
|I|.m + 2m + 1 inecuaciones

n + |I|.m + 3m + 1 restricciones totales.
"""
