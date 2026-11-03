# Guia de Ejercicios y Problemas de Frontera: Topologia Algebraica y Homologia Persistente

> **Programa Doctoral de Teoria y Diseno de Algoritmos**  
> **Unidad 24**: Analisis Topologico de Datos (TDA), Homologia Persistente, Estabilidad y Barreras de Multiparametros  
> **Destinatario**: Lucio Romero Mascaro  
> **Objetivo**: Resolver en cuadernillo los 17 problemas graduados, desde el calculo manual de bordes y numeros de Betti hasta la imposibilidad de persistencia multiparametrica y cotas matriciales incondicionales (Nivel 6).

---

## Nivel 0: Calentamiento Conceptual y Mecanica de Calculo Directo

### Ejercicio 01: Calculo Directo de Numeros de Betti para un Ciclo Hueco
Sea el complejo simplicial $K$ formado por 3 vertices y 3 aristas, correspondiente al perimetro de un triangulo hueco (sin la cara interior 2D):
- Vertices: $V = \{v_0, v_1, v_2\}$.
- Aristas: $E = \{[v_0, v_1], [v_1, v_2], [v_0, v_2]\}$.
- Caras 2D: $\emptyset$.
1. Determine las dimensiones de los espacios de cadenas $C_0(K), C_1(K), C_2(K)$ sobre el cuerpo $\mathbb{F}_2$.
2. Calcule los nucleos e imagenes de los operadores de borde $\partial_1$ y $\partial_2$.
3. Deduzca los numeros de Betti $\beta_0(K)$ y $\beta_1(K)$.

#### Solucion
1. **Dimensiones de Cadenas**:
   - $\dim C_0(K) = |V| = 3$.
   - $\dim C_1(K) = |E| = 3$.
   - $\dim C_2(K) = 0$.
