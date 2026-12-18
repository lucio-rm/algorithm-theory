"""
Implementar un algoritmo que "acepte" el mismo lenguaje que el siguiente Autómata Finito Determinista.
Es decir, implementar una función es_parte_lenguaje que reciba una cadena y devuelva True si la cadena forma del lenguaje del siguiente autómata. La función debe ejecutar en tiempo constante. Se garantiza que la cadena solamente contiene como posibles símbolos a, b y c.

El mismo está definido en la página recomendada con el siguiente link directo: https://www.cs.odu.edu/~zeil/automat/automat.cgi?saved=1&lang=eyJzcGVjaWZpY2F0aW9uIjoiYXV0b21hdG9uRkEiLCJjcmVhdGVkQnkiOiJBbm9ueW1vdXMiLCJwcm9ibGVtSUQiOiIiLCJ1bmxvY2vGDHN0YXRlcyI6W3sibGFiZWwiOiJxMCIsImluaXRpYWwiOnRydWUsImZpbsQNZmFsc2UsIngiOjEzNiwieSI6MTQzfSzLPDHMPMcv0T0yNzTGPTM5zT0y2j3mAId4Ijo0MDfHeTDNPDPfecZ5OS40NzE4MDc2NDIwMTQ3NsZMMzc4LjU4NDU3NzA3Mzk1NTfNWjTfWsZaNDMuNjA5MTQ2MzE4ODI1NcVZMjkxLjE2ODc3MjE1Njg0MM5ZNdpZ6gDvMzPFSjM3Mi4yNjQ2MTg4OTDEAjV9XSwidHJhbnNp5AIM5gHDZnJvbegBwnRv6AGQyHFhIsR%2FyCTEGsYk5AF3yCRjzSTEGtIkYVxuYlxuzirKTuQA1sgqYtck5AFT9gCW6gC65AHRyUjQb8Qd3yfOJ9pyxBr%2FALrFGt9vziffb9FLzkjKJM9IXX0%3D

(grafico con los 5 nodos, etc etc)

"""
"""
planteo:

. tengo que cubrir todos los casos
Casos base:
tamanio = 2
    . a-c -> True
    . a-b -> True
    . _ -> False
tamanio < 2
    . _ -> False --> impossible
tamanio > 2
    . if c[0] == a && c[1] == c:
        . _ -> True --> si los primeros dos son a y c, True sin importar nada
    . if c[-1] == b && c[-2] == a:
        . _ -> True --> si los ultimos dos son b(ult) y a(ante_ult), Truse sin importar nada

"""
def es_parte_lenguaje(cadena):
    if not cadena:
        return False
    
    tamanio = len(cadena)

    if tamanio < 2:
        return False
    else:
        if cadena[0] == "a" and cadena[1] == "c":
            return True
        elif cadena[-1] == "b" and cadena[-2] == "a":
            return True
    
    return False