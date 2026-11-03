package extraPremium

/*
ejercicio 7: Seguimiento Teórico (Reconstruccion y AVL)
a) Reconstruir en papel el Arbol Binario sabiendo que sus recorridos arrojan los siguientes resultados:
Pre-order: 20, 10, 5, 15, 30, 25, 35
In-order: 5, 10, 15, 20, 25, 30, 35
b) Asumiendo que el arbol reconstruido en el punto (a) es un AVL valido, realizar el seguimiento grafico de insertar los elementos 40 y luego 45. Mostrar la o las rotaciones resultantes indicando si son simples o dobles.
*/

/*
preorder[0] siempre es la raiz.
			20
		   /  \
		 10   30
		 /\   /\
		5 15 25 35
cumple el preorder (yo-izq-der) pedido y el inorder (izq - yo - der).
cumple con las propiedades del AVL (cumple las propiedades del ABB y):
altura del hijo izquierdo - altura del hijo derecho es menorigual a 1.
5: |0 - 0| = 0, 0 <= 1.
10: |1 - 1| = 0, 0 <= 1.
20: |2 - 2| = 0, 0 <= 1.


- inserto 40: (se inserta sin romper las propiedades del ABB: nodoIzq <= padre <= hijoDer)
			20
		   /  \
		 10   30
		 /\   /\
		5 15 25 35
				 \
				 40
analizo propiedad AVL a ver si rompe.
40: |0-0| = 0, 0 <= 1
35: |0-1| = 1, 1 <= 1
30: |1-2| = 1, 1 <= 1
20: |2-3| = 1, 1 <= 1

todo ok.


- inserto 45:
			20
		   /  \
		 10   30
		 /\   /\
		5 15 25 35
				 \
				 40
				  \
				  45

averiguo propiedad AVL.
45: |0-0| = 0, 0 <= 1
40: |0-1| = 1, 1 <= 1
35: |0-2| = 2, 2 > 1. Rompe propiedad. viene del hijo DERecho de 35, y de ese mismo, viene de su rama DERecha.
uso Rotacion DER-DER: (es una rotacion simple)
	x
	 \
	  y
	   \
	    z
eso pasa a:
	y
   / \
  x   z
siendo x = 35, y = 40, z = 45.

Arbol Final:
			20
		   /  \
		 10   30
		 /\   / \
		5 15 25 40
				/ \
			   35 45

analizo por ultima vez la propiedad , a ver si es necesario aplicar otra rotación.

45: |0-0| = 0, 0 <= 1
40: |1-1| = 0, 0 <= 1
30: |1-2| = 1, 1 <= 1
20: |2-3| = 1, 1 <= 1.
Cumple con la propiedad. todo ok.


- Si para llegar al nuevo elemento hiciste Derecha -> Derecha: Es una linea recta. Corresponde ROTACION SIMPLE (hacia la izquierda).

- Si para llegar al nuevo elemento hiciste Izquierda -> Izquierda: Es una linea recta. Corresponde ROTACION SIMPLE (hacia la derecha).

- Si para llegar hiciste Izquierda -> Derecha: Es un "codo" o "zig-zag". Corresponde ROTACION DOBLE (primero simple a la izq en el hijo, luego simple a la der en el padre roto).

- Si para llegar hiciste Derecha -> Izquierda: Es un codo. Corresponde ROTACION DOBLE (primero simple a la der en el hijo, luego simple a la izq en el padre).

*/
