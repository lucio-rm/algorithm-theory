"""
--------------------------------------------------------------------------------
[GREEDY - EJERCICIO 4] Reparto de Bonos por Desempenio en Fila
--------------------------------------------------------------------------------
En una oficina hay n empleados sentados en fila en un orden fijo. Se recibe un
arreglo de n enteros positivos donde calificaciones[i] representa la evaluacion
de desempenio del empleado en la posicion i.

La empresa debe repartir bonos (en cantidad entera positiva) a cada empleado
respetando dos reglas:
1. Todo empleado debe recibir al menos 1 bono.
2. Si un empleado tiene una calificacion estrictamente mayor que la de alguno de
    sus vecinos inmediatos (el de su izquierda i-1 o el de su derecha i+1, si
    existen), entonces debe recibir estrictamente mas bonos que ese vecino.
    (Si dos vecinos tienen la misma calificacion, no hay restriccion entre ellos).

Implementar un algoritmo greedy que determine cuantos bonos asignar a cada
empleado de forma de minimizar la cantidad total de bonos repartidos, en tiempo
O(n).

Indicar y justificar la complejidad del algoritmo. Justificar por que es un
algoritmo Greedy. ¿El algoritmo da siempre la solucion optima? Si lo hace,
justificar; si no, dar un contraejemplo.

Ejemplo: 
Para calificaciones = [1, 3, 4, 3, 2, 1], la asignacion optima es
[1, 2, 4, 3, 2, 1], con un total de 13 bonos.
Para calificaciones = [1, 2, 2, 1], la asignacion optima es 
[1, 2, 2, 1] (total 6).

"""

"""
planteo:

- n empleados sentados en fila en un orden fijo
- arreglo de n enteros, calificaciones[i] = el desempeño del empleado en la posicion i

hay que repartir bonos a cada empleado
    1. todo empleado tiene que recibir al menos 1 bono
    2. si un empleado tiene una calificacion mayor a la de alguno de sus vecinos (sentados  al a izq (i-1) o a la der (i+1)), entonces ese mismo tiene que tener mas bonos que los vecinos.
.

~ implementar algoritmo greedy, para saber cuantos bonos asignar a cada empleado. de forma que se pueda minimizar la cantidad total de bonos repartidos, en O(n)

-------

Osea estoy pensando.

Los de las puntas solo tienen 2 opciones:
    - 1 bono --> si c[i] es menor al vecino
    - 2 bonos -> si c[i] es mayor al vecino

.


Osea tengo una idea. Si podemos reducir un problema NP-Completo a este problema, estamos diciendo que P=NP bien de nashe.

voy a todos los valores minimos (digo todos porque se pueden repetir).
a partir de ahi, hago una expansion, derecha izquierda (hasta parar')
parar' = chocarme con otro indice (y ahi comparo si mi pos es mayor : sumo +2 en vez de +1, igual : lo dejo en +1, menor: sumo en el otro indice +2)
        o no tener mas elementos por recorrer.
.

estoy seguro que a nadie en la puta vida se le ocurrio esta idea.
"""


