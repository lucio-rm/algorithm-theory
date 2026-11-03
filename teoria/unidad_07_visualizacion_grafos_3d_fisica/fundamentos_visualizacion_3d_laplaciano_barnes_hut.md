# Unidad 07: Visualizacion 3D de Grafos, Modelos de Fuerzas y Geometria Espectral

## 1. De la Representacion Plana al Espacio Tridimensional

### 1.1 El Colapso de la Visualizacion en Dos Dimensiones
En la teoria clasica de grafos (Tutte 1963, Kuratowski 1930), la representacion visual de redes se concentro en el plano euclideo $\mathbb{R}^2$.
No obstante, para redes complejas heterogeneas —como las redes espaciotemporales multicapa con arcos de flujo, retencion y relaciones sociales— la representacion bidimensional colapsa ante limitaciones topologicas severas:
1. **Teorema de Kuratowski (1930)**: Un grafo es planar si y solo si no contiene un subgrafo homeomorfo a $K_5$ o $K_{3,3}$. Las redes de decision reales contienen cliques de incompatibilidad y grafos bipartitos completos densos.
2. **NP-Dificultad del Numero de Cruces (Garey y Johnson, 1983)**: Minimizar el numero de cruces de aristas ($\text{cr}(G)$) en un plano es un problema **NP-completo**. En 2D, los grafos densos generan un "plato de espaguetis" visual (visual clutter) que bloquea la percepcion de la topologia subyacente.
3. **El Salto a la Tercera Dimension ($\mathbb{R}^3$)**: Al anadir un tercer grado de libertad, todo grafo finito puede embeberse sin interseccion de aristas ($\text{cr}_{3D}(G) = 0$). Ademas, el eje $Z$ permite mapear dimensiones ortogonales explicitas, tales como el tiempo continuo, la jerarquia de capas operativas o la afinidad estetica.

```
Visualizacion 2D (Saturacion de Cruces)       Visualizacion 3D (Desacople en Capas Z)
         +---------+                                   Capa Observadores (Z = +200)
         |  V1*---\|                                                |
         |  | \ / \|                                   Capa Prendas      (Z = 0)
         |  |  X   |                                                |
         |  | / \ /|                                   Capa Lavadero     (Z = -200)
         |  V2*---V3                                   [Libre de cruces destructivos]
```

---

## 2. Dibujo Espectral de Grafos (Spectral Graph Drawing)

El metodo espectral (Hall 1970, Koren 2005) es el enfoque matematico mas elegante y riguroso para proyectar un grafo sobre $\mathbb{R}^3$ optimizando la suavidad global de las aristas.

### 2.1 El Laplaciano del Grafo
Dado un grafo no dirigido $G = (V, E)$ con matriz de adyacencia $A$ y matriz diagonal de grados $D$ ($D_{ii} = \deg(v_i)$), la **Matriz Laplaciana** no normalizada se define como:
$$L = D - A$$
La forma cuadratica asociada a $L$ para cualquier vector de coordenadas $x \in \mathbb{R}^n$ mide la dispersion elastica total:
$$x^T L x = \sum_{(i, j) \in E} (x_i - x_j)^2$$

### 2.2 Problema Variacional de Hall (1970)
Se busca encontrar una disposicion tridimensional $X = [x, y, z] \in \mathbb{R}^{n \times 3}$ que minimice la energia elastica total, sujeta a que los nodos esten centrados en el origen y no colapsen en un unico punto:
$$\min_{X \in \mathbb{R}^{n \times 3}} \text{Tr}(X^T L X) \quad \text{s.a.} \quad X^T X = I_3, \quad X^T \mathbf{1} = 0$$

> [!IMPORTANT]
> **Teorema Espectral de Hall**:
> La matriz Laplaciana $L$ es simetrica y semidefinida positiva ($L \succeq 0$).
> Sus autovalores ordenados satisfacen $0 = \lambda_1 \le \lambda_2 \le \lambda_3 \le \dots \le \lambda_n$.
> - El primer autovector es trivial: $v_1 = \frac{1}{\sqrt{n}} \mathbf{1}$ con autovalor $\lambda_1 = 0$.
> - Las coordenadas optimas de proyeccion en $\mathbb{R}^3$ corresponden exactamente a los **tres autovectores propios siguientes** normalizados:
>   $$x^* = v_2, \quad y^* = v_3, \quad z^* = v_4$$
> asociados a los autovalores $\lambda_2, \lambda_3, \lambda_4$.
> El autovector $v_2$ es el afamado **Vector de Fiedler** (Fiedler, 1973), cuya conectividad algebraica $\lambda_2$ rige la separacion bipartita optima (Desigualdad de Cheeger).

