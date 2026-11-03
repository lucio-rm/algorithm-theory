package u5

/*
pag 26 - 5.7:
(***) Se tiene un AVL con números enteros como claves (su función de comparación simplemente compara dichos valores de la forma tradicional). Su estado inicial puede reconstruirse a partir del preorder: 15 - 6 - 4 - 7 - 50 - 23. Hacer el seguimiento de las siguientes inserciones, incluyendo rotaciones intermedias: 71 - 27 - 38 - 19 - 11 - 21 - 24 - 25.


*/

/*

15-6-4-7-50-23

El preorder funciona de este tipo:
primero la raíz, despues todos los nodos de la izquierda, despues todos los de la derecha.
     15
    /  \
   6    50
  / \   /
 4   7 23
REGLA AVL - |h.izq - h.der| <= 1?
|2-2| = 0 <= 1.

rotaciones intermedianas¿
71-27-38-19-11-21-24-25
-
1- 71
     15
    /  \
   6    50
  / \   / \
 4   7 23 71
se inserta al final, siendo hijo derecho de 50.
|2-2| = 0 <= 1
-
2- 27
       15
    /      \
   6        50
  / \       / \
 4   7     23 71
		    \
		    27
se inserta como hijo derecho de 27
|2-3| = 1 <= 1
-
3 - 38
       15
    /      \
   6        50
  / \       / \
 4   7     23 71
		    \
		    27
		 	 \
			  38
|2-4| = 2 <= 1 NO, NO ESTA BALANCEADO.
se inserta como hijo derecho del 27
Es un caso DER-DER. La solución es una Rotación Simple a la Izquierda sobre el 23.
El 27 sube y el 23 baja a su izquierda.
	 15
    /  \
   6    50
  / \   / \
 4   7 27 71
      /  \
     23  38
Balanceado.
4- 19
	 15
    /  \
   6    50
  / \   / \
 4   7 27 71
      /  \
     23  38
	/
   19
se inserta como hijo izquierdo de 23. queda desbalanceado nuevamente.
19 - 0-0 <= 1
23 - 1-0 <= 1
27 - 2-1 <= 1
50 - 3-1 > 1. Balanceo a partir del 50, el problema vino de la rama IZQ, y de 27 la rama mas pesada fue la IZQ tambien. uso IZQ IZQ.
de:
	 z
	/ \
   y   a3
  / \
 x   a2
/
a1
siendo z = 50, y = 27 , x = 23, a1 = 19, a2 = 38, a3 = 71
a:
	   y
	/     \
   x       z
  /       / \
 a1      a2 a3
queda como:
	 	  15
    / 		 	\
   6    	 	27
  / \  		 / 		\
 4   7 		23 		50
      	   /  	   /  \
     	  19      38  71
15 : |2 - 3| = 1 <= 1. BALANCEADO.
-
5- 11 (queda: 21-24-25)
	 	  15
    / 		 	\
   6    	 	27
  / \  		 / 		\
 4   7 		23 		50
      \	   /  	   /  \
      11  19      38  71
se inserta como hijo derecho de 7.
11: |0-0| = 0 <= 1
7: |0-1| = 1 <= 1
6: |1-2| = 1 <= 1
15: |3-3| = 0 <= 1
-
6- 21 (queda: 24-25)
	 	  15
    / 		 	\
   6    	 	27
  / \  		 / 		\
 4   7 		23 		50
      \	   /  	   /  \
      11  19      38  71
	       \
		   21
se inserta como hijo derecho de 19.
calculo diferencias:
21: |0-0| = 0 <= 1
19: |0-1| = 1 <= 1
23: |2-0| = 2 > 1. Hay que balancear a partir del 23. el problema esta en su nodo de IZQ, y de ese el peso esta en la hoja DER. Uso la rotación IZQ-DER
de:
	z
   /
  y
   \
    x
siendo z = 23, y = 19, x = 21
a:
	z
   /
  x
 /
y
23 tiene que seguir balanceandose, pero ahora de modo ROTACION IZQ-IZQ.
de:
	z
   /
  y
 /
x
siendo z = 23, y = 21, x = 19
a:
   y
  / \
 x   z
	 	  15
    / 		 	\
   6    	 	27
  / \  		 / 		\
 4   7 		21 		50
      \	   /  \	   /  \
      11  19  23  38  71
h:
19: |0-0| = 0 <= 1 (lo mismo 23)
21: |1-1| = 0 <= 1
27: |2-2| = 0 <= 1
15: |3-3| = 0 <= 1
-
7- 24 (queda: 25)
	 	  15
    / 		 	\
   6    	 	27
  / \  		 / 		\
 4   7 		21 		50
      \	   /  \	   /  \
      11  19  23  38  71
	           \
			   24
se inserta como hijo derecho de 21. calcluo las diferencias de altura.
25: |0-0| = 0 <= 1
21: |0-1| = 1 <= 1
23: |1-2| = 1 <= 1
27: |3-2| = 1 <= 1
15: |3-4| = 1 <= 1
Esta balanceado.
-
8- 25
	 	  15
    / 		 	\
   6    	 	27
  / \  		 / 		\
 4   7 		21 		50
      \	   /  \	   /  \
      11  19  23  38  71
	           \
			   24
			    \
				25
inserto 25 como hijo derecho de 24, no puedo ponerlo como hijo izquierdo de 38 porque 25 < 27 y no cumpliría la condicion de árbol izquierdista.
25: |0-0| = 0 <= 1
24: |0-1| = 1 <= 1
23: |0-2| = 2 > 1. HAY QUE BALANCEAR, el problema viene de los dos nodos de la DER. Uso la Rotación DER-DER.
de:
	z
     \
      y
       \
	    x
siendo z = 23, y = 24, x = 25
a:
   y
  / \
 z   x
	 	  15
    / 		 	\
   6    	 	27
  / \  		 / 		\
 4   7 		21 		50
      \	   /  \	   /  \
      11  19  24  38  71
	          / \
			 23 25
calculo las diferencias de altura:
23: |0-0| = 0 <= 1 (lo mismo con 25)
24: |1-1| = 0 <= 1
21: |1-2| = 1 <= 1
27: |3-2| = 1 <= 1
15: |3-4| = 1 <= 1



El AVL esta felizmente balanceado.











*/
