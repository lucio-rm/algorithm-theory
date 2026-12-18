"""
--------------------------------------------------------------------------------
[GREEDY - EJERCICIO 2] Camaras de Seguridad en el Perimetro
--------------------------------------------------------------------------------
Se necesita monitorear en forma continua un corredor recto que va desde la
posicion 0 hasta la posicion L (con L > 0). Se cuenta con una lista de n camaras
disponibles, donde cada camara i cubre el intervalo cerrado [a_i, b_i] del
corredor (con a_i <= b_i).

Implementar un algoritmo greedy que seleccione la menor cantidad posible de
camaras tales que su union cubra por completo el segmento [0, L]. Si no es
posible cubrir todo el segmento [0, L], el algoritmo debe devolver None (o lista
vacia).

Indicar y justificar la complejidad del algoritmo. Justificar por que es un
algoritmo Greedy. ¿El algoritmo da siempre la solucion optima? Si lo hace,
justificar; si no, dar un contraejemplo.

Ejemplo: Con L = 10 y camaras [(0, 4), (2, 8), (3, 5), (7, 10), (0, 2)], la
solucion optima usa 3 camaras: (0, 4), (2, 8) y (7, 10).


"""

"""
planteo:

- corredor que cubre pos 0 ------------------ L

- n camaras
    - cada camara cubre [a_i, b_i] (con a_i <= b_i)
.

Encontrar la menor cantidad posible de camaras tals que sus union cubra por completo el segmento [0, L]
Si no puede, devolver Lista vacia

---------------------

Creo que me voy con la complejidad, pero estamos frente a un algoritmo Greedy que devuelve siempre la solución óptima.

1. crear una nueva lista de cuádruplas, con:
pos[0]: indexando cada cámara con su posicion en el arreglo real [0, 1, 2, 3, ..., n]
pos[1]: a_i, pos[2]: b_i
pos[3]: valor de cada camara (b_i - a_i)

2. funcion auxiliares
. calcular_valor(arreglo)
va a calcular el valor que cubre cada camara --> v = b_i - a_i (y como a_i siempre es menor igual a b_i nunca da negativo)
me va a actualizar la lista con todos los valores.
. superpone(cam1, cam2)
me va a decir si cam2 cubre alguna posicion que *ya* cubre la cam2.
. actualizar_cubrimiento(cam, cam_actualizar)
si cam_actualizar se superpone a cam, voy a actualizar sus indices.
ej: elijo (0, 4), y me queda la (2, 8). se supereponen, y actualizo la (2, 8) a (4, 8) para que no se superpongan mas.
si habia una con (1, 3) ---> me queda como (0, 0) y despues la voy a eliminar.

3.
itero hasta no tener mas elementos (en el peor de los casos, recorro las n camaras)
    . ordeno por valor de mayor a menor
    . elijo la que más valor tenga. la elimino de la lista. me guardo su indice.
    . recorro las n-1 camaras que me quedan 
        . me fijo cuáles se superponen
        . actualizo el cubrimiento
        . borro las que sean (0, 0)
        . recalculo su valor.
"""

def cubrir_segmento(camaras, L):
    if not camaras or L==0:
        return []

    I_ELEGIDAS = []
    n = len(camaras)
    sistema = [(0, 0, 0, 0)] * n
    i = 0
    while i < n:
        a, b = camaras[i]
        valor = b - a
        sistema[i] = (i, a, b, valor)


    while sistema:
        sistema.sort(key=lambda x: x[3], reverse=True)
        mayor_valor = sistema[0] # siempre va a haber un elemento, sino ni entraría en el while
        if mayor_valor[3] == 0:
            break # si la camara que más cubre cubre una distancia 0 (caso a_i == b_i), me salteo recorrer todo y appendearla (innecesariamente)
        indice = mayor_valor[0]
        
        I_ELEGIDAS.append(indice)
        sistema.remove(mayor_valor)

        for c in sistema:
            if superponen(mayor_valor, c):
                c = actualizar_cubrimiento(mayor_valor, c)
                if (c[1], c[2]) == (0, 0):
                    sistema.remove(c)
                else:
                    valor_nuevo = c[2] - c[1]
                    c[3] = valor_nuevo # piso el anterior.
    valor_final = 0
    for c in I_ELEGIDAS:
        valor_final += c[3]
    
    if valor_final < L:
        # aca estamos diciendo que: si recorriendo todas las camaras y agarrando las que *más* cubren, sumo todos los valores/distancias que cubren y no llegan a L
        # entonces, NO se puede cubrir todo el segmento 0
        return []
    
    
    ELEGIDAS = []
    for c in I_ELEGIDAS:
        indice = c[0]
        ELEGIDAS.append(camaras[indice])
        # como puede tener intervalor corridos y/o pisados, voy al arreglo original de camaras para decirle cuáles use.
    
    return ELEGIDAS