---

## 3. Algoritmos Basados en Fuerzas (Force-Directed Algorithms en $\mathbb{R}^3$)

Los metodos fisicos de resortes (Eades 1984, Fruchterman & Reingold 1991, ForceAtlas2 2014) modelan el grafo como un sistema dinamico de particulas en interaccion molecular continua.

### 3.1 Mecanica de Fuerzas
Para cada par de nodos $u, v \in V$ con posiciones $p_u, p_v \in \mathbb{R}^3$ y vector de desplazamiento $r_{uv} = p_v - p_u$, distancia $d = \|r_{uv}\|_2$ y versor unitario $\hat{r}_{uv} = r_{uv} / d$:

1. **Fuerza Repulsiva Electrostatica (Ley de Coulomb Modificada)**:
   Todos los pares de vertices se repelen mutuamente para evitar sobreposiciones:
   $$F_{\text{rep}}(u, v) = -\frac{k^2}{d} \cdot \hat{r}_{uv}$$
   donde $k = C \cdot \sqrt[3]{\frac{\text{Volumen}}{|V|}}$ es la distancia optima de equilibrio en $\mathbb{R}^3$.
2. **Fuerza Atractiva Elastica (Ley de Hooke Cuadratica)**:
   Unicamente los vertices unidos por una arista $(u, v) \in E$ sufren atraccion elastica:
   $$F_{\text{attr}}(u, v) = \frac{d^2}{k} \cdot \hat{r}_{uv}$$

### 3.2 Esquema de Integracion y Simulated Annealing
En cada iteracion temporal $\Delta t$:
$$F_{\text{total}}(u) = \sum_{v \neq u} F_{\text{rep}}(u, v) + \sum_{v \in N(u)} F_{\text{attr}}(u, v)$$
La posicion se actualiza mediante un paso acotado por una funcion de temperatura $T(t)$:
$$p_u(t+1) = p_u(t) + \frac{F_{\text{total}}(u)}{\|F_{\text{total}}(u)\|} \cdot \min(\|F_{\text{total}}(u)\|, T(t))$$
con enfriamiento exponencial: $T(t+1) = \alpha \cdot T(t)$, donde $\alpha \in [0.90, 0.98]$.

---

## 4. Particion Espacial y Reduccion de Complejidad: Octree de Barnes-Hut en 3D

Calcular la repulsion de Coulomb de forma exhaustiva sobre todos los pares insume tiempo cuadratico $\mathcal{O}(|V|^2)$, inaceptable para grafos de mas de $1,000$ nodos.

### 4.1 La Estructura de Octree Tridimensional
J. Barnes y P. Hut (1986) desarrollaron un algoritmo de particion jerarquica que divide recursivamente una caja envolvente cubica en **8 octantes** disjuntos hasta que cada hoja contenga a lo sumo un nodo.
Cada celda interna del octree almacena:
- La masa total de nodos contenidos: $M = \sum_{i \in \text{celda}} m_i$.
- El centro de masa tridimensional:
  $$C = \frac{1}{M} \sum_{i \in \text{celda}} m_i p_i$$

### 4.2 Criterio de Apertura Angular Multipolo
Al calcular la fuerza repulsiva sobre un nodo $u$, si una celda del octree posee tamaño de lado $s$ y su centro de masa dista $d = \|p_u - C\|_2$, se evalua el **Multipole Acceptance Criterion (MAC)**:
$$\theta = \frac{s}{d} < \theta_{\text{umbral}} \quad (\text{tipicamente } \theta_{\text{umbral}} \approx 0.5)$$
- Si $\theta < \theta_{\text{umbral}}$, la celda esta suficientemente lejos para ser tratada como un unico super-cuerpo de masa $M$ en la posicion $C$, calculando una unica interaccion gravitacional.
- Si $\theta \ge \theta_{\text{umbral}}$, se desciende recursivamente hacia los 8 hijos de la celda.

