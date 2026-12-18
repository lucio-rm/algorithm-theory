"""
--------------------------------------------------------------------------------
[GREEDY T2 - EJERCICIO 9] Rondas de Inspeccion de Reuniones
--------------------------------------------------------------------------------
En un centro de convenciones se dictan n reuniones durante el dia, donde cada
reunion i tiene un intervalo de horario cerrado [a_i, b_i] (con a_i <= b_i).
Un inspector debe sacarle una foto de asistencia a cada reunion. Si el inspector
hace una ronda en un instante puntual t, puede registrar en ese mismo momento
a TODAS las reuniones que esten activas en el instante t (es decir, aquellas
que cumplen a_i <= t <= b_i).

Implementar un algoritmo greedy que reciba las n reuniones y devuelva la menor
cantidad posible de instantes de inspeccion (y cuales son esos instantes) para
que absolutamente todas las reuniones queden registradas al menos una vez.

Indicar y justificar la complejidad del algoritmo. Justificar por que es un
algoritmo Greedy. ¿El algoritmo da siempre la solucion optima? Justificar.

Ejemplo: Para reuniones [(1, 4), (2, 5), (7, 9), (3, 6), (8, 10)], el optimo
son 2 instantes: t = 4 (cubre las primeras tres) y t = 9 (cubre las ultimas
dos).


"""

"""
planteo:


"""