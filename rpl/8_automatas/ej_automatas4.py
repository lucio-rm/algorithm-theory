"""
Implementar un Autómata Finito No Determinista que acepte las cadenas que cumplan con la expresión regular:
(aab)*(a, aba)*

Como recordatorio:

- El símbolo * indica que el símbolo anterior (o grupo, si está entre paréntesis) puede aparecer tantas veces como sea (puede ser ninguna o muchas) de forma contigua.

Esta expresión acepta todas las cadenas que tengan una cantidad indefinida de aab como inicio, luego puedan tener una cantidad indefinida de a o aba (que pueden estar intercaladas).

Se recomienda el uso del sitio de autómatas (https://www.cs.odu.edu/~zeil/automat/automat.cgi)

Para esto, considerar que existe el TAD/Clase Automata con las siguientes primitivas:

- Automata(): para crear al autómata
- estado(nombre, es_inicial=False, es_final=False): para agregar un nuevo estado. El parámetro es_inicial determina si el nuevo estado es además el estado inicial (si ya había un estado inicial, lanzará una excepción). El parámetro es_final indica si dicho estado es un estado de finalización (False por defecto).
- transicion_estado(nombre1, nombre2, simbolo): agrega la transición de estados para el símbolo indicado. El símbolo "" (cadena vacía, epsilón) se considera como un símbolo especial de "branching" inmediato. Considera que si desde un estado ya hay una transición por medio de un símbolo, y se agrega otro más, entonces se harán ambas transiciones (considerar lo analizado para un AFND).
"""
from automata import Automata

def expresion():
    a = Automata()
    # resolucion del ejercicio
    return a