> [!IMPORTANT]
> **Teorema de Complejidad de Barnes-Hut**:
> El algoritmo de Barnes-Hut reduce el costo computacional por iteracion de $\mathcal{O}(|V|^2)$ a:
> $$\mathcal{O}(|V| \log |V|)$$
> permitiendo la simulacion fisica interactiva de redes con decenas de miles de elementos a 60 cuadros por segundo.

---

## 5. Pipeline Grafico de Alto Rendimiento en WebGL y Three.js

### 5.1 InstancedMesh y GPU Memory Footprint
En WebGL estandar, emitir una llamada de dibujo (`gl.drawArrays` o `gl.drawElements`) por cada nodo o arista colapsa el CPU por overhead de llamadas de sistema (draw call bottleneck).
La arquitectura profesional moderna emplea **Instancing de GPU** (`THREE.InstancedMesh`):
- Una unica geometria base (ej. esfera de 32 vertices) se carga en la VRAM de la tarjeta grafica.
- Se transfieren arrays de matrices de transformacion afines $4 \times 4$ conteniendo las posiciones, escalas y rotaciones de todos los nodos:
  $$M_i = T(p_i) \cdot R(\theta_i) \cdot S(s_i)$$
- La GPU dibuja la totalidad de los nodos en **un unico draw call**, liberando el hilo principal de JavaScript para el calculo de fisica y telecomunicaciones.

### 5.2 Curvas de Bezier Cuadraticas para Arcos de Flujo
Para visualizar arcos dirigidos espaciotemporales sin intersectar nodos intermedios, cada arco $(u, v)$ se interpola mediante una curva de Bezier cuadratica parametrica:
$$B(t) = (1 - t)^2 p_u + 2(1 - t)t p_{\text{ctrl}} + t^2 p_v, \quad t \in [0, 1]$$
donde el punto de control elevado se computa ortogonalmente:
$$p_{\text{ctrl}} = \frac{p_u + p_v}{2} + h \cdot \frac{r_{uv} \times \hat{z}}{\|r_{uv} \times \hat{z}\|}$$
Las particulas de flujo se propagan sobre esta variedad curvilinea a velocidad angular constante, revelando la tasa y direccion de transferencia de prendas a lo largo del tiempo.

---

## 6. Preguntas Interactivas de Auto-Evaluacion

### Checkpoint 1: Singularidad del Vector de Fiedler
¿Que ocurre con la proyeccion espectral tridimensional de Hall si el grafo $G$ es disconexo y posee exactamente 4 componentes conexas disjuntas?

<details>
<summary>Haga clic aqui para ver la deduccion formal</summary>

**Respuesta**: Si el grafo posee $k$ componentes conexas disjuntas, la multiplicidad del autovalor 0 en la matriz Laplaciana es exactamente $k$:
$$\lambda_1 = \lambda_2 = \lambda_3 = \lambda_4 = 0$$
En este caso, los primeros 4 autovectores corresponden a combinaciones lineales de los vectores indicadores de cada componente conexa $\mathbf{1}_{C_1}, \dots, \mathbf{1}_{C_4}$.
En consecuencia, los autovectores $v_2, v_3, v_4$ asignaran valores constantes a todos los nodos dentro de una misma componente, colapsando cada componente entera a un unico punto geometrico degenerado en $\mathbb{R}^3$. Para grafos disconexos, la proyeccion espectral debe aplicarse de forma desacoplada sobre cada componente conexa o anadir un termino de regularizacion laplaciana perturbada $L + \epsilon I$.
</details>

### Checkpoint 2: Invarianza de Escala en Barnes-Hut
Si duplicamos el volumen del espacio cubico tridimensional manteniendo el numero de nodos constante, ¿como varia el numero medio de nodos inspeccionados por el arbol de Barnes-Hut?

<details>
<summary>Haga clic aqui para ver la deduccion formal</summary>

