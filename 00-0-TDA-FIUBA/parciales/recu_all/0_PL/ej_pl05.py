"""
--------------------------------------------------------------------------------
[PL - EJERCICIO 5] Ubicacion de Estaciones de Control en una Ruta
--------------------------------------------------------------------------------
A lo largo de una ruta recta hay n sensores ubicados en posiciones reales
conocidas p_1 < p_2 < ... < p_n (en kilometros).

Se desean instalar exactamente k estaciones de control (con k < n, constante)
en posiciones reales u_1, u_2, ..., u_k a eleccion dentro del tramo [p_1, p_n].
Cada sensor i debe conectarse por cable a exactamente una estacion de control j,
y la longitud de cable necesaria para esa conexion es la distancia |p_i - u_j|.

Implementar un modelo de programacion lineal que determine donde ubicar las k
estaciones de control y a que estacion conectar cada sensor, de forma de
minimizar la suma total de cable utilizado.

IMPORTANTE: El operador modulo (valor absoluto) NO es un operador lineal, y
tampoco esta permitido multiplicar variables entre si. Si el modelo incluye
operaciones no lineales, el ejercicio estara automaticamente Mal (M). Indicar
la cantidad de inecuaciones definidas en el modelo.

"""
"""
planteo:

1. Datos y Constantes

- n: la cantidad de sensores 
    - p_n: la cantidad de posiciones conocidas en donde estan ubicados los sensores (p_i < p_2 < ... < p_n (en km))
cada senstor i:
    - tiene que conectarse por cable a una estacion de control j
    - la longitud del cable es la distancia [p_i - u_j]
- k: cantidad de estaciones de control
    - u_k: la cantidad de posiciones reales en las que se quieren instalar las estaciones (dentro del tramo [p_1, p_n]

~ saber donde ubicar las k estaciones, y a que estacion conectar cada sensor
~ minimizar la suma total de cable utilizado


2. Variables

- X_i_j: variable binaria entera. i ∈ n, j ∈ k
Representa si el sensor i esta conectado con la estacion j. Valor 1 en ese caso, 0 en caso contrario.
- u_j ∈ R: Variable continua ∀j∈{1..k}
Representa la posicion en kilometros donde se ubica la estacion j
- D_i ∈ R: Variable continua ∀i∈{1..n}
Representa la longitud de cable que une el sensor i con su estacion asignada


3. Funcion Objetivo
. Por cada estacion, sumo las distancias que estan conectadas a los sensores (las que no tienen valor 0). y minimizo esa selección.
       n
min (  ∑ D_i )
      i=1



4. Restricciones

. cada estacion se ubica dentro del [p1, pn]
∀j∈{1..k}:  p1 ≤ u_j ≤ p_n
. No puede haber más de una estacion conectada con un sensor.
        k
∀i∈n,   ∑ X_i_j = 1
       j=0
. Si el sensor i esta conectado a la estacion j, se fuerza D_i ≥ P-i - u_j y D_i ≥ u_j - p_i; si X_i_j = 0, el termino - M vuelve las dos cotas ≤ 0, desactivandolas
∀i∈{1..n}, ∀j∈{1..k}:   D_i ≥ (p_i - u_j) - M . (1-X_i_j)

∀i∈{1..n}, ∀j∈{1..k}:   D_i ≥ (u_j - p_i) - M . (1-X_i_j)



total de inecuaciones: n ecuaciones + (2k + 2nk) inecuaciones = n + 2k + 2nk restricciones.

"""