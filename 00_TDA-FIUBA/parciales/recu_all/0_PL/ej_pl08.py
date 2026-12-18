"""
--------------------------------------------------------------------------------
[EJERCICIO 8] Interval Scheduling en M Aulas Equilibradas
--------------------------------------------------------------------------------
Consideremos una variante del problema de Interval Scheduling visto en clase.
Tenemos un conjunto de n charlas (cada charla i tiene un horario de inicio s_i,
un horario de fin f_i y una duracion d_i = f_i - s_i) y exactamente m aulas
disponibles para dictarlas.

A diferencia de la version clasica, aqui se deben dictar TODAS las charlas,
asignando cada charla a exactamente un aula de modo que en una misma aula no
haya dos charlas que se solapen. Pueden asumir que existe una funcion
solapamientos(i) que devuelve el conjunto de charlas que se solapan con la
charla i, y pueden usarla en el modelo.

El objetivo es minimizar el tiempo total de ocupacion (suma de duraciones de
las charlas asignadas) del aula que mas tiempo quede ocupada. Ademas, para no
sobrecargar el mantenimiento de un aula respecto de otra, la diferencia entre
el tiempo total de ocupacion del aula mas usada y el del aula menos usada no
puede superar una constante U.

Implementar un modelo de programacion lineal que resuelva este problema.
Indicar la cantidad de inecuaciones definidas en el modelo.

"""
"""
planteo:

1. Datos y Constantes

- n charlas
    - cada charla i con un 
        . s_i: inicio 
        . f_i: horario de fin
        . d_i: duracion (f_i - s_i = d_i)
    - solapamientos(i): devuelve el conjunto de charlas que se solapan con la charla i
- m aulas
- U: constante de la cual la diferencia entre el tiempo total de ocupacion del aula mas usada y del aula menos usada no puede superar.

~ minimizar el tiempo total de ocupacion (la suma de duraciones de las charlas asignadas) del aula que mas tiempo quede ocupada.


2. Variables

X_i_m: variable binaria ∈ {1, 0}, i ∈ [1, n] , m ∈ [1, m]
Obtiene el valor 1 si la charla i se realizo en el aula m, 0 en caso contrario.
A: variable entera ∈ R
Va a representar el aula que más tiempo quede ocupada.
B: variable entera ∈ R
Va a representar el aula que menos tiempo quede ocupada.


3. Funcion Objetivo
El objetivo va a ser minimizar el tiempo total de ocupacion (la suma de duraciones) de las charlas que se den en el aula que mas tiempo quede ocupada.
min A


4. Restricciones
. el aula que mas tiempo quede ocupada va a terminar siendo la sumatoria de todas las aulas que tengan mas charlas.
blablalab

big m solapamientos

A-B <= U

todo menorigual a A
todo mayorigual a B
.


total de restricciones = j ecuaciones + i.j inecuaciones + i ecuaciones = i+j+i.j restricciones.
"""