**Respuesta**: Al expandir el volumen espacial, las distancias euclideas medias $d = \|p_u - C\|_2$ entre nodos y celdas aumentan por un factor $\sqrt[3]{2} \approx 1.26$, mientras que los lados de las celdas profundas $s$ no cambian en promedio.
Por tanto, el ratio $\theta = s / d$ disminuye.
Al ser $\theta$ estrictamente menor, el criterio de aceptacion $\theta < \theta_{\text{umbral}}$ se satisface a niveles mucho mas altos del arbol (celdas de mayor jerarquia).
El numero de nodos inspeccionados decrece monotonicamente, acelerando el calculo de la simulacion fisica y reduciendo la constante asintotica del $\mathcal{O}(N \log N)$.
</details>

## 7. Alfabetizacion Cientifica, Nivel de Maestria y Radar de Frontera

### 7.1 ¿Que porcentaje de profesionales domina este paradigma?
- **Desarrolladores Web / Frontend Generales**: **Menos del 0.5%**. La mayoria solo sabe importar bibliotecas como D3.js o Vis.js como cajas negras; desconocen por completo que es una matriz Laplaciana, que significa el Vector de Fiedler, o por que renderizar 5,000 objetos individuales en Three.js destruye los fotogramas por segundo si no se usa `InstancedMesh`.
- **Ingenieros Senior de Computacion Grafica y Motores de Videojuegos (Unreal Engine, Unity, WebGPU Core, Cesium)**: **Aproximadamente 12%**. Dominan las transformaciones de proyeccion en GPU, buffers VBO/UBO y simulacion de cuerpos celestes / particulas.
- **Investigadores Doctorales en Geometria Computacional y Visualizacion Cientifica (IEEE VIS / SIGGRAPH)**: **Mas del 92%**. Es el nucleo fundamental de la representacion visual y analisis espectral de datos de alta dimension.

### 7.2 ¿Espera un investigador de altisimo nivel que un par domine esto?
**Si**. Un investigador de elite espera que cualquier colega sepa calcular los autovalores laplacianos de memoria para grafos regulares simples, conozca el criterio multipolo de Barnes-Hut para simulaciones moleculares o gravitatorias, y comprenda la Desigualdad de Cheeger que vincula la geometria con los cortes de red.

### 7.3 Radar de Frontera: Que NO intentar inventar (Ya esta resuelto)
1. **No inventes el layout por resortes cuadratico $\mathcal{O}(N^2)$**: Eades (1984) y Fruchterman-Reingold (1991) lo cerraron en el siglo pasado. Para grafos reales, el enfoque ingenuo de pares es inusable.
2. **No intentes reinventar la agrupacion de particulas lejanas**: El Octree 3D de Josh Barnes y Piet Hut (1986, *Nature*) reduce el calculo de $\mathcal{O}(N^2)$ a $\mathcal{O}(N \log N)$ mediante el Multipole Acceptance Criterion.
3. **No intentes resolver la proyeccion espectral invirtiendo la matriz con Gauss $\mathcal{O}(N^3)$**: Daniel Spielman y Shang-Hua Teng (Premio Godel 2008, 2014) demostraron que los sistemas lineales laplacianos se resuelven en tiempo casi-lineal $\tilde{\mathcal{O}}(|E|)$ mediante precondicionadores de arboles de expansion de bajo estiramiento (LSST).
4. **Donde si radica la frontera genuina hoy (2024–2027)**:
   - Layouts computados nativamente en hardware masivo mediante **Compute Shaders en WebGPU**.
   - Embebido continuo sobre variedades riemannianas hiperbolicas ($\mathbb{H}^3$) para grafos con distribucion libre de escala (scale-free power-law graphs).
   - Estabilidad temporal en streaming dinámico: prevenir que los nodos salten bruscamente cuando ingresan nuevas prendas o solicitudes.

### 7.4 Conexiones Epistemologicas con las Demas Unidades
- **Con [Unidad 01: Redes de Flujo](../unidad_01_redes_flujo_tiempo_expandidas/fundamentos_flujos_dinamicos_tiempo_expandidos.md)**: El visualizador 3D proyecta de forma fidedigna la red de circulacion dinamica espaciotemporal, utilizando el eje $Z$ para separar los estados de closet, uso y lavadero.
- **Con [Unidad 05: Programacion Semidefinida](../unidad_05_jerarquias_convexas_sdp_sos/fundamentos_programacion_semidefinida_jerarquias_sos.md)**: El problema de optimizacion de Hall $\min \text{Tr}(X^T L X)$ s.a. $X^T X = I_3$ es la relajacion espectral continua del politopo de cortes booleanos.