2. **Operadores de Borde**:
   - $\partial_2: C_2 \to C_1$ es el operador trivial nulo: $\text{im}(\partial_2) = \{0\}$, $\dim \text{im}(\partial_2) = 0$.
   - La matriz de $\partial_1: C_1 \to C_0$ sobre $\mathbb{F}_2$ con bases $\{e_{01}, e_{12}, e_{02}\}$ y $\{v_0, v_1, v_2\}$ es:
     $$\partial_1 = \begin{pmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{pmatrix}.$$
     La suma de las tres filas es $(0, 0, 0)^T \pmod 2$. El rango de $\partial_1$ sobre $\mathbb{F}_2$ es 2:
     $$\dim \text{im}(\partial_1) = 2.$$
     Por el Teorema de la Dimension (Rango-Nulidad):
     $$\dim \ker(\partial_1) = \dim C_1(K) - \dim \text{im}(\partial_1) = 3 - 2 = 1.$$
     El unico 1-ciclo no nulo es la suma formal de las 3 aristas: $z = [v_0, v_1] + [v_1, v_2] + [v_0, v_2]$.
3. **Numeros de Betti**:
   - $\beta_0(K) = \dim \ker(\partial_0) - \dim \text{im}(\partial_1) = 3 - 2 = 1$ (1 componente conexa).
   - $\beta_1(K) = \dim \ker(\partial_1) - \dim \text{im}(\partial_2) = 1 - 0 = 1$ (1 ciclo 1D o agujero hueco).

---

## Nivel 1: Modelado Formal de Instancias Concretas

### Ejercicio 02: Complejo Simplicial de Atuendos y Matriz de Borde
En un guardarropa capsula simplificado, tenemos 4 prendas $V = \{p_1, p_2, p_3, p_4\}$.
Las compatibilidades bilaterales factibles forman las aristas $E = \{[1, 2], [2, 3], [3, 4], [1, 4], [1, 3]\}$, y existe una unica tupla ternaria totalmente compatible que forma una cara solida 2D: $\sigma = [1, 2, 3]$.
1. Construya formalmente el complejo simplicial $K$.
2. Escriba explicitamente la matriz de borde $\partial_2 \in \mathbb{F}_2^{5 \times 1}$ y la matriz $\partial_1 \in \mathbb{F}_2^{4 \times 5}$.
3. Verifique algebraicamente que $\partial_1 \cdot \partial_2 = 0 \pmod 2$.

#### Solucion
1. **Estructura del Complejo $K$**:
   - $K^{(0)} = \{[1], [2], [3], [4]\}$.
   - $K^{(1)} = \{e_1 = [1, 2], e_2 = [2, 3], e_3 = [3, 4], e_4 = [1, 4], e_5 = [1, 3]\}$.
   - $K^{(2)} = \{f_1 = [1, 2, 3]\}$.
   Todas las caras de $f_1$ ($[1, 2], [2, 3], [1, 3]$) pertenecen a $K^{(1)}$, por lo que $K$ es un complejo simplicial cerrado.
2. **Matrices de Borde sobre $\mathbb{F}_2$**:
   $$\partial_2 = \begin{pmatrix} 1 \\ 1 \\ 0 \\ 0 \\ 1 \end{pmatrix} \quad (\text{las aristas de } [1, 2, 3] \text{ son } e_1, e_2, e_5).$$
   $$\partial_1 = \begin{pmatrix} 1 & 0 & 0 & 1 & 1 \\ 1 & 1 & 0 & 0 & 0 \\ 0 & 1 & 1 & 0 & 1 \\ 0 & 0 & 1 & 1 & 0 \end{pmatrix}.$$
3. **Comprobacion de $\partial_1 \partial_2 = 0$**:
   Multiplicamos matricialmente:
   $$\partial_1 \partial_2 = \begin{pmatrix} 1(1) + 0(1) + 0(0) + 1(0) + 1(1) \\ 1(1) + 1(1) + 0(0) + 0(0) + 0(1) \\ 0(1) + 1(1) + 1(0) + 0(0) + 1(1) \\ 0(1) + 0(1) + 1(0) + 1(0) + 0(1) \end{pmatrix} = \begin{pmatrix} 1 + 1 \\ 1 + 1 \\ 1 + 1 \\ 0 \end{pmatrix} = \begin{pmatrix} 2 \\ 2 \\ 2 \\ 0 \end{pmatrix} \equiv \begin{pmatrix} 0 \\ 0 \\ 0 \\ 0 \end{pmatrix} \pmod 2.$$
   La composicion es identicamente cero, confirmando que la frontera de una cara 2D es un ciclo cerrado sin vertices frontera. $\blacksquare$

---

## Nivel 2: Construccion Algoritmica e Invariantes Inductivos

### Ejercicio 03: Demostracion del Teorema Cardinal del Borde $\partial^2 = 0$
Demuestre de forma analitica rigurosa para cualquier cuerpo $\mathbb{F}$ y cualquier dimension $k \ge 2$ que:
$$\partial_{k-1} \circ \partial_k = 0.$$

#### Solucion
Sea un $k$-simplex orientado $\sigma = [v_0, v_1, \dots, v_k]$.
Por definicion del operador de borde:
$$\partial_k \sigma = \sum_{i=0}^k (-1)^i [v_0, \dots, \hat{v}_i, \dots, v_k].$$
Aplicamos el operador $\partial_{k-1}$ a la combinacion lineal anterior:
$$\partial_{k-1}(\partial_k \sigma) = \sum_{i=0}^k (-1)^i \partial_{k-1}[v_0, \dots, \hat{v}_i, \dots, v_k].$$
Para un $i$ fijo, al omitir el vertice $v_j$ del simplex de dimension $k-1$:
- Si $j < i$, el vertice $v_j$ ocupa la posicion $j$. Su signo en el borde es $(-1)^j$.
- Si $j > i$, dado que $v_i$ ya fue omitido previamente, el vertice $v_j$ se desplazo una posicion a la izquierda ocupando la posicion $j - 1$. Su signo en el borde es $(-1)^{j-1} = - (-1)^j$.
Expandiendo la suma doble:
$$\partial_{k-1}(\partial_k \sigma) = \sum_{i=0}^k (-1)^i \left( \sum_{j < i} (-1)^j [v_0, \dots, \hat{v}_j, \dots, \hat{v}_i, \dots, v_k] + \sum_{j > i} (-1)^{j-1} [v_0, \dots, \hat{v}_i, \dots, \hat{v}_j, \dots, v_k] \right).$$
Reescribiendo la primera suma sobre los pares ordenados $j < i$:
$$\sum_{0 \le j < i \le k} (-1)^{i+j} [v_0, \dots, \hat{v}_j, \dots, \hat{v}_i, \dots, v_k].$$
Reescribiendo la segunda suma sobre los pares ordenados $i < j$:
$$\sum_{0 \le i < j \le k} (-1)^{i+j-1} [v_0, \dots, \hat{v}_i, \dots, \hat{v}_j, \dots, v_k] = - \sum_{0 \le i < j \le k} (-1)^{i+j} [v_0, \dots, \hat{v}_i, \dots, \hat{v}_j, \dots, v_k].$$
Intercambiando los indices mudos $i$ y $j$, ambas sumas son identicas con signos opuestos:
$$\partial_{k-1}(\partial_k \sigma) = \sum_{j < i} (-1)^{i+j} [\dots] - \sum_{i < j} (-1)^{i+j} [\dots] = 0.$$
Por linealidad, esto se extiende a cualquier cadena $c \in C_k(K)$. $\blacksquare$

### Ejercicio 04: Construccion de la Filtracion de Vietoris-Rips sobre Cuatro Puntos
Considere cuatro puntos en el plano formando un cuadrado de lado 2:
$$x_1 = (0, 0), \quad x_2 = (2, 0), \quad x_3 = (2, 2), \quad x_4 = (0, 2).$$
1. Determine las distancias por pares entre los cuatro puntos.
2. Identifique los valores criticos de radio $\epsilon$ donde cambia la topologia del complejo de Vietoris-Rips $\text{VR}(X, \epsilon)$.
3. Trace el codigo de barras (barcode) para las dimensiones $k = 0$ y $k = 1$.

#### Solucion
1. **Matriz de Distancias**:
   - $d(x_1, x_2) = d(x_2, x_3) = d(x_3, x_4) = d(x_4, x_1) = 2.0$.
   - $d(x_1, x_3) = d(x_2, x_4) = \sqrt{2^2 + 2^2} = \sqrt{8} \approx 2.828$.
2. **Evolucion de la Filtracion**:
   - $\epsilon \in [0, 1.0)$: $2\epsilon < 2.0$. Solo existen los 4 vertices aislados. $\beta_0 = 4, \beta_1 = 0$.
   - $\epsilon = 1.0$: $2\epsilon = 2.0$. Se anaden las 4 aristas del perimetro: $[1, 2], [2, 3], [3, 4], [4, 1]$.
     Los 4 puntos se conectan en un solo ciclo cerrado: 3 componentes mueren, y nace un 1-ciclo.
     $\beta_0 = 1, \beta_1 = 1$.
   - $\epsilon = \sqrt{2} \approx 1.414$: $2\epsilon = \sqrt{8}$. Se anaden las 2 aristas diagonales $[1, 3]$ y $[2, 4]$.
     Tambien se anaden los 4 triangulos 2D: $[1, 2, 3], [1, 3, 4], [1, 2, 4], [2, 3, 4]$ y el tetraedro 3D $[1, 2, 3, 4]$.
     El ciclo 1D queda completamente rellenado por los triangulos (muere en $\epsilon = \sqrt{2}$).
     $\beta_0 = 1, \beta_1 = 0$.
3. **Codigo de Barras**:
   - Dimension 0:
     - 3 barras de corta vida: $[0, 1.0), [0, 1.0), [0, 1.0)$.
     - 1 barra infinita (la componente esencial): $[0, \infty)$.
   - Dimension 1:
     - 1 barra de ciclo representativo: $[1.0, \; \sqrt{2} \approx 1.414)$. Su persistencia es $1.414 - 1.0 = 0.414$.

---

## Nivel 3: Diseno Algoritmico No Trivial y Analisis Asintotico Fino

### Ejercicio 05: Algoritmo de Reduccion Matricial de Borde para Homologia Persistente
Analice el algoritmo estandar de reduccion de matrices de persistencia (Edelsbrunner et al., 2002).
Dada una matriz de borde ordenada $R = \partial$, donde $\text{low}(j)$ es el indice de la fila mas baja que contiene un 1 en la columna $j$:
$$\text{mientras exista } j < j' \text{ tal que } \text{low}(j) = \text{low}(j') \ne 0: \quad R[:, j'] \leftarrow R[:, j'] + R[:, j] \pmod 2.$$
Demuestre que este algoritmo termina en a lo sumo $\mathcal{O}(m^3)$ operaciones y que cada columna $j$ con $\text{low}(j) \ne 0$ codifica el par de persistencia $(\sigma_{\text{low}(j)}, \sigma_j)$.

