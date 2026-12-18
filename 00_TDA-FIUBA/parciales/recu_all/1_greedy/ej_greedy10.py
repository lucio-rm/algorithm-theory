"""
--------------------------------------------------------------------------------
[GREEDY T2 - EJERCICIO 10] Supercomputadora y Procesamiento Local (Kleinberg & Tardos)
--------------------------------------------------------------------------------
Un laboratorio tiene n experimentos por correr. Cada experimento i consta de
dos etapas obligatorias y secuenciales:
1. Preprocesamiento: debe correr durante p_i minutos en la unica
   supercomputadora del laboratorio (la supercomputadora solo puede procesar un
   experimento a la vez, sin interrupciones).
2. Simulacion final: apenas termina su preprocesamiento, el experimento pasa a
   su propia computadora personal, donde tarda d_i minutos en finalizar. Como
   cada experimento tiene su propia PC, las simulaciones finales corren en
   paralelo sin interferirse entre si.

El tiempo total de finalizacion del laboratorio es el instante en que termina
el ultimo de los n experimentos. Implementar un algoritmo greedy que determine
el orden en que deben ingresar los experimentos a la supercomputadora para
minimizar el tiempo total de finalizacion.

Indicar y justificar la complejidad del algoritmo. Justificar por que es un
algoritmo Greedy. ¿El algoritmo da siempre la solucion optima? Justificar.

Ejemplo: Con dos experimentos A = (p=2, d=10) y B = (p=4, d=1):
- Orden [A, B]: A termina en 2+10 = 12; B termina en (2+4)+1 = 7 -> total 12.
- Orden [B, A]: B termina en 4+1 = 5; A termina en (4+2)+10 = 16 -> total 16.
Conviene el orden [A, B].

"""

"""
planteo:


"""