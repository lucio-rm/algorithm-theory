"""
--------------------------------------------------------------------------------
[GREEDY T2 - EJERCICIO 6] Evacuacion en Botes de Rescate
--------------------------------------------------------------------------------
Tras un naufragio, hay n personas que deben ser evacuadas en botes salvavidas.
Se conoce el peso p_i de cada persona (con 0 < p_i <= C). Todos los botes son
identicos y tienen dos limitaciones: soportan un peso maximo C y, por cuestion
de espacio fisico, en cada bote pueden viajar a lo sumo 2 personas.

Implementar un algoritmo greedy que reciba la lista de pesos y la capacidad C,
y devuelva la conformacion de botes que permita evacuar a todas las personas
utilizando la menor cantidad de botes posible.

Este problema puede resolverse de forma optima, y se espera que asi se resuelva.
¿El algoritmo da siempre la solucion optima? Justificar. Justificar por que es
un algoritmo Greedy. Indicar y justificar la complejidad del algoritmo.

Ejemplo: 
Con C = 100 y pesos = [70, 50, 80, 50, 20], 
el optimo son 3 botes: (80, 20), (70) y (50, 50).

"""

"""
planteo:

- n personas
    . cada persona i tiene un peso p_i . p_i ∈ (0, C]
- salvar las personas en botes.
    . cada bote 
        - soporta un peso maximo C
        - pueden viajar a lo sumo 2 personas.
.

algoritmo greedy. 
    . recibe lista de pesos y cap. C
    . devolver los botes-personas_en_bote
    . usar la menor cantidad de botes posibles para evacuar a todas las personas.


ideas:
~ elegir siempre el mayor --> contraejemplo => C = 10, pesos [8, 1, 2, 9]
    => sol Optima-> [(8, 2), (1, 9)] , sol Elegida-> [(8, 1), (2), (9)]
~ elegir siempre el menor --> misma shit.

voy a ir a la primer idea que se me habia ocurrido. pero es cuadratica, cómo me doy cuenta que me voy al carajo con la complejidad?
si yo puedo conseguir la solución óptima en O(n²), cómo mejoro eso? cómo me doy cuenta uqe mi idea es "mala" y se puede aumentar el tiempo, si consigue la solucion optima?
"""
"""
idea:
. creo un heap, del cual voy a tener como prioridad los de mayor peso.
. desencolo (O(logn)), lo cual me va a devolver al elemento de mayor valor.
. calculo cuánto espacio me queda cubrir en el bote.
    - recorro el arreglo con las personas, y me fijo cuál es la que me cubre más espacio. la meto a esa. sino hay, es que ocupa todo un bote para el solo
.
"""

def evacuacion(pesos, C):
    if not pesos or C==0:
        return []

    BOTES = []

    heap = [pesos] # simular que esto es un heap, no me acuerdo bien como era el collections del python.
    arr_aux = pesos
    cubiertos = set()
    while heap:
        elegido = heap.desencolar()
        if elegido in cubiertos:
            continue
        cubiertos.add(elegido)
        arr_aux.remove(elegido)

        distancia = C - elegido
        acompania = 0 #peso
        for p in arr_aux:
            if p <= distancia and p > acompania:
                acompania = p
        if acompania != 0:
            BOTES.append([elegido, acompania])
            arr_aux.remove(acompania)
            cubiertos.add(acompania)
        else:
            BOTES.append([elegido])
    return BOTES #nunca va a tener más dos personas



"""
Justificacion de la Complejidad y Optimalidad:

de vuelta hice un codigo de +50 lineas.
idk.

Complejidad temporal : O(n²), espacial: O(n) siendo n la cantidad de personas


Optimalidad:
Si existe una solución S* que tiene menos botes que mi solucion S, eso significa que en la elección de personas entrantes a un bote, en mi solución elegi 'x' e 'y' cantidad de personas en 2 botes cuando puedieron ir en 1 solo. Eso es absurdo, ya que el algoritmo siempre se fija el mejor "entrante" despues del mayor valor. calcula la disancia que queda para que no sobrepase el bote y mete al indicado si es que hay.


¿ Por qué es Greedy?

Es greedy porque en el estado actual (viendo la persona con más peso), en busca del óptimo local: meter la mayor cantidad de personas en un bote, aplica la siguiente Regla Greedy: Por cada persona de mayor peso, fijate avariciosamente si puede entrar en un bote nuevo con un acompañante, o no. En la sucesión de óptimos locales, se logra el óptimo global (que es, tener la menor cantidad de botes usados en total).

"""

# CORRECCION:

def evacuacion(pesos, C):
    pesos_ord = sorted(pesos)
    izq, der = 0, len(pesos_ord) - 1
    botes = []
    while izq <= der:
        if izq < der and pesos_ord[izq] + pesos_ord[der] <= C:
            botes.append((pesos_ord[izq], pesos_ord[der]))
            izq += 1
        else:
            botes.append((pesos_ord[der],))
        der -= 1
    return botes




"""
Justificacion Optimalidad:





"""