#### Solucion
1. **Invariante de Monotonia y Terminacion**:
   En cada operacion de suma de columnas $R[:, j'] \leftarrow R[:, j'] + R[:, j]$, el elemento en la posicion $\text{low}(j')$ se cancela ($1 + 1 = 0 \pmod 2$).
   Por lo tanto, el nuevo indice $\text{low}(j')$ disminuye estrictamente: $\text{low}_{\text{nuevo}}(j') < \text{low}_{\text{viejo}}(j')$.
   Como el indice de fila es un entero no negativo acotado por $m$, para cada columna $j'$ este proceso solo puede ocurrir a lo sumo $m$ veces.
   Con $m$ columnas en total, el numero total de sumas de columnas es a lo sumo $\sum_{j'=1}^m j' \le \frac{m^2}{2}$.
   Dado que sumar dos columnas vectoriales de dimension $m$ toma $\mathcal{O}(m)$ operaciones, la complejidad temporal total del algoritmo esta estrictamente acotada por:
   $$T(m) = \mathcal{O}(m^3).$$
2. **Emparejamiento de Persistencia**:
   Al finalizar, la funcion $\text{low}$ es inyectiva sobre las columnas no nulas: no existen dos columnas con el mismo valor $\text{low}$.
   - Si una columna $j$ tiene $\text{low}(j) = i$: la adicion del simplex $\sigma_j$ en la filtracion creo un ciclo de borde que mato la clase de homologia creada previamente por el simplex $\sigma_i$. Por lo tanto, $(\sigma_i, \sigma_j)$ forma un **par de persistencia** $(b = \text{radio}(\sigma_i), d = \text{radio}(\sigma_j))$.
   - Si una columna $j$ es identicamente nula: el simplex $\sigma_j$ crea una clase de homologia que no muere en la filtracion (persistencia infinita). $\blacksquare$

### Ejercicio 06: Distancia de Cuello de Botella (Bottleneck Distance)
Sean dos diagramas de persistencia $D_1$ y $D_2$. La distancia de Bottleneck se define como:
$$W_\infty(D_1, D_2) = \inf_\gamma \sup_{p \in D_1} \|p - \gamma(p)\|_\infty,$$
donde $\gamma$ recorre todas las biyecciones entre $D_1 \cup \Delta$ y $D_2 \cup \Delta$, y $\Delta = \{(x, x) : x \ge 0\}$ es la diagonal (clases de vida cero).
Calcule la distancia de Bottleneck entre $D_1 = \{(1, 4), (2, 3)\}$ y $D_2 = \{(1.2, 3.8), (2, 2.5)\}$.

#### Solucion
Evaluamos los puntos y sus proyecciones ortogonales a la diagonal $\Delta$ (donde $\text{proj}_\Delta(b, d) = (\frac{b+d}{2}, \frac{b+d}{2})$ y la distancia es $\frac{d - b}{2}$):
- Puntos de $D_1$:
  - $p_1 = (1, 4)$, distancia a la diagonal: $\frac{4 - 1}{2} = 1.5$.
  - $p_2 = (2, 3)$, distancia a la diagonal: $\frac{3 - 2}{2} = 0.5$.
- Puntos de $D_2$:
  - $q_1 = (1.2, 3.8)$, distancia a la diagonal: $\frac{3.8 - 1.2}{2} = 1.3$.
  - $q_2 = (2, 2.5)$, distancia a la diagonal: $\frac{2.5 - 2}{2} = 0.25$.
Consideramos el emparejamiento biyectivo $\gamma(p_1) = q_1, \gamma(p_2) = q_2$:
- Distancia $\ell_\infty(p_1, q_1) = \max(|1 - 1.2|, |4 - 3.8|) = \max(0.2, 0.2) = 0.2$.
- Distancia $\ell_\infty(p_2, q_2) = \max(|2 - 2|, |3 - 2.5|) = \max(0, 0.5) = 0.5$.
El maximo del emparejamiento es $\max(0.2, 0.5) = 0.5$.
Si intentamos emparejar $p_2$ a la diagonal y $q_2$ a la diagonal, el costo es $\max(0.5, 0.25) = 0.5$.
Por lo tanto, la distancia de Bottleneck optima es:
$$W_\infty(D_1, D_2) = 0.5.$$

### Ejercicio 07: Laplaciano Combinatorio de Hodge
El **Laplaciano de Hodge** en dimension $k$ para un complejo simplicial con operadores de borde $\partial_k, \partial_{k+1}$ y producto interno euclidiano se define como:
$$\Delta_k = \partial_{k+1} \partial_{k+1}^* + \partial_k^* \partial_k: C_k(K) \to C_k(K).$$
1. Demuestre que $\Delta_k$ es un operador autoadjunto y semidefinido positivo ($\Delta_k \succeq 0$).
2. Demuestre el **Teorema de Hodge Combinatorio**: $\ker(\Delta_k) \cong H_k(K; \mathbb{R})$.

#### Solucion
1. **Autoadjuncion y Positividad**:
   Para cualesquiera cadenas $u, v \in C_k$:
   $$\langle u, \Delta_k v \rangle = \langle u, (\partial_{k+1} \partial_{k+1}^* + \partial_k^* \partial_k) v \rangle = \langle \partial_{k+1}^* u, \partial_{k+1}^* v \rangle + \langle \partial_k u, \partial_k v \rangle = \langle \Delta_k u, v \rangle.$$
   El operador es simetrico/autoadjunto.
   Mas aun, tomando $u = v$:
   $$\langle u, \Delta_k u \rangle = \|\partial_{k+1}^* u\|^2 + \|\partial_k u\|^2 \ge 0.$$
   Por lo tanto, $\Delta_k \succeq 0$ y todos sus autovalores son reales no negativos.
2. **Teorema de Hodge**:
   Sea $u \in \ker(\Delta_k)$. Entonces:
   $$\langle u, \Delta_k u \rangle = 0 \iff \|\partial_{k+1}^* u\|^2 + \|\partial_k u\|^2 = 0 \iff \partial_k u = 0 \quad \land \quad \partial_{k+1}^* u = 0.$$
   - La primera condicion $\partial_k u = 0$ significa que $u \in Z_k$ (es un ciclo).
   - La segunda condicion $\partial_{k+1}^* u = 0$ significa que para todo $w \in C_{k+1}$, $\langle u, \partial_{k+1} w \rangle = \langle \partial_{k+1}^* u, w \rangle = 0$, es decir, $u$ es ortogonal al espacio de bordes $B_k = \text{im}(\partial_{k+1})$.
   Por el Teorema de Descomposicion Ortogonal en espacios de Hilbert:
   $$Z_k = B_k \oplus (\ker(\partial_k) \cap \ker(\partial_{k+1}^*)) = B_k \oplus \ker(\Delta_k).$$
   Tomando el cociente:
   $$H_k(K; \mathbb{R}) = \frac{Z_k}{B_k} \cong \ker(\Delta_k).$$
   La multiplicidad del autovalor cero $\lambda = 0$ en el Laplaciano de Hodge es exactamente el numero de Betti $\beta_k = \dim \ker(\Delta_k)$. $\blacksquare$

### Ejercicio 08: Paisajes de Persistencia (Persistence Landscapes)
Los diagramas de persistencia no pertenecen a un espacio de Hilbert vectorial, lo que impide utilizarlos directamente en algoritmos de optimizacion convexa o redes neuronales.
Peter Bubenik (JMLR 2015) definio el **Persistence Landscape** como una secuencia de funciones continuas a trozos $\lambda_k: \mathbb{R} \to \mathbb{R}$.
Dada una barra $[b, d)$, defina la funcion triangular:
$$\Lambda_{(b, d)}(t) = \max\left( 0, \; \min(t - b, \; d - t) \right).$$
Demuestre que el espacio de Persistence Landscapes provisto de la norma $L_p$ es un espacio de Banach reflexivo y estable.

#### Solucion
Para un diagrama $D = \{(b_i, d_i)\}$, el $k$-esimo paisaje se define como el $k$-esimo valor maximo:
$$\lambda_k(t) = \text{k-max}_{i} \Lambda_{(b_i, d_i)}(t).$$
1. **Estructura Lineal y Espacio de Hilbert/Banach**:
   A diferencia de los diagramas de puntos, dos paisajes $\lambda, \lambda'$ se pueden sumar punto a punto $(\lambda + \lambda')(t) = \lambda(t) + \lambda'(t)$ y multiplicar por escalares.
   El espacio $L_p(\mathbb{N} \times \mathbb{R})$ con norma:
   $$\|\lambda\|_{L_p} = \left( \sum_{k=1}^\infty \int_\mathbb{R} |\lambda_k(t)|^p dt \right)^{1/p}$$
   es un espacio de Banach clasico (y de Hilbert para $p = 2$).
2. **Estabilidad Lipschitz**:
   Por el Teorema de Bubenik (2015), la distancia en norma $L_\infty$ entre dos paisajes satisface:
   $$\|\lambda^{(1)} - \lambda^{(2)}\|_\infty \le W_\infty(D_1, D_2).$$
   Cualquier perturbacion acotada en los datos del guardarropa produce una variacion acotada en el paisaje de persistencia, permitiendo aplicar descenso de espejo o redes neuronales de forma topologicamente estable. $\blacksquare$

### Ejercicio 09: Deteccion Topologica de Cuellos de Botella Esteticos
En el guardarropa del Estilista, se construye el grafo de transicion entre atuendos $G = (V, E)$, donde cada vertice es un outfit factible y las aristas conectan atuendos que comparten al menos dos prendas.
Disene un algoritmo basado en homologia persistente en dimension 0 que detecte los **puentes criticos (islas de estilo aisladas)** cuya eliminacion desconectaria el ropero en componentes disjuntas.

#### Solucion
1. **Filtracion por Compatibilidad Inversa**:
   Asignamos a cada arista $e = (u, v)$ un peso $w(e) = 1 - \text{Compatibilidad}(u, v) \in [0, 1]$.
   Ordenamos las aristas en orden creciente de peso: $e_1, e_2, \dots, e_m$.
2. **Arbol de Union-Find y Persistencia 0D**:
   Utilizamos la estructura de datos Union-Find (Disjoint-Set) para rastrear la fusion de componentes conexas a medida que se anaden aristas.
   Cada vez que una arista $e = (u, v)$ conecta dos componentes previamente desconectadas $C_1$ y $C_2$:
   - La componente mas joven (nacida mas recientemente) **muere** en el tiempo $d = w(e)$.
   - Se registra una barra de persistencia $[b, d)$.
3. **Identificacion de Prendas Puente**:
   Aquellas aristas de fusion con tiempo de muerte $d \gg b$ (larga persistencia en dimension 0) corresponden a **aristas puente criticas**: conexiones fragiles entre clusters de estilo disjuntos (por ejemplo, la unica camisa formal-casual que vincula la ropa deportiva con los trajes de fiesta).
   El algoritmo reporta estas prendas puente con alta prioridad de cuidado y mantenimiento en lavanderia. $\blacksquare$

---

## Nivel 4: Reducciones Sutiles, Analisis Amortizado y Cotas Duales

### Ejercicio 10: Teorema de Estabilidad de Bottleneck de Cohen-Steiner et al. (2007)
Sean $f, g: X \to \mathbb{R}$ dos funciones tame (moderadas) sobre un espacio topologico triangulable $X$.
Demuestre formalmente el **Teorema Fundamental de Estabilidad de Cohen-Steiner, Edelsbrunner y Harer (2007)**:
$$W_\infty(\text{Dgm}(f), \text{Dgm}(g)) \le \|f - g\|_\infty.$$

#### Solucion
1. **Interpolacion Lineal de Homotopia**:
   Definimos la familia continua de funciones $h_t = (1 - t) f + t g$ para $t \in [0, 1]$.
   Para todo $t$, $\|h_t - f\|_\infty = t \|g - f\|_\infty \le \|f - g\|_\infty$.
2. **Analisis Local de Puntos Criticos**:
   Bajo la teoria de Morse estratificada, a medida que $t$ varia de 0 a 1, los valores criticos de $h_t$ se mueven continuamente con velocidad acotada:
   $$\left| \frac{d}{dt} h_t(x) \right| = |g(x) - f(x)| \le \|g - f\|_\infty.$$
   Por el Teorema de Clasificacion de Bifurcaciones, en los instantes no genericos donde dos valores criticos colisionan o intercambian su orden, los puntos del diagrama de persistencia simplemente colisionan y se transfieren continuamente sin discontinuidades de salto.
3. **Integracion de la Trayectoria**:
   Integrando la velocidad de desplazamiento de los puntos en el plano $(b, d)$:
   $$\|p_i(f) - p_i(g)\|_\infty \le \int_0^1 \left\| \frac{d}{dt} p_i(h_t) \right\|_\infty dt \le \int_0^1 \|f - g\|_\infty dt = \|f - g\|_\infty.$$
   Tomando el supremo sobre todos los puntos del diagrama se obtiene la cota incondicional $W_\infty \le \|f - g\|_\infty$.
   Esto certifica que el analisis topologico es inmune al ruido de medicion acotado. $\blacksquare$

### Ejercicio 11: Teorema de Euler-Poincare Simplicial
Demuestre algebraicamente que para cualquier complejo simplicial finito $K$ de dimension $d$:
$$\chi(K) = \sum_{k=0}^d (-1)^k c_k = \sum_{k=0}^d (-1)^k \beta_k,$$
donde $c_k = \dim C_k(K)$ es el numero de $k$-simplices y $\beta_k = \dim H_k(K)$ son los numeros de Betti.

#### Solucion
Por el Teorema del Rango-Nulidad aplicado al operador de borde $\partial_k: C_k \to C_{k-1}$:
$$c_k = \dim \ker(\partial_k) + \dim \text{im}(\partial_k).$$
Por definicion del grupo de homologia $H_k = \ker(\partial_k) / \text{im}(\partial_{k+1})$:
$$\beta_k = \dim \ker(\partial_k) - \dim \text{im}(\partial_{k+1}) \implies \dim \ker(\partial_k) = \beta_k + \dim \text{im}(\partial_{k+1}).$$
Sustituyendo en la expresion de $c_k$:
$$c_k = \beta_k + \dim \text{im}(\partial_{k+1}) + \dim \text{im}(\partial_k).$$
Calculamos la suma alternada de las dimensiones de cadenas $\sum_{k=0}^d (-1)^k c_k$:
$$\sum_{k=0}^d (-1)^k c_k = \sum_{k=0}^d (-1)^k \left[ \beta_k + \dim \text{im}(\partial_{k+1}) + \dim \text{im}(\partial_k) \right]$$
$$= \sum_{k=0}^d (-1)^k \beta_k + \sum_{k=0}^d (-1)^k \dim \text{im}(\partial_{k+1}) + \sum_{k=0}^d (-1)^k \dim \text{im}(\partial_k).$$
Desplazando el indice de la primera suma de imagenes ($j = k+1$):
$$\sum_{k=0}^d (-1)^k \dim \text{im}(\partial_{k+1}) = - \sum_{j=1}^{d+1} (-1)^j \dim \text{im}(\partial_j).$$
Dado que $\partial_0 = 0$ y $\partial_{d+1} = 0$, las dos sumas de imagenes se cancelan de forma telescopica exacta:
$$- \sum_{j=1}^d (-1)^j \dim \text{im}(\partial_j) + \sum_{k=1}^d (-1)^k \dim \text{im}(\partial_k) = 0.$$
Por lo tanto:
$$\sum_{k=0}^d (-1)^k c_k = \sum_{k=0}^d (-1)^k \beta_k = \chi(K). \quad \blacksquare$$

### Ejercicio 12: Grafos de Reeb y Reduccion por Morse Discreta
En la teoria de **Morse Discreta (Forman 1998)**, se definen campos vectoriales de gradiente discreto en complejos simpliciales para simplificar el complejo eliminando pares de simplices colapsables sin alterar la homologia.
Demuestre que si un par de simplices $(\sigma^{(k)}, \tau^{(k+1)})$ satisface que $\sigma$ es una cara regular de $\tau$ y ningun otro simplex tiene a $\sigma$ como cara, el complejo colapsa por deformacion homotopica $K \searrow K \setminus \{\sigma, \tau\}$, conservando todos los grupos de homologia.

#### Solucion
Sea el subcomplejo $K' = K \setminus \{\sigma, \tau\}$.
Consideremos la inclusion $i: K' \hookrightarrow K$.
Construimos una retraccion continua $r: K \to K'$ proyectando el simplex cerrado $\bar{\tau}$ sobre sus caras restantes $\partial \tau \setminus \sigma$ a traves del vertice opuesto a $\sigma$.
La composicion $r \circ i = \text{id}_{K'}$ es la identidad en $K'$.
La composicion $i \circ r$ es homotopicamente equivalente a la identidad en $K$ mediante la homotopia en linea recta:
$$H(x, t) = (1 - t) x + t r(x), \quad t \in [0, 1].$$
Dado que $\sigma$ no pertenece a ninguna otra cara excepto $\tau$, la proyeccion no afecta a ningun otro simplex del complejo.
Por lo tanto, $K$ y $K'$ tienen el mismo tipo de homotopia ($K \simeq K'$).
Por el axioma de invariancia de homotopia de la homologia de Eilenberg-Steenrod:
$$H_*(K') \cong H_*(K).$$
El par $(\sigma, \tau)$ es un par colapsable elemental que puede eliminarse en tiempo constante sin alterar los invariantes topologicos, permitiendo simplificar masivamente los grafos de compatibilidad textil del Estilista antes del calculo de persistencia. $\blacksquare$

---

## Nivel 5: Estandar de Publicacion Cientifica (SoCG/STOC/NeurIPS/JACT)

### Ejercicio 13: Teorema de Reconstruccion Homologica de Niyogi, Smale y Weinberg (2008)
Sea $M \subset \mathbb{R}^d$ una subvariedad riemanniana compacta suave de dimension $k$ con alcance (reach) $\tau > 0$.
Sea $X = \{x_1, \dots, x_n\}$ una muestra aleatoria de $n$ puntos extraida de $M$ bajo distribucion uniforme.
Demuestre formalmente el **Teorema de Niyogi, Smale y Weinberg (NSW, DCG 2008)**: para cualquier radio de bola $\epsilon \in (0, \tau / 2)$, si el tamano muestral satisface:
$$n > \frac{1}{\text{vol}(B_{\epsilon/4}^k)} \left( \ln(\text{vol}(M)) + \ln(1/\delta) \right),$$
entonces el complejo de Cech $\mathcal{C}_\epsilon(X)$ es homotopicamente equivalente a la variedad original $M$ con probabilidad al menos $1 - \delta$:
$$\mathcal{C}_\epsilon(X) \simeq M \implies H_*(\mathcal{C}_\epsilon(X)) \cong H_*(M).$$

#### Solucion
1. **Propiedad del Alcance (Reach) y Esporolon Normal**:
   El alcance $\tau = \text{reach}(M)$ garantiza que todo punto $y \in \mathbb{R}^d$ a distancia $d(y, M) < \tau$ posee una proyeccion ortogonal mas cercana unica $\pi_M(y) \in M$.
   Por lo tanto, el entorno tubular abierto $U = \{y \in \mathbb{R}^d : d(y, M) < r\}$ colapsa por deformacion a $M$ para todo $r < \tau$.
2. **Teorema del Nervio (Nerve Theorem)**:
   Por el Teorema del Nervio de Leray, el complejo simplicial de Cech $\mathcal{C}_\epsilon(X)$ es homotopicamente equivalente a la union de bolas abiertas euclidianas $U_\epsilon(X) = \bigcup_{i=1}^n B_\epsilon(x_i)$.
3. **Cotas de Cobertura y Homotopia**:
   Para que $U_\epsilon(X)$ sea homotopicamente equivalente a $M$, se requieren dos condiciones simultaneas:
   - $M \subset U_\epsilon(X)$ (las bolas cubren completamente la variedad).
   - $U_\epsilon(X)$ esta contenido dentro del entorno tubular regular de radio $\tau$, sin crear asas o agujeros artificiales fuera de $M$.
   Dado que $\epsilon < \tau / 2$, si la muestra $X$ forma una $\epsilon/2$-red sobre $M$, el retraccion de proyeccion $\pi_M: U_\epsilon(X) \to M$ es una equivalencia homotopica bien definida.
4. **Cota de Concentracion de Poisson/Bernoulli**:
   El numero de bolas de radio $\epsilon/4$ necesarias para cubrir $M$ es el numero de empaquetamiento $N \le \frac{\text{vol}(M)}{\text{vol}(B_{\epsilon/4}^k)}$.
   La probabilidad de que una bola fija no reciba ningun punto de la muestra de tamano $n$ es $(1 - \text{vol}(B)/ \text{vol}(M))^n \le \exp(- n \text{vol}(B) / \text{vol}(M))$.
   Por la cota de union de Boole:
   $$\mathbb{P}(\text{alguna bola queda vacia}) \le N \exp\left( - n \frac{\text{vol}(B_{\epsilon/4}^k)}{\text{vol}(M)} \right) \le \delta.$$
   Despejando $n$ se obtiene la cota NSW.
   Bajo estas condiciones, la homologia persistente reconstruye con certidumbre exacta los numeros de Betti de la variedad subyacente. $\blacksquare$

### Ejercicio 14: Laplaciano Persistente de Hodge (Wang & Wei, 2020)
Sea una inclusion de complejos simpliciales $K_a \hookrightarrow K_b$.
El **Laplaciano Persistente de Hodge** $\Delta_k^{a, b}: C_k(K_a) \to C_k(K_a)$ se define como:
$$\Delta_k^{a, b} = (\partial_{k+1}^{a, b}) (\partial_{k+1}^{a, b})^* + (\partial_k^a)^* \partial_k^a,$$
donde $\partial_{k+1}^{a, b}$ es el operador de borde restringido a las $(k+1)$-cadenas de $K_b$ cuyas fronteras caen en $C_k(K_a)$.
Demuestre que la dimension del nucleo de $\Delta_k^{a, b}$ es exactamente el rango del grupo de homologia persistente:
$$\dim \ker(\Delta_k^{a, b}) = \beta_k^{a, b} = \text{rank}(H_k(K_a) \to H_k(K_b)).$$

#### Solucion
1. **Descomposicion de Cadenas en Espacio de Hilbert**:
   Por definicion, $u \in \ker(\Delta_k^{a, b})$ si y solo si:
   $$\langle u, \Delta_k^{a, b} u \rangle = \|(\partial_{k+1}^{a, b})^* u\|^2 + \|\partial_k^a u\|^2 = 0.$$
   Esto equivale al sistema:
   $$\partial_k^a u = 0 \quad \land \quad (\partial_{k+1}^{a, b})^* u = 0.$$
   - La primera condicion implica que $u \in Z_k(K_a)$.
   - La segunda condicion implica que $u$ es ortogonal a todos los vectores en la imagen de $\partial_{k+1}^{a, b}$.
2. **Caracterizacion de la Imagen**:
   La imagen de $\partial_{k+1}^{a, b}$ consiste en todos los ciclos que se vuelven bordes en el paso posterior $b$:
   $$\text{im}(\partial_{k+1}^{a, b}) = B_k(K_b) \cap C_k(K_a) = B_k(K_b) \cap Z_k(K_a).$$
3. **Isomorfismo con la Homologia Persistente**:
   El espacio de soluciones armónicas es el complemento ortogonal:
   $$\ker(\Delta_k^{a, b}) = Z_k(K_a) \cap \left( B_k(K_b) \cap Z_k(K_a) \right)^\perp \cong \frac{Z_k(K_a)}{B_k(K_b) \cap Z_k(K_a)}.$$
   Por definicion, este espacio vectorial cociente es el grupo de homologia persistente $H_k^{a, b}$.
   Por consiguiente:
   $$\dim \ker(\Delta_k^{a, b}) = \dim H_k^{a, b} = \beta_k^{a, b}.$$
   Mas aun, los autovalores no nulos de $\Delta_k^{a, b}$ cuantifican la curvatura y dispersion geometrica del agujero persistente. $\blacksquare$

### Ejercicio 15: Simplicial Neural Networks y Convolucion de Hodge
Analice la formulacion de una **Red Neuronal Simplicial (SNN, Bodnar et al., ICML 2021)** sobre el complejo simplicial del Estilista:
$$X_k^{(l+1)} = \sigma\left( X_k^{(l)} W_0 + \Delta_k X_k^{(l)} W_1 + \partial_{k+1} X_{k+1}^{(l)} W_2 + \partial_k^* X_{k-1}^{(l)} W_3 \right),$$
donde $X_k^{(l)}$ son los embeddings de las $k$-caras en la capa $l$.
Demuestre que este operador de propagacion conmuta con cualquier automorfismo simplicial (equivarianza topologica).

#### Solucion
Sea $\pi: K \to K$ un automorfismo del complejo simplicial (una permutacion de vertices que preserva aristas y caras).
Sea $P_k$ la matriz de permutacion inducida sobre los $k$-simplices orientados.
Por las propiedades del operador de borde, los automorfismos simpliciales preservan las relaciones de incidencia y orientacion:
$$P_{k-1} \partial_k = \partial_k P_k, \quad \forall k \ge 1.$$
Transponiendo la igualdad:
$$P_k \partial_k^* = \partial_k^* P_{k-1}.$$
Multiplicando las matrices para el Laplaciano de Hodge $\Delta_k = \partial_{k+1} \partial_{k+1}^* + \partial_k^* \partial_k$:
$$P_k \Delta_k = P_k (\partial_{k+1} \partial_{k+1}^* + \partial_k^* \partial_k) = \partial_{k+1} P_{k+1} \partial_{k+1}^* + \partial_k^* P_{k-1} \partial_k = (\partial_{k+1} \partial_{k+1}^* + \partial_k^* \partial_k) P_k = \Delta_k P_k.$$
Por lo tanto, todos los operadores lineales de la capa conmuta con la accion del grupo simetrico simplicial:
$$\mathcal{F}(P X) = P \mathcal{F}(X).$$
Esto prueba que la red neuronal procesa el guardarropa de forma estrictamente invariante ante cualquier reordenamiento o renombramiento arbitrario de las prendas. $\blacksquare$

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: Teorema de Imposibilidad de Carlsson-Zomorodian (2009) en Persistencia Multiparametrica (Wild Representation Type)
En problemas reales, se desea filtrar simultaneamente por dos parametros: la escala geometrica $\epsilon$ y el nivel de densidad o formalidad $\delta$, formando un **modulo de persistencia bifiltrado en $\mathbb{Z}^2$**.
Gunnar Carlsson y Afra Zomorodian (DCG 2009) demostraron que la teoria de codigos de barras colapsa de forma irreparable en dimensiones mayores o iguales a 2.
Demuestre que la categoria de modulos graduados finitamente presentados sobre el anillo de polinomios $\mathbb{F}[x, y]$ es de **tipo de representacion salvaje (wild representation type)**, probando que es matematicamente imposible clasificar las caracteristicas multiparametricas mediante una coleccion discreta de intervalos o barras unicas.

#### Solucion
1. **Correspondencia de Modulos y Quivers**:
   Un modulo de persistencia 1D sobre $\mathbb{R}$ discretizado equivale a un modulo graduado sobre el anillo de ideales principales (PID) $\mathbb{F}[x]$.
   Por el Teorema Fundamental de Modulos Finitamente Generados sobre PIDs, todo modulo se descompone de forma unica en suma directa de modulos ciclicos indecomposibles:
   $$M \cong \bigoplus_{i} \mathbb{F}[x] / (x^{d_i - b_i}) \cong \bigoplus_i \mathbb{I}_{[b_i, d_i)}.$$
   Esto fundamenta la existencia rigurosa del diagrama de persistencia / barcode en 1D.
2. **El Colapso del Anillo en Dos Parametros $\mathbb{F}[x, y]$**:
   En 2 parametros (bifiltracion), el modulo graduado $M = \bigoplus_{(i, j) \in \mathbb{Z}^2} M_{(i, j)}$ es un modulo sobre el anillo conmutativo $\mathbb{F}[x, y]$.
   El anillo $\mathbb{F}[x, y]$ **no es un dominio de ideales principales (PID)**: por ejemplo, el ideal maximal $\langle x, y \rangle$ requiere al menos dos generadores y no es principal.
3. **Inmersion del Problema Salvaje de Subespacios**:
   Por el Teorema de Drozd (1977) de la teoria de representacion de algebras, una categoria abeliana es de tipo:
   - **Finito**: Numero finito de indecomposibles.
   - **Manso (Tame)**: Los indecomposibles se parametrizan por curvas algebraicas de dimension 1.
   - **Salvaje (Wild)**: Contiene como subcategoria completa la representacion de cualquier algebra asociativa finitamente generada sobre $\mathbb{F}$, incluyendo el problema libre no conmutativo de dos matrices cuadradas arbitrarias sin relaciones algebraicas: $\mathbb{F}\langle X, Y \rangle$.
   Carlsson y Zomorodian redujeron el problema de clasificar representaciones del quiver de 4 subespacios (conocido por ser wild) a la clasificacion de modulos de persistencia graduados en un reticulo discreto $2 \times 2$.
   Para cada matriz invertible $A \in \text{GL}_n(\mathbb{F})$, construyeron un modulo de persistencia indecomposible $M_A$ tal que:
   $$M_A \cong M_B \iff A \text{ es semejante a } B.$$
4. **Conclusion de Imposibilidad Epistemologica**:
   Dado que clasificar pares de matrices bajo semejanza es un problema intratable que contiene la teoria completa de invariantes algebraicos, no existe ningun invariante discreto numerable (como intervalos o coordenadas) capaz de describir la persistencia multiparametrica.
   Cualquier algoritmo que intente producir un "barcode multiparametrico completo" es una imposibilidad logica. Se deben emplear aproximaciones continuas como el *Rank Invariant* o el *Signed Barcode* de Lesnick. $\blacksquare$

---

### Ejercicio 17: Cota Inferior de Complejidad Algoritmica para Reduccion de Persistencia
Sea $\omega$ el exponente de la multiplicacion matricial optima ($\omega \approx 2.3715$ por Duan et al. 2023).
Demuestre formalmente que calcular la homologia persistente sobre una filtracion de $m$ simplices es tan dificil como la **Multiplicacion Matricial Booleana (BMM)**, estableciendo que cualquier algoritmo determinista o aleatorizado requiere al menos $\Omega(m^\omega)$ operaciones algebraicas para calcular los ciclos esenciales en el peor caso.

#### Solucion
1. **Reduccion desde Multiplicacion Matricial**:
   Sean $A, B \in \{0, 1\}^{n \times n}$ dos matrices booleanas dadas. Se desea calcular su producto $C = A B$.
   Sea $m = 3n$. Construimos una filtracion de un complejo simplicial de dimension 1 (un grafo bipartito de tres capas):
   - Capa 1: Vertices $U = \{u_1, \dots, u_n\}$.
   - Capa 2: Vertices $V = \{v_1, \dots, v_n\}$.
   - Capa 3: Vertices $W = \{w_1, \dots, w_n\}$.
2. **Asignacion de la Filtracion**:
   - En el tiempo $t = 0$: se anaden los $3n$ vertices aislados.
   - En el tiempo $t = 1$: para cada par $(u_i, v_j)$ tal que $A_{i, j} = 1$, se anade la arista $[u_i, v_j]$.
   - En el tiempo $t = 2$: para cada par $(v_j, w_k)$ tal que $B_{j, k} = 1$, se anade la arista $[v_j, w_k]$.
   - En el tiempo $t = 3$: para todo par $(u_i, w_k)$, se anade una arista directa $[u_i, w_k]$.
3. **Decodificacion del Producto Matricial via Ciclos Persistentes**:
   Un camino de longitud 2 $u_i \to v_j \to w_k$ existe en el complejo en $t = 2$ si y solo si $A_{i, j} = 1$ y $B_{j, k} = 1$, lo que ocurre si y solo si el producto booleano $(A B)_{i, k} = 1$.
   Al anadir la arista directa $[u_i, w_k]$ en el tiempo $t = 3$:
   - Si $(A B)_{i, k} = 1$, la adicion de la arista $[u_i, w_k]$ cierra un 1-ciclo fundamental con el camino existente, creando una clase de homologia no nula en $H_1$ que nace en $t = 3$.
   - Si $(A B)_{i, k} = 0$, los vertices $u_i$ y $w_k$ pertenecen a componentes conexas disjuntas, por lo que la adicion de la arista reduce una componente conexa ($\beta_0$) y no crea ningun ciclo en $\beta_1$.
   Por lo tanto, la entrada de la matriz producto satisface:
   $$(A B)_{i, k} = 1 \iff \text{la arista } [u_i, w_k] \text{ crea un 1-ciclo en el tiempo } 3.$$
4. **Cota Inferior de Complejidad**:
   Si existiera un algoritmo capaz de calcular los pares de persistencia de una filtracion de $m$ simplices en tiempo $O(m^{\omega - \epsilon})$ para algun $\epsilon > 0$, dicho algoritmo multiplicaria dos matrices de $n \times n$ en tiempo $O(n^{\omega - \epsilon})$, contradiciendo la definicion del exponente optimo de multiplicacion matricial $\omega$.
   Por consiguiente, la reduccion de la matriz de borde de homologia persistente satisface la cota inferior condicional incondicional:
   $$T(m) = \Omega(m^\omega).$$
   Esto demuestra formalmente que la complejidad cubica $\mathcal{O}(m^3)$ del algoritmo clasico de Edelsbrunner solo puede acelerarse hasta el exponente de Strassen/Coppersmith-Winograd $\omega \approx 2.37$, definiendo la frontera definitiva del calculo topologico. $\blacksquare$
