package u5

/*

pag 28 - 5.15:
(***) En un árbol binario, dado un nodo con dos hijos, explicar por qué su predecesor en el recorrido inorder no puede tener hijo derecho, y que su sucesor (también, en el recorrido inorder) no puede tener hijo izquierdo.

*/

/*

Explicación que tenés que dar:

Sobre el Predecesor: Por definición del recorrido In-Order, el predecesor de un nodo (que tiene ambos hijos) es el elemento más grande de su subárbol izquierdo. Para encontrarlo, damos un paso hacia el hijo izquierdo y luego bajamos por la rama derecha todo lo que podamos. El nodo donde nos detenemos es el predecesor. Es imposible que este nodo tenga un hijo derecho, porque si lo tuviera, habríamos bajado hacia él (ya que sería aún más grande).

Sobre el Sucesor: Por simetría, el sucesor es el elemento más chico de su subárbol derecho. Para encontrarlo, damos un paso hacia el hijo derecho y bajamos por la rama izquierda hasta el fondo. El nodo donde nos detenemos es el sucesor. Es imposible que tenga un hijo izquierdo, porque de tenerlo, ese hijo sería más chico y habríamos continuado bajando hacia él.

*/
