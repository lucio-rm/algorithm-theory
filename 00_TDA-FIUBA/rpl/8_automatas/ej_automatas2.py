"""
Implementar un Autómata Finito Determinista que describa al Lenguaje que acepta todos las cadenas de 0 y 1s tales que tienen una cantidad par tanto de 0s como de 1s.

Para esto, considerar que existe el TAD/Clase Automata con las siguientes primitivas:

- Automata(): para crear al autómata
- estado(nombre, es_inicial=False, es_final=False): para agregar un nuevo estado. El parámetro es_inicial determina si el nuevo estado es además el estado inicial (si ya había un estado inicial, lanzará una excepción). El parámetro es_final indica si dicho estado es un estado de finalización (False por defecto).
- transicion_estado(nombre1, nombre2, simbolo): agrega la transición de estados para el símbolo indicado.

Se recomienda el uso del sitio de autómatas (https://www.cs.odu.edu/~zeil/automat/automat.cgi)

Recordar que lo que recibirá el autómata serán strings (no números). Es un error común poner números para las transiciones, y es sutil y difícil de notar de la salida de error.
"""

from automata import Automata

def automata_pares_1y0():
    a = Automata()
    
    a.estado("PP", es_inicial=True, es_final=True) # 0 par, 1 par
    a.estado("PI") # 0 par, 1 impar
    a.estado("IP") # 0 impar, 1 par
    a.estado("II") # 0 impar, 1 impar
    #nashe
    a.transicion_estado("PP", "IP", "0")
    a.transicion_estado("PP", "PI", "1")
    a.transicion_estado("IP", "PP", "0")
    a.transicion_estado("IP", "II", "1")
    a.transicion_estado("PI", "II", "0")
    a.transicion_estado("PI", "PP", "1")
    a.transicion_estado("II", "PI", "0")
    a.transicion_estado("II", "IP", "1")
    
    return a