def superponen(cam1, cam2):
    ia, ib = cam1[1], cam1[2]
    ja, jb = cam2[1], cam2[2]
    return (ja >= ia and ja <= ib) or (jb >= ia and jb <= ib)

def actualizar_cubrimiento(cam, cam_actualizar):
    ia, ib = cam[1], cam[2]
    ja, jb = cam_actualizar[1], cam_actualizar[2]

    #caso especial, que literalmente esten adentro del intervalo de la camOficial:
    if (ja >= ia and ja <= ib) and (jb >= ia and jb <= ib):
        cam_actualizar[1] = 0
        cam_actualizar[2] = 0
        return cam_actualizar

    if (ja >= ia and ja <= ib):
        # si es el lado izquierdo, corro el indice izquierdo ahsta el limite del ib
        cam_actualizar[1] = ib
        return cam_actualizar
    
    else:
        # si es el lado derecho, la cota del lado derecho es ia
        cam_actualizar[2] = ia
        return cam_actualizar




"""
Justificacion de la Complejidad y Optimalidad


Temporal:
En el peor de los casos, recorro todas las camaras, las ordeno por valor, y una vez elegida una, tengo que recorrer todas las camaras restantes de vuelta para chequear si se superponen.
por cada c camara, hago un costo de O(nlogn) + O(n) = O(nlogn).
(y al final recorro 2 veces la cantidad de camaras (O(2n))) (que va a ser menor a:)
Complejidad temporal final O(n . nlogn) = O(n².logn).


Espacial:
En el peor de los casos, voy a elegir n camaras para cubrir.
Complejidad espacial final O(n)


Optimalidad:

El algoritmo *es* óptimo siempre que se pueda.
por inducción, caso base (c = 1 camara)
con 1 camara, agarro esa misma. si era posible cubrir todo el segmento con esa misma camara, el algoritmo la elige.

caso inductivo (c+1 camaras)

con c+1 camaras, como siempre voy a agarrar las camaras que en el momento 'i', cubran la mayor cantidad de distancia', voy a obtener siempre la menor cantidad de camaras.

distancia' = no distancia total. sería la distancia en el caso *despues* de haber agarrado una camara. se recalcula el valor que cubre cada camara en base a eso, y no siempre va a ser el mismo que el cubrimiento original.


Además, por absurdo, si NO hubiera llegado a la solución óptima de elegir la menor cantidad de cámaras, estoy diciendo que tuve que haber elegido una camara con menor valor, lo cual eso contradice el algoritmo y es absurdo.



¿Por qué es Greedy?
Porque por cada secuencia de iteraciones, viendo el óptimo local (el mayor_valor del momento), la regla Greedy me dice de elegirlo sin importar los siguiente, que sé que son menores o iguales a éste mismo. En la suceción de óptimos locales, logramos llegar al óptimo global, que significa cubrir la mayor cantidad de distancia con las camaras agarradas.








### aclaración.

terminando la explicación, creo que se me vino un contraejemplo:

0-----L

cam1, cam2, cam3

siendo

cam1: (p_j, p_k) valor '5'
cam2: (0, p_i) valor '5'
cam3: (p_i, L) valor 'x' (no me importa)

el algoritmo, en caso de ordenarlo por valor, va a poner cam1 primero y va a elegirla. 
llegando a una solución que no es óptima (va a terminar eligiendo las 3 camaras), cuando la solucion óptima sería elegir cam2 y cam3.

Ahora, esto no lo hice (pero seguro en el parcial lo haga).
Me conviene ordenar por posición de inicio tambien? solucionará el problema?

O estamos frente a un problema que mediante un algoritmo Greedy, no es óptimo?






Es literalmente un interval scheduling? wtf.
"""


"""
Correccion:
* **Ej 2 (Cámaras `[0, L]` — Óptimo en $O(n \log n)$):**
Ordenás las cámaras por inicio `a_i` ascendente. Mantenés `cubierto = 0` y un índice `i = 0`. Mientras `cubierto < L`: mirás todas las cámaras con `a_i <= cubierto` (avanzando `i` sin volver atrás) y elegís la de **máximo `b_i**`. Si `mejor_b <= cubierto`, hay hueco $\implies$ devolvés `[]`. Sino, agregás esa cámara y hacés `cubierto = mejor_b`. Complejidad: $O(n \log n)$ del sort + $O(n)$ del recorrido.

"""