def bonos_empleados(empleados, calificaciones):
    if not empleados or not calificaciones:
        return []
    BONOS = [1] * n # por default, 1 a cada uno.
    
    n_minimo = min(calificaciones)
    posiciones_min = []
    i = 0
    n = len(calificaciones) # o len(empleados)
    while i < n:
        if calificaciones[i] == n_minimo:
            posiciones_min.append(i)
        i+=1
    visitados = set()
    for pos in posiciones_min:
        visitados.add(pos) # mas que 1 bono no van a conseguir.
        izq_pos, der_pos = [pos, pos]
        posiciones_min = [izq_pos, der_pos] # lo parto en dos

    while len(visitados) < n:
        for i, (izq, der) in enumerate(posiciones_min):
            nuevo_izq = izq-1
            nuevo_der = der-1
            """
            Secuencia:
            voy al siguiente (sea izq/der aplico lo mismo)
                . está visitado?
                    . si => (significa que se cruzó con otros índices). 
                        . no hago nada
                    . no
                        si es mayor a cal[anterior]
                            . sumo bonus[anterior] +1
                        si no, significa que es menor o igual al anterior.
                            . no hago nada.
                        
                        . si el siguiente +1
                            . esta visitado =>
                                . es mayor a siguiente => su bonus tiene que ser mayor al siguiente. 
                                . es menor igual => lo dejo asi.
                            . no esta visitado
                                . no hago nada.
            ahora aplico la logica con los dos indices.
            """
            if nuevo_izq not in visitados and nuevo_izq >= 0:
                if calificaciones[nuevo_izq] > calificaciones[izq]:
                    BONOS[nuevo_izq] = BONOS[izq] + 1

                posible_i = nuevo_izq + 1
                if (posible_i) in visitados and posible_i >= 0:
                    if calificaciones[posible_i] > calificaciones[nuevo_izq]:
                        if BONOS[posible_i] <= BONOS[nuevo_izq]:
                            BONOS[posible_i] = BONOS[nuevo_izq] + 1 # si o si tiene que tener mayor bonos a sus vecinos del cual es mayor calificacion.
            
            if nuevo_der not in visitados and nuevo_der <= n:
                if calificaciones[nuevo_der] > calificaciones[izq]:
                    BONOS[nuevo_der] = BONOS[izq] + 1
                posible_d = nuevo_der + 1
                if (posible_d) in visitados and posible_d <= n:
                    if calificaciones[posible_d] > calificaciones[nuevo_der]:
                        if BONOS[posible_d] <= BONOS[nuevo_der]:
                            BONOS[posible_d] = BONOS[nuevo_der] + 1 # si o si tiene que tener mayor bonos a sus vecinos del cual es mayor calificacion.

            visitados.add(nuevo_izq)
            visitados.add(nuevo_der)
            # actualizo las posiciones para la próxima vez que el for se ejecute
            posiciones_min[i] = nuevo_izq
            posiciones_min[i] = nuevo_der

    return BONOS


"""
Justificacion de la Complejidad y Optimalidad:
Siendo n la cantidad de empleados y de calificaciones,
Complejidad temporal: O(n)
. encuentro el mínimo -> O(n)
. recorro para saber por qué índices empezar -> O(n)
. el while con el for adentro ---> como mucho van a visitar n elementos -> O(n)


Complejidad espacial: O(n)
Como mucho se van a guardar en todos los arreglos creados, N elementos.



OPTIMALIDAD:
alta paja, ya tengo el cerebro quemado.

pero no se me ocurrió ningun contraejemplo. y como soy un chad seguro es óptimo.



¿ Por qué es Greedy ?
Porque en el estado local (con las posiciones de los mínimos), elijo el óptimo local (subir uno de BONO solo si es mayor, y subirle al de 2 posiciones a la derecha más solo si me lo dice la calificacion), aplicando esa misma Regla Greedy: Subir 1 Bono si es mayor al anterior, subir el Bono del siguiente sólo si es mayor al actual. En la sucesión de óptimos locales, logro el óptimo global (que termina siendo, mandar la menor cantidad de BONOS a cada uno de los empleados en su orden elegido).
"""

"""
Corrección:

* **Ej 4 (Bonos en Fila — Óptimo en $O(n)$):**
Dos pasadas, 8 líneas:
```python
bonos = [1] * n
for i in range(1, n):
    if cal[i] > cal[i - 1]:
        bonos[i] = bonos[i - 1] + 1
for i in range(n - 2, -1, -1):
    if cal[i] > cal[i + 1]:
        bonos[i] = max(bonos[i], bonos[i + 1] + 1)

```


*Por qué es óptimo:* Cada pasada asigna el mínimo estrictamente necesario para respetar al vecino de un lado; cualquier solución válida necesita al menos `bonos[i]` en cada posición.

"""