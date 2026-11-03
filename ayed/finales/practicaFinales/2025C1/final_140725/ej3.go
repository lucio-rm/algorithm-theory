package final140725

/*
Enunciado ejercicio 3:

Analizar y explicar qué características debe tener un algoritmo de División y Conquista para que su complejidad sea O(logn).



*/

/*
planteo:
como un algoritmo D&Q se puede analizar con el Teorema Maestro, voy a hacer eso y voy a explicar que solo puede llegar a logn si logB(A) = C, y C (o logB(A)) son igual a 0. asi O(n^Clogn) pasa a ser O(logn).
explico que es A, B y C y listo, no?
tal vez puedo poner como ejemplo una busqueda binaria y listo, que se que es logn
*/

/*
Un algoritmo de División y Conquista, para que su complejidad sea O(logn), tiene que cumplir ciertos requisitos de la implementación que pueden ser explicados fácilmente con el Teorema Maestro. (aclaro, puedo usar el Teorema Maestro porque el algoritmo de D&Q me lo permite. voy a usar la versión simplificada).

Teorema Maestro: T(n) = A.T(n/B) + O(n^C).
Lo que usamos para llegar a la complejidad O(logn), y lo que vamos a buscar en el algoritmo es que:

. como la ecuacion de recurrencia, si llega a ser logB(A) = C, va a tender a O(n^Clogn). y si ponemos como obligatorio hacer de logB(A) = C = 0, la complejidad queda como O(logn).

ahora, como carecterísticas del algoritmo para llegar a esa ecuacion y esos valores:
A < B && A = 1, por lo que:
- A: cantidad de llamados recursivos = que sea 1 solo. que en el algoritmo cuando conquiste y llame recursivamente, sea si o si 1 sola vez. al ser 1 sola vez, para cualquier valor de B siempre va a dar exactamente 0.
- B: en cuánto se parte el problema = que sea más de 1 vez. para que sea mayor a A, alcanza con partir el problema 2 veces. que el algoritmo cumpla con las características y pueda partirlo en 2 (o en las que quiera, pero que si o si sea mayor a 1).
- C: el costo de todo lo que no es recursivo = estrictamente 0. No puede valer más, sino no cumple con la condición y no va a llegar a valer O(logn). una de las carecterísticas del algoritmo es que use todo constante (O(1)) asi el costo de C va a valer 0.



*/
