package u5

/*
pag 28 - 5.14:
(***) Determinar cómo es el Árbol cuyo pre order es EURMAONDVSZT, e in order es MRAUOZSVDNET, e indicar su recorrido post order.

*/

/*
Nos dan:

Pre-order (Raíz, Izq, Der): E U R M A O N D V S Z T

In-order (Izq, Raíz, Der): M R A U O Z S V D N E T

Paso a paso de cómo se deduce:

El primer elemento del Pre-order es siempre la raíz absoluta: E.

Buscamos la E en el In-order. Todo lo que está a su izquierda (M R A U O Z S V D N) es la rama izquierda del árbol. Todo lo que está a su derecha (T) es la rama derecha.

Hacemos lo mismo con la rama izquierda. En el Pre-order, lo que le sigue a la E es la U. Entonces U es la raíz de la rama izquierda.

Buscamos la U en el In-order de esa rama (M R A | U | O Z S V D N). Su rama izquierda es M R A y su derecha es O Z S V D N.

Si seguís este proceso sistemáticamente, dibujás este árbol:

Plaintext
            E
           / \
          U   T
         / \
        R   O
       / \   \
      M   A   N
             /
            D
           /
          V
         /
        S
       /
      Z
El enunciado te pide el recorrido Post-order (Izquierda, Derecha, Raíz) de este árbol.
Respuesta Final (Post-order): M A R Z S V D N O U T E


*/
