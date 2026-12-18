"""
--------------------------------------------------------------------------------
[EJERCICIO 9] Mochila con Cajas de Alquiler y Carga Minima
--------------------------------------------------------------------------------
Una variante combinada del Problema de la Mochila y Bin-Packing plantea lo
siguiente: contamos con n elementos, donde cada elemento i tiene un peso p_i > 0
y un valor v_i > 0, y contamos con k cajas disponibles para transportarlos.

Cada caja j (para j = 1, ..., k) tiene:
- Una capacidad maxima de peso W_j.
- Un costo fijo de alquiler F_j que solo se paga si se decide utilizar la caja.
- Un peso minimo de estabilidad L_j (con 0 < L_j <= W_j): si la caja j se
    utiliza, la suma de los pesos guardados en ella debe ser al menos L_j (si no
    se utiliza, no puede llevar ningun elemento).

No es obligatorio llevar todos los elementos, pero cada elemento puede guardarse
en a lo sumo una caja (y no se pueden fraccionar).

Implementar un modelo de programacion lineal que determine que cajas alquilar y
en cual guardar cada elemento de forma de maximizar la ganancia neta total
(suma de valores de los elementos guardados menos el costo de alquiler de las
cajas utilizadas). Evitar familias de restricciones redundantes. Indicar la
cantidad de inecuaciones definidas en el modelo.

"""
"""
planteo:


"""
