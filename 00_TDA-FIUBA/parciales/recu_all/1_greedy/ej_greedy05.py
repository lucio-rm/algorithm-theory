"""
--------------------------------------------------------------------------------
[GREEDY - EJERCICIO 5] Cola de Procesos con Costo de Espera Ponderado
--------------------------------------------------------------------------------
Un servidor debe ejecutar un conjunto de n procesos de forma secuencial (uno
detras de otro, sin pausas ni interrupciones, comenzando en el instante t = 0).

Cada proceso i tiene dos atributos positivos:
- t_i: el tiempo que tarda en ejecutarse.
- w_i: su peso o prioridad economica.

Si en un determinado orden de ejecucion el proceso i finaliza en el instante C_i
(siendo C_i la suma de las duraciones de los procesos ejecutados hasta i
inclusive), el costo de espera asociado a ese proceso es w_i * C_i.

Implementar un algoritmo greedy que determine el orden en que deben ejecutarse
los procesos para minimizar la suma total de costos de espera ponderados
(sumatoria de w_i * C_i para todo i).

Indicar y justificar la complejidad del algoritmo. Justificar por que es un
algoritmo Greedy. ¿El algoritmo da siempre la solucion optima? Si lo hace,
justificar; si no, dar un contraejemplo.

Ejemplo: Para dos procesos A = (t=3, w=10) y B = (t=1, w=2):
- Orden [A, B]: C_A = 3, C_B = 4 -> costo = 10*3 + 2*4 = 38.
- Orden [B, A]: C_B = 1, C_A = 4 -> costo = 2*1 + 10*4 = 42.
El orden optimo es [A, B].


"""

"""
planteo:

servidor que tiene que ejecutar los proceso de forma secuencia (sin pausas ni interrupciones)
- n procesos 
    cada proceso:
    - t_i: el tiempo que tarda en ejecutarse
    - w_i: su peso o prioridad economica
    
"""



"""
Corrección:
* **Ej 5 (Cola `w_i * C_i` — Óptimo en $O(n \log n)$):**
Ordenar por ratio `w_i / t_i` de mayor a menor.
* *Exchange Argument (guardate este molde para el miércoles):* Si en un óptimo hay dos procesos adyacentes $A$ antes que $B$ con $w_A/t_A < w_B/t_B$ (o sea $w_A t_B < w_B t_A$), al intercambiarlos ningún otro proceso cambia su tiempo de fin, y el costo cambia en $\text{Costo}_{BA} - \text{Costo}_{AB} = w_A t_B - w_B t_A < 0$. Mejora estrictamente el costo $\implies$ absurdo.

"""







"""
2do Intento:

Un servidor debe ejecutar un conjunto de n procesos de forma secuencial (uno
detras de otro, sin pausas ni interrupciones, comenzando en el instante t = 0).

Cada proceso i tiene dos atributos positivos:
- t_i: el tiempo que tarda en ejecutarse.
- w_i: su peso o prioridad economica.

Si en un determinado orden de ejecucion el proceso i finaliza en el instante C_i
(siendo C_i la suma de las duraciones de los procesos ejecutados hasta i
inclusive), el costo de espera asociado a ese proceso es w_i * C_i.

Implementar un algoritmo greedy que determine el orden en que deben ejecutarse
los procesos para minimizar la suma total de costos de espera ponderados
(sumatoria de w_i * C_i para todo i).

Indicar y justificar la complejidad del algoritmo. Justificar por que es un
algoritmo Greedy. ¿El algoritmo da siempre la solucion optima? Si lo hace,
justificar; si no, dar un contraejemplo.

"""
"""
planteo:

- n procesos
    . cada proceso:
        - t_i: el tiempo que tarda en ejecutarse
        - w_i: su peso o prioridad economica
.

si el proceso i termina en C_i, el costo de espera de ese proceso tiene que ser w_i * C_i


~ implemenetar algoritmo greedy que diga el orden que tienen que ejecutarse los procesos para minimizar la suma total de costos de espera (sum de w_i*C_i)



"""



























