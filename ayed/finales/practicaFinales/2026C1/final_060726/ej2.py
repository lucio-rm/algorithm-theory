"""
Realizar un seguimiento de aplicar el algoritmo de Dijkstra al grafo del dorso para obtener los caminos mínimos desde el vértice A.
(ver la foto je)
/home/lucio_romero_m/Documents/materias_fiuba/2_año2_Cuatri2/ayed/finales
1erFinalGrafico.jpeg

"""

"""
Dijkstra es nuestra mejor opcion, ya que el grafo es pesado y tiene pesos positivos

Seguimiento:
origen = A.

creo un diccionario de distancia y de padres.
Primero. por cada vertice inicializo en infinito su distancia
ejemplo: distancia de D = inf, distancia de F = infinito.

inicializo la distancia de A (origen) como 0.
inicializo el padre de A como None. y se va a quedar asi (el padre y la distancia de A).

creo un heap de Minimos para despues ir encolando y desencolando vertices y sus pesos

encolo a A (Encolar() y Desencolar() van a costar logN. Desencolar() siempre me va a dar el Vertice con el peso minimo que haya en el heap)

empiezo una iteracion hasta que el heap este vacio. (chequear que este vacio cuesta O(1))

desencolo en el heap, tengo a A.
me fijo en sus adyacentes. tengo a B y a G.

-- me fijo en B.
me fijo en el peso de la arista de A-->B. cuesta 3.
y me pregnto, ¿distancia de A + el peso de la arista (A,B) es menor a la distancia de B?
como B vale infinito, claramente es menor.
. ahora la distancia de B pasa a ser 0 + 3 = 3.
. y pongo como padre de B a A.
. encolo a (B, 3)

-- me fijo en G
me fijo en el peso de la arista de A--->G. cuesta 7.
como distancia de A (0) + peso de la arista (7) es menor a la distancia de G
actualizo.
. distancia de G pasa a ser 0 + 7 = 7.
. pongo como padre de G a A.
. encolo a (G, 7)

termino con los adyacentes de A, como el heap sigue teniendo elementos:
desencolo. sale B, 3 ya que es el minimo.

me fijo en los adyacentes de B (esta solamente C)
-- me fijo en C
me fijo en el peso de la arista B-->C. cuesta 2.
como distancia de B (3) + peso de la arista (2) es menor a infinito (que es la distancia de C en el momento), actualizo la distancia de C
. distancia de C pasa a ser 3 + 2 = 5.
. pongo como padre de C a B.
. encolo a (C, 5)

estado de:
distancias = {
A: 3, B: 3, G: 7, C: 5 , el resto de vertices: infinito
}
padres = {
A: None, B: A, G: A, C: B
}
heap = (C, 5), (G, 7)



termine con los adyacentes de B,
desencolo(), sale C, 5 ya que es el minimo.

me fijo en los adyacentes de C, tengo a D y a E.

--  me fijo en D:
me fijo en el peso de la arista C-->D. cuesta 6.
como distancia de C (5) + peso de la arista (6) es menor a infinito (que es la distancia de D en el momento), actualizo la distancia de D
. distancia de D pasa a ser 5 + 6 = 11.
. pongo como padre de D a C.
. encolo a (D, 11)

-- Me fijo en E:
me fijo en el peso de la arista C-->E. cuesta 1.
como distancia de C (5) + peso de la arista (1) es menor a infinito (que es la distancia de E en el momento), actualizo la distancia de E
. distancia de E pasa a ser 5 + 1 = 6.
. pongo como padre de E a C.
. encolo a (E, 6)

estado de:
    distancias = {
    A: 3, B: 3, G: 7, C: 5, D: 11, E: 6, el resto de vertices: infinito
    }
    padres = {
    A: None, B: A, G: A, C: B, D: C, E: C
    }
    heap = (E, 6), (G, 7), (D, 11)


termine con los adyacentes de C, 
desencolo(), sale E

los adyacentes de E son D y F

--  me fijo en D:
me fijo en el peso de la arista E-->D. cuesta 4.
como distancia de E (6) + peso de la arista (4) es menor a la distancia de D (11), actualizo la distancia de D.
. distancia de D pasa a ser 6 + 4 = 10.
. pongo como padre de D a E.
. encolo a (D, 10) (a D, 11 lo voy a terminar ignorando porque ya consegui un D con menor peso.)

--  me fijo en F:
me fijo en el peso de la arista E-->F. cuesta 8.
como distancia de E (6) + peso de la arista (8) es menor a la distancia de F (infinito), actualizo la distancia de F.
. distancia de F pasa a ser 6 + 8 = 14.
. pongo como padre de F a E.
. encolo a (F, 14) 


estado de:
    distancias = {
    A: 3, B: 3, G: 7, C: 5, D: 10, E: 6, F: 14
    }
    padres = {
    A: None, B: A, G: A, C: B, D: E, E: C, F: E
    }
    heap = (G, 7), (D, 10), (D, 11), (F, 14)
    


termine con los adyacentes de E, 
desencolo(), sale G

los adyacentes de G son D y F

--  me fijo en D:
me fijo en el peso de la arista G-->D. cuesta 2.
como distancia de G (7) + peso de la arista (2) es menor a la distancia de D (10), actualizo la distancia de D.
. distancia de D pasa a ser 7 + 2 = 9.
. pongo como padre de D a G.
. encolo a (D, 9) (a D, 10 lo voy a terminar ignorando porque ya consegui un D con menor peso.)

--  me fijo en F:
me fijo en el peso de la arista G-->F. cuesta 5.
como distancia de G (7) + peso de la arista (5) es menor a la distancia de F (14), actualizo la distancia de F.
. distancia de F pasa a ser 7 + 5 = 12.
. pongo como padre de F a G.
. encolo a (F, 12) 




estado de:
    distancias = {
    A: 3, B: 3, G: 7, C: 5, D: 9, E: 6, F: 12
    }
    padres = {
    A: None, B: A, G: A, C: B, D: G, E: C, F: G
    }
    heap = (D, 9), (D, 10), (D, 11), (F, 12), (F, 14)


termine con los adyacentes de G, 
desencolo(), sale D

los adyacentes de D son G, B, F y C

--  me fijo en G:
me fijo en el peso de la arista D-->G. cuesta 1.
como distancia de D (9) + peso de la arista (1) NO es menor a la distancia de G (7), no actualizo la distancia de G.

--  me fijo en B:
me fijo en el peso de la arista D-->B. cuesta 2.
como distancia de D (9) + peso de la arista (2) NO es menor a la distancia de B (3), no actualizo la distancia de B.

--  me fijo en F:
me fijo en el peso de la arista D-->F. cuesta 2.
como distancia de D (9) + peso de la arista (2) es menor a la distancia de F (12), actualizo la distancia de B.
. distancia de F pasa a ser 9 + 2 = 11.
. pongo como padre de F a D.
. encolo a (F, 11) 

-- me fijo en C:
me fijo en el peso de la arista D-->C. cuesta 1.
como distancia de D (9) + peso de la arista (1) NO es menor a la distancia de C (5), no actualizo la distancia de C.



estado de:
    distancias = {
    A: 3, B: 3, G: 7, C: 5, D: 9, E: 6, F: 11
    }
    padres = {
    A: None, B: A, G: A, C: B, D: G, E: C, F: D
    }
    heap = (F, 11) (F, 12), (F, 14)

termine con los adyacentes de D, 
desencolo(), sale F

los adyacentes de F son E
-- me fijo en C:
me fijo en el peso de la arista F-->E. cuesta 4.
como distancia de F (11) + peso de la arista (4) NO es menor a la distancia de E (6), no actualizo la distancia de E.





estado FINAL de:
    distancias = {
    A: 3, B: 3, G: 7, C: 5, D: 9, E: 6, F: 11
    }
    padres = {
    A: None, B: A, G: A, C: B, D: G, E: C, F: D
    }
    heap = (F, 11) (F, 12), (F, 14)



para encontrar cualquier camino minimo desde 'x' lugar hacia 'z':
haces dijkstra
guardas en un camino (que es una simple lista) z, y te fijas en su padre. lo encolas
y te fijas en el padre de ese que encolaste, y asi hasta llegar a 'x' (vas a llegar porque es el origen) que el padre de 'x' sabes con certeza que es None

invertis el camino y listo, tenes el camino minimo de x a z.


Complejidad O(V + ElogV)
1. Al principio, haces un FOR para poner todos los vertices en infinito. Eso cuesta O(V).
2. Despues entras al while. A lo largo de TODO el algoritmo, el for interno (el de los adyacentes) va a mirar cada arista del grafo exactamente una o dos veces. O sea, ese for en total da E vueltas.
3. Adentro de ese for, vos actualizas la distancia y haces HEAPPUSH (encolar). Encolar en un heap cuesta O(log V) (o log E, que matematicamente es lo mismo aca).
4. Como haces E vueltas, y adentro haces algo que cuesta log V, esa parte cuesta O(E * log V).
5. Sumas el principio y el ciclo: O(V) + O(E log V) = O(V + E log V).
Listo, no hay mas magia que esa.
"""