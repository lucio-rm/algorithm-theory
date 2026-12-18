"""
Enunciado 1. 
Manejamos un negocio que atiende clientes en Atenas y en Roma. Nos interesa cada mes decidir si operar en una u otra ciudad.
Los costos de operación para cada mes pueden variar y son dados por 2 arreglos: A y R, con valores para todos los meses hasta n.
Naturalmente, si en un mes operamos en una ciudad, y al siguiente en una distinta, habrá un costo fijo C por la mudanza. 
Dados los arreglos de costos de operación en Atenas (A) y Roma (R), implementar un modelo de *programación lineal* que determine qué
meses se operará desde Atenas, y en cuáles desde Roma, de forma de minimizar el costo total. 

Indicar la cantidad de inecuaciones.

"""

"""
planteo:

1. Constantes y datos:
- R arreglo con los costos de operaciones hechas en Roma   (n meses)
- A arreglo con los costos de operaciones hechas en Atenas (n meses)
- C costo de mudanza
~ minimizar el costo total


2. Variables:
- X_{i}: variable binaria 0/1, i ∈ [0, n]
vale 1 si opero en Roma en el mes i, 0 si no
- Y_{i}: variable binaria 0/1, i ∈ [0, n]
vale 1 si opero en Atenas en el mes i, 0 si no

(
pienso:
. tengo que tener una variable tipo costo para minimizar, sino cómo minimizo?
. cómo indico/veo cuando cambia de ciudad, y le digo "agrega C"

)
- H_{i}: variable binaria entera, i ∈ N_{0}
vale 1 si hubo mudanza en el mes {i}, 0 en caso contrario



3. Función Objetivo:
Minimizar el costo total
     n
min  ∑ (X_{i}.R_{i} + Y_{i}.A_{i} + H_{i}.C)
    i=0


4. Restricciones:
Si o si para un día 'i', tengo que trabajar en Roma *o* en Atenas
    ∀ i ∈ [0, n] ,   X_{i} + Y_{i} = 1 


Mudanza. si en el mes i estoy en Roma y despues me voy, mudanza = 1.

∀i ∈ [0, n-1]
    X_{i} + Y_{i+1} - 1 ≤ H_{i}  
    Y_{i} + X_{i+1} - 1 ≤ H_{i}  
.

total de inecuaciones: 3


"""






"""
2do Intento:

Enunciado 1. 
Manejamos un negocio que atiende clientes en Atenas y en Roma. Nos interesa cada mes decidir si operar en una u otra ciudad.
Los costos de operación para cada mes pueden variar y son dados por 2 arreglos: A y R, con valores para todos los meses hasta n.
Naturalmente, si en un mes operamos en una ciudad, y al siguiente en una distinta, habrá un costo fijo C por la mudanza. 
Dados los arreglos de costos de operación en Atenas (A) y Roma (R), implementar un modelo de *programación lineal* que determine qué
meses se operará desde Atenas, y en cuáles desde Roma, de forma de minimizar el costo total. 

Indicar la cantidad de inecuaciones.

"""

"""
planteo:

1. Datos y Constantes

- A y R: arreglos con los costos de cada operacion por mes.
- meses [1, n]
- C: costo fijo de mudanza, si estabas en el mes i-1 en una ciudad y en el mes i estas en otra

~ saber en qué meses se va a operar desde A, y en cuales desde R
~ minimizar el costo total.


2. Variables

- X_i: Variable binaria ∈ {1, 0}. i ∈ {1..n}
Obtiene el valor 1 si en el mes i trabajé en Roma, 0 en caso contrario.
- Y_i: Variable binaria ∈ {1, 0}. i ∈ {1..n}
Obtiene el valor 1 si en el mes i trabajé en Atenas, 0 en caso contrario.
- Z_i: Variable binaria ∈ {1, 0}. i ∈ {1..n}
Obtiene el valor 1 si en el mes i-1 trabajé en una ciudad, y en el mes i trabaje en la otra. para representar el cuándo me mudé. Si no me mudé, vale 0.

3. Funcion Objetivo
Minimizar el costo total, eso significa que tengo que sumar el costo de operacion si: Estoy en Roma o Estoy en Atenas o Hubo mudanza. 
       n
min (  ∑ [(X_i . R[i]) + (Y_i . A[i]) + (Z_i . C)]  )
      i=1

4. Restricciones
. En el mes 0 no estoy en ningun lado (mas que nada es para el Z_i esto) (2 ecuaciones)
X_0 = 0, Y_0 = 0
. No puedo NO trabajar en un mes. para todo mes, tengo que trabajar en Roma o en Atenas. Si trabaj+e en Roma, 1 > 0, no va a obligar que Y_i sea 1. si no trabaje en roma Y_i >= 1. lo cual la obliga a ser 1. Si no trabaje en Atenas, si o si tengo que trabajar en Roma
∀i∈{1..n}:     X_i + Y_i ≥ 1 - (X_i)
. Si trabajé en el mes i-1 en una ciudad distinta, en el mes i tengo que pagar un costo.
∀i∈{1..n}:     Z_i ≥ X_i - Y_{i-1}
∀i∈{1..n}:     Z_i ≥ Y_i - X_{i-1}

Total de Restricciones: 2 ecuaciones + 3n inecuaciones = 2 + 3n Restricciones.
"""