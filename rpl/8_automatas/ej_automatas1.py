"""
Implementar un Autómata Finito Determinista que describa al Lenguaje que acepta todos las cadenas de 0 y 1s tales que dicho input represente en binario a una potencia de 2.

Para esto, considerar que existe el TAD/Clase Automata con las siguientes primitivas:

- Automata(): para crear al autómata
- estado(nombre, es_inicial=False, es_final=False): para agregar un nuevo estado. El parámetro es_inicial determina si el nuevo estado es además el estado inicial (si ya había un estado inicial, lanzará una excepción). El parámetro es_final indica si dicho estado es un estado de finalización (False por defecto).
- transicion_estado(nombre1, nombre2, simbolo): agrega la transición de estados para el símbolo indicado.

Se recomienda el uso del sitio de autómatas (https://www.cs.odu.edu/~zeil/automat/automat.cgi)

Recordar que lo que recibirá el autómata serán strings (no números). Es un error común poner números para las transiciones, y es sutil y difícil de notar de la salida de error.

"""

from automata import Automata

def automata_potencias_2():
    a = Automata()
    a.estado("Q0", es_inicial=True)
    a.estado("Qpozo")
    a.estado("Q1", es_final=True)

    a.transicion_estado("Q0", "Q0", "0")
    a.transicion_estado("Q0", "Q1", "1")
    a.transicion_estado("Q1", "Q1", "0")
    a.transicion_estado("Q1", "Qpozo", "1") # tiene que reiniciar. o estado_rechazo
    a.transicion_estado("Qpozo", "Qpozo", "0")
    a.transicion_estado("Qpozo", "Qpozo", "1")

    return a