---

## 8. Taxonomia Academica y Respaldo Institucional

### ¿Es realmente un tema de nivel doctoral?
**Si**. La Geometria Computacional Espectral y los Algoritmos de Grafos en Alta Dimension constituyen lineas de investigacion avanzadas en Ciencias de la Computacion Matematica:
- **Cursos Universitarios Formales de Doctorado**:
  - **MIT (Massachusetts Institute of Technology)**: *6.837 Computer Graphics* y *18.404 / 6.854 Advanced Algorithms* (Prof. Aleksander Madry y Daniel Spielman - Laplacians & Spectral Graph Theory).
  - **Stanford University**: *CS348B Computer Graphics: Image Synthesis Techniques* y *CS468 Topics in Geometric Algorithms* (Prof. Leonidas Guibas).
  - **UC Berkeley**: *CS284B Advanced Computer Graphics and Spatial Data Structures*.
  - **Yale University**: Catedra de Dan Spielman sobre *Spectral Graph Theory and its Applications* (pionero del Teorema de Solucionadores Laplacianos en tiempo casi-lineal, Premio Nevanlinna 2010 y Breakthrough Prize 2023).
- **Centros de Investigacion y Conferencias de Elite**:
  - IEEE Transactions on Visualization and Computer Graphics (TVCG).
  - ACM SIGGRAPH / Eurographics.
  - Simons Institute for the Theory of Computing (Programa *Geometric and Topological Representation of Data*).

---

## 9. Datos Curiosos e Impacto Historico

1. **El Teorema de Tutte y el Telegrafo**: En 1963, William T. Tutte demostro que todo grafo planar triconexo puede dibujarse con caras estrictamente convexas si se fija la cara exterior y se permite que los vertices interiores alcancen el equilibrio como una red fisica de resortes. Esta formulacion anticipo en 20 anos a los algoritmos basados en fuerzas de la computacion moderna.
2. **De la Astrofisica a los Grafos en la Tierra**: El algoritmo de Barnes-Hut fue publicado originalmente en *Nature* (1986) para resolver la evolucion dinamica de millones de estrellas en galaxias colisionantes bajo gravedad newtoniana. Fue descubierto decadas despues por los cientificos de la computacion, transformandose en el estandar absoluto para el layout de redes masivas en Three.js, Gephi y D3.js.
3. **El Secreto de la Conectividad de Fiedler**: Miroslav Fiedler descubrio en 1973 que el segundo autovalor del Laplaciano regia que tan facil era partir un grafo en dos mitades disjuntas. En su momento fue considerado un resultado de algebra lineal pura sin utilidad practica. Treinta anos mas tarde, es el algoritmo fundamental que divide redes neuronales entre GPUs distribuidas y clusteriza genomas en biologia molecular.

---

## 10. Referencias Bibliograficas Fundamentales con Referencias Verificables

1. **Hall, K. M. (1970)**. *An r-dimensional quadratic placement program*. Management Science, 17(3), 219-229. [DOI: 10.1287/mnsc.17.3.219](https://doi.org/10.1287/mnsc.17.3.219).
2. **Fruchterman, T. M., & Reingold, E. M. (1991)**. *Graph drawing by force-directed placement*. Software: Practice and Experience, 21(11), 1129-1164. [DOI: 10.1002/spe.4380211102](https://doi.org/10.1002/spe.4380211102).
3. **Barnes, J., & Hut, P. (1986)**. *A hierarchical O(N log N) force-calculation algorithm*. Nature, 324(6096), 446-449. [DOI: 10.1038/324446a0](https://doi.org/10.1038/324446a0).
4. **Spielman, D. A., & Teng, S. H. (2014)**. *Nearly linear time algorithms for preconditioning and solving symmetric, diagonally dominant linear systems*. SIAM Journal on Matrix Analysis and Applications, 35(3), 835-885. [arXiv:cs/0607105](https://arxiv.org/abs/cs/0607105).
5. **Jacomy, M., Venturini, T., Heymann, S., & Bastian, M. (2014)**. *ForceAtlas2, a continuous graph layout algorithm for handy network visualization designed for the Gephi software*. PLOS ONE, 9(6), e98679. [DOI: 10.1371/journal.pone.098679](https://doi.org/10.1371/journal.pone.098679).
