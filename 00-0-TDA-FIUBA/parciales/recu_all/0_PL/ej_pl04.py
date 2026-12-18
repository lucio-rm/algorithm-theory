"""
--------------------------------------------------------------------------------
[PL - EJERCICIO 4] Centros Logisticos con Minimo Operativo
--------------------------------------------------------------------------------
Una empresa de logistica analiza abrir depositos regionales eligiendo entre m
ubicaciones candidatas para abastecer a n clientes.

Para cada ubicacion candidata j (1 <= j <= m) se conoce:
- F_j: costo fijo de apertura del deposito j.
- C_j: capacidad maxima de unidades que puede despachar el deposito j.
- L_j: volumen minimo operativo. Si el deposito j se abre, debe despachar al
    menos L_j unidades para justificar su estructura (si no se abre, despacha 0).

Para cada cliente i (1 <= i <= n) se conoce su demanda d_i > 0, la cual es
indivisible (debe ser abastecida integramente por un unico deposito abierto).
Atender al cliente i desde el deposito j tiene un costo de envio c_{i,j}.

Implementar un modelo de programacion lineal que determine que depositos abrir
y desde cual abastecer a cada cliente para minimizar el costo total (apertura +
envios). Procurar no agregar familias de restricciones redundantes si ya quedan
garantizadas por otras. Indicar la cantidad de inecuaciones definidas.



"""
"""
planteo:


1. Datos y constantes

- m : numero entero positivo, representa las ubicaciones candidatas para abastecer clientes
por cada ubicacion j∈[1, m]
    - F_j: costo fijo de apertura del deposito j
    - C_j: capacidad maxima de unidades que puede despachar el deposito j
    - L_j: volumen minimo operativo
- n : numero entero positivo, representa la cantidad de clientes a ser abastecidos.
por cada cliente i∈[1, n]
    - d_i: demanda > 0. tiene que ser abastecida por un solo deposito abierto
    - c_{i, j}: el costo e envio de atender al cliente i desde el deposito j

~ minimizar el costo total
~ decir qué depositos abrir y desde cuál abasteces al cliente


2. Variables

- X_i_j: variable binaria entera. i ∈ n, j ∈ m
Obtiene el valor 1 si el cliente i es abastecido por el deposito j, 0 si no.
- Y_j: variable binaria entera. i ∈ m
Representa si el deposito j esta abierto (valor 1) o no (valor 0).


3. Funcion Objetivo
Minimizar la suma de costos fijos de apertura y costos de envio
        m             n   m
min (   ∑ F_j . Y_j + ∑   ∑ c_i_j . X_i_j   )
       j=1           i=1 j=1


4. Restricciones

. Por cada cliente, su demanda va a tener que ser abastecida por un solo deposito.
        m
∀i∈n:   ∑ X_i_j = 1
       j=0
. Si el deposito j esta abierto, no supera C_j; si esta cerrado, obliga a que todos sus X_i_j sean 0 (porque d_i > 0)
                n
∀j ∈ {1..m}:    ∑ d_i . X_i_j ≤ C_j . Y_j
               i=1
. si se abre, despacha al menos L_j; si no se abre, pide ≥ 0 que se cumpla
                n
∀j ∈ {1..m}:    ∑ d_i. x_i_j ≥ L_j. Y_j
               i=1


total de restricciones: n ecuaciones + 2m inecuaciones = n + 2m restricciones.
"""