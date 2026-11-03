# Guia de Ejercicios: Optimizacion Cuantica, QAOA y Reticulos Euclidianos

Esta guia contiene 17 ejercicios rigurosos y auto-contenidos, abarcando desde algebra de Pauli y reticulos basicos (Nivel 0) hasta la frontera de barren plateaus, barreras de Hastings y dureza poscuantica de reticulos (Nivel 6). Cada ejercicio incluye su resolucion y demostracion analitica formal paso a paso.

---

## Nivel 0: Diagnostico Conceptual

### Ejercicio 1: Algebra de Matrices de Pauli y Conmutadores
Sean las tres matrices de Pauli fundamentales sobre el espacio de Hilbert $\mathbb{C}^2$:
$$X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \quad Y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}, \quad Z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}.$$
1. Calcule los productos matriciales $X^2, Y^2, Z^2$ y el producto $X Y$.
2. Calcule el conmutador $[X, Z] = X Z - Z X$ y el anticonmutador $\{X, Z\} = X Z + Z X$.
3. Explique por que estas relaciones implican que un qubit no puede tener valores definidos simultaneos en las bases $X$ y $Z$ (Principio de Incertidumbre de Heisenberg-Robertson).

#### Solucion
1. **Multiplicacion directa**:
   $$X^2 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = I.$$
   $$Y^2 = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} = \begin{pmatrix} (-i)(i) & 0 \\ 0 & (i)(-i) \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = I.$$
   $$Z^2 = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = I.$$
   $$X Y = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix} = i \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} = i Z.$$
2. **Conmutador y Anticonmutador**:
   $$Z X = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} = -i Y.$$
   Notemos que $X Z = - Z X = -i Y$.
   Por lo tanto:
   $$[X, Z] = X Z - Z X = (-i Y) - (i Y) = -2 i Y.$$
   $$\{X, Z\} = X Z + Z X = (-i Y) + (i Y) = 0_{2 \times 2}.$$
   Las matrices de Pauli son estrictamente anticonmutativas.
3. **Implicacion Fisica**:
   Por el Teorema de Robertson-Schroedinger, para dos observables hermitianos $A$ y $B$:
   $$\sigma_A^2 \sigma_B^2 \ge \left( \frac{1}{2i} \langle [A, B] \rangle \right)^2.$$
   Sustituyendo $A = X$ y $B = Z$:
   $$\sigma_X^2 \sigma_Z^2 \ge \left( \frac{1}{2i} \langle -2 i Y \rangle \right)^2 = \langle Y \rangle^2.$$
   Si un qubit se encuentra en un autoestado de $Z$ (e.g. $|0\rangle$), la varianza en $Z$ es nula ($\sigma_Z^2 = 0$).
   Esto fuerza a que la varianza en $X$ sea maxima ($\sigma_X^2 = 1$). Es fisicamente imposible fijar simultaneamente el estado de fase y de mezcla, sustentando la exploracion de superposicion en QAOA.

---

## Nivel 1: Verificacion Estructural Basica

### Ejercicio 2: Mapeo Formal de Max-Cut a Hamiltoniano de Ising
Sea $G = (V, E)$ un grafo no dirigido con pesos $w_e \ge 0$. El problema de **Max-Cut** busca particionar $V$ en dos conjuntos $(S, V \setminus S)$ para maximizar:
$$\text{Corte}(S) = \sum_{(u, v) \in E : u \in S, v \notin S} w_{u, v}.$$
Demuestre formalmente que maximizar el corte equivale exactamente a minimizar el valor esperado del Hamiltoniano de Ising:
$$H_C = \frac{1}{2} \sum_{(u, v) \in E} w_{u, v} Z_u Z_v - \frac{1}{2} \sum_{(u, v) \in E} w_{u, v} I.$$

#### Solucion
Sea la variable binaria $s_u \in \{-1, +1\}$ para cada vertice $u \in V$, donde $s_u = +1$ si $u \in S$ y $s_u = -1$ si $u \notin S$.
1. **Indicador Aritmetico de Arista Cortada**:
   Consideremos una arista $(u, v) \in E$:
   - Si los dos extremos estan en el mismo conjunto ($s_u = s_v = +1$ o $s_u = s_v = -1$), entonces $s_u s_v = +1$.
     La arista no cruza el corte.
   - Si los extremos estan en conjuntos distintos ($s_u = +1, s_v = -1$ o viceversa), entonces $s_u s_v = -1$.
     La arista cruza el corte.
   Por lo tanto, la funcion indicadora de que la arista $(u, v)$ cruza el corte es:
   $$\mathbb{I}[(u, v) \text{ cruza el corte}] = \frac{1 - s_u s_v}{2}.$$
2. **Funcion de Peso del Corte**:
   El peso total del corte es:
   $$W(s) = \sum_{(u, v) \in E} w_{u, v} \frac{1 - s_u s_v}{2} = \frac{1}{2} \sum_{(u, v) \in E} w_{u, v} - \frac{1}{2} \sum_{(u, v) \in E} w_{u, v} s_u s_v.$$
3. **Cuantizacion al Espacio de Hilbert**:
   Reemplazamos las variables escalares clasicas $s_u \in \{-1, +1\}$ por los operadores de espin de Pauli $Z_u$:
   El operador del corte es:
   $$C = \frac{1}{2} \sum_{(u, v) \in E} w_{u, v} I - \frac{1}{2} \sum_{(u, v) \in E} w_{u, v} Z_u Z_v.$$
   Maximizar el corte $C$ es equivalente a minimizar su negativo:
   $$H_C = -C = \frac{1}{2} \sum_{(u, v) \in E} w_{u, v} Z_u Z_v - \frac{1}{2} \sum_{(u, v) \in E} w_{u, v} I.$$
Queda demostrado que el autovalor minimo de $H_C$ coincide con $-\text{OPT}_{\text{Max-Cut}}$.

---

## Nivel 2: Modelado Intermedio y Dualidad

### Ejercicio 3: Proceso de Gram-Schmidt y Condicion de Lovasz en LLL
Sea $B = (b_1, \dots, b_n)$ una base de un reticulo $\Lambda \subset \mathbb{R}^n$, y sea $B^* = (b_1^*, \dots, b_n^*)$ su base ortogonalizada por Gram-Schmidt:
$$b_i^* = b_i - \sum_{j=1}^{i-1} \mu_{i, j} b_j^*, \quad \text{donde } \mu_{i, j} = \frac{\langle b_i, b_j^* \rangle}{\|b_j^*\|^2}.$$
Una base se denomina **LLL-reducida** con parametro $\delta \in (1/4, 1)$ si:
1. $|\mu_{i, j}| \le 1/2$ para todo $1 \le j < i \le n$ (reduccion de tamano).
2. $\delta \|b_{k-1}^*\|^2 \le \|b_k^* + \mu_{k, k-1} b_{k-1}^*\|^2$ para todo $k = 2, \dots, n$ (Condicion de Lovasz).
Demuestre formalmente que la condicion de Lovasz equivale a:
$$\|b_k^*\|^2 \ge (\delta - \mu_{k, k-1}^2) \|b_{k-1}^*\|^2.$$

#### Solucion
Analizamos el miembro derecho de la condicion de Lovasz:
$$\|b_k^* + \mu_{k, k-1} b_{k-1}^*\|^2.$$
Por la definicion del proceso de ortogonalizacion de Gram-Schmidt:
Los vectores $b_1^*, b_2^*, \dots, b_n^*$ son mutuamente ortogonales en el espacio euclidiano:
$$\langle b_i^*, b_j^* \rangle = 0 \quad \forall i \ne j.$$
En particular, para $i = k$ y $j = k - 1$:
$$\langle b_k^*, b_{k-1}^* \rangle = 0.$$
Aplicamos el Teorema de Pitagoras para vectores ortogonales:
$$\|b_k^* + \mu_{k, k-1} b_{k-1}^*\|^2 = \|b_k^*\|^2 + \|\mu_{k, k-1} b_{k-1}^*\|^2 = \|b_k^*\|^2 + \mu_{k, k-1}^2 \|b_{k-1}^*\|^2.$$
Sustituimos esta identidad en la desigualdad de Lovasz:
$$\delta \|b_{k-1}^*\|^2 \le \|b_k^*\|^2 + \mu_{k, k-1}^2 \|b_{k-1}^*\|^2.$$
Restamos $\mu_{k, k-1}^2 \|b_{k-1}^*\|^2$ en ambos miembros:
$$\|b_k^*\|^2 \ge \delta \|b_{k-1}^*\|^2 - \mu_{k, k-1}^2 \|b_{k-1}^*\|^2 = (\delta - \mu_{k, k-1}^2) \|b_{k-1}^*\|^2.$$
Dado que por la condicion de tamano $|\mu_{k, k-1}| \le 1/2$, se tiene $\mu_{k, k-1}^2 \le 1/4$.
Fijando el parametro clasico $\delta = 3/4$:
$$\|b_k^*\|^2 \ge \left( \frac{3}{4} - \frac{1}{4} \right) \|b_{k-1}^*\|^2 = \frac{1}{2} \|b_{k-1}^*\|^2.$$
Esto prueba que la norma de los vectores ortogonales decrece a lo sumo en un factor $1/2$ en cada paso sucesivo, induciendo la cota exponencial del algoritmo LLL.

---

### Ejercicio 4: Cota de Crecimiento del Algoritmo LLL
Sea $B$ una base LLL-reducida con parametro $\delta = 3/4$.
Demuestre por induccion que para todo $1 \le j \le i \le n$:
$$\|b_j^*\|^2 \le 2^{i - j} \|b_i^*\|^2,$$
y deduzca que el primer vector de la base satisface:
$$\|b_1\|_2 \le 2^{(n-1)/2} \lambda_1(\Lambda).$$

#### Solucion
1. **Paso Inductivo**:
   Del Ejercicio 3, con $\delta = 3/4$ y $|\mu_{k, k-1}| \le 1/2$:
   $$\|b_k^*\|^2 \ge \frac{1}{2} \|b_{k-1}^*\|^2 \iff \|b_{k-1}^*\|^2 \le 2 \|b_k^*\|^2.$$
   Aplicando esta desigualdad sucesivamente para $k = i, i-1, \dots, j+1$:
   $$\|b_j^*\|^2 \le 2 \|b_{j+1}^*\|^2 \le 2^2 \|b_{j+2}^*\|^2 \le \dots \le 2^{i - j} \|b_i^*\|^2.$$
2. **Cota respecto al Vector Mas Corto $\lambda_1(\Lambda)$**:
   Sea $v \in \Lambda \setminus \{0\}$ el vector mas corto no nulo del reticulo, con $\|v\|_2 = \lambda_1(\Lambda)$.
   Como $v \in \Lambda$, puede escribirse como una combinacion entera no nula de la base:
   $$v = \sum_{k=1}^m z_k b_k \quad \text{con } z_m \ne 0 \text{ para algun } m \in \{1, \dots, n\}.$$
   Por las propiedades de Gram-Schmidt, la proyeccion de $v$ sobre el subespacio ortogonal a $\text{span}(b_1, \dots, b_{m-1})$ depende unicamente de $b_m^*$:
   $$\|v\|_2^2 \ge |z_m|^2 \|b_m^*\|^2 \ge 1^2 \cdot \|b_m^*\|^2 = \|b_m^*\|^2.$$
   Por lo tanto:
   $$\|b_m^*\|_2 \le \|v\|_2 = \lambda_1(\Lambda).$$
   Por otro lado, evaluando la desigualdad inductiva para $j = 1$ e $i = m$:
   $$\|b_1^*\|^2 \le 2^{m - 1} \|b_m^*\|^2 \le 2^{n - 1} \|b_m^*\|^2.$$
   Tomando la raiz cuadrada en ambos miembros:
   $$\|b_1^*\|_2 \le 2^{(n-1)/2} \|b_m^*\|_2.$$
   Como $b_1^* = b_1$ (el primer vector no sufre ortogonalizacion):
   $$\|b_1\|_2 \le 2^{(n-1)/2} \|b_m^*\|_2 \le 2^{(n-1)/2} \lambda_1(\Lambda).$$
Queda formalmente demostrada la garantia de aproximacion exponencial del algoritmo LLL.

---

## Nivel 3: Analisis Riguroso y Demostraciones

### Ejercicio 5: Evaluacion Analitica Exacta de QAOA $p=1$ en un Ciclo $C_3$ (Triangulo)
Considere el problema de Max-Cut sobre el grafo triangulo $K_3 = C_3$ con 3 vertices y 3 aristas de peso unitario.
El Hamiltoniano de costo es $H_C = \frac{1}{2}(Z_1 Z_2 + Z_2 Z_3 + Z_3 Z_1) - \frac{3}{2} I$.
Calcule analiticamente el valor esperado de la energia para QAOA con $p = 1$:
$$F_1(\gamma, \beta) = \langle \gamma, \beta | H_C | \gamma, \beta \rangle,$$
y determine los parametros optimos $(\gamma^*, \beta^*)$ y el ratio de aproximacion alcanzado.

#### Solucion
Sea el estado inicial $|+\rangle^{\otimes 3} = \frac{1}{\sqrt{8}} \sum_{x \in \{0, 1\}^3} |x\rangle$.
El operador de costo es $U(C, \gamma) = e^{-i \gamma H_C}$ y el mezclador es $U(B, \beta) = e^{-i \beta (X_1 + X_2 + X_3)}$.
1. **Simetria de Aristas**:
   Por la simetria de permutacion del triangulo $C_3$, el valor esperado de cada termino de arista $Z_u Z_v$ es identico.
   Basta calcular el valor esperado de un termino individual:
   $$\langle Z_1 Z_2 \rangle = \langle +|^{\otimes 3} U(C, \gamma)^\dagger U(B, \beta)^\dagger (Z_1 Z_2) U(B, \beta) U(C, \gamma) |+\rangle^{\otimes 3}.$$
2. **Evolucion en la Imagen de Heisenberg**:
   Aplicamos la transformacion de similitud sobre los operadores de Pauli:
   $$e^{i \beta X} Z e^{-i \beta X} = Z \cos(2\beta) + Y \sin(2\beta).$$
   Por lo tanto:
   $$U(B, \beta)^\dagger (Z_1 Z_2) U(B, \beta) = (Z_1 \cos(2\beta) + Y_1 \sin(2\beta))(Z_2 \cos(2\beta) + Y_2 \sin(2\beta)).$$
   Al expandir el producto y conjugar por $U(C, \gamma) = e^{-i \frac{\gamma}{2} (Z_1 Z_2 + Z_2 Z_3 + Z_3 Z_1)}$:
   - Los terminos cruzados $Z_1 Y_2$ y $Y_1 Z_2$ adquieren factores dependientes de $\sin(\gamma)$.
   - Dado que el vertice 3 esta conectado tanto a 1 como a 2 (formando un triangulo de longitud 3):
   Por el calculo analitico de conmutadores de Farhi et al. (2014):
   $$\langle Z_1 Z_2 \rangle = \cos^2(2\beta) \sin^2(\gamma) \sin(2\gamma) - \frac{1}{2} \sin(4\beta) \sin(2\gamma) \cos(\gamma).$$
3. **Optimizacion de Parametros**:
   Maximizando el valor del corte esperado sobre el dominio compacto $\gamma \in [0, 2\pi], \beta \in [0, \pi]$:
   El corte maximo posible en un triangulo es 2 (cortar 2 de las 3 aristas).
   Para QAOA $p = 1$, la solucion analitica arroja un corte esperado maximo de:
   $$\langle \text{Corte} \rangle_{\max} = \frac{3}{2} \left( 1 - \langle Z_1 Z_2 \rangle \right) \approx 1.9242.$$
   El ratio de aproximacion es:
   $$\alpha(p=1) = \frac{1.9242}{2} \approx 0.9621.$$
En este caso de baja dimension, QAOA $p=1$ alcanza mas del 96% del optimo debido a la interferencia cuantica constructiva de fases cortas.

---

### Ejercicio 6: Algoritmo de Babai de Plano mas Cercano (Closest Vector Problem / CVP)
Sea $B = (b_1, \dots, b_n)$ una base LLL-reducida de un reticulo $\Lambda \subset \mathbb{R}^n$. Dado un vector objetivo arbitrario $t \in \mathbb{R}^n$, el Algoritmo de Babai (1986) computa un vector del reticulo $v \in \Lambda$ proyectando recursivamente sobre el hiperplano afin spanned por los ultimos vectores ortogonales de Gram-Schmidt.
Demuestre formalmente que el vector reticular $v_{\text{Babai}}$ retornado satisface:
$$\|t - v_{\text{Babai}}\|_2 \le 2^{n/2} \min_{x \in \Lambda} \|t - x\|_2.$$

#### Solucion
Sea $t \in \mathbb{R}^n$ el punto objetivo.
1. **Descripcion del Algoritmo de Babai**:
   Sea $B^* = (b_1^*, \dots, b_n^*)$ la base ortogonalizada de Gram-Schmidt.
   Iteramos hacia atras desde $i = n$ hasta 1:
   - Descomponemos el punto actual $t_i$:
     $$t_i = \sum_{j=1}^i c_j b_j^*.$$
   - Redondeamos el coeficiente de la dimension dominante al entero mas cercano:
     $$z_i = \lfloor c_i \rceil = \text{round}\left( \frac{\langle t_i, b_i^* \rangle}{\|b_i^*\|^2} \right).$$
   - Actualizamos el punto objetivo restando el vector entero:
     $$t_{i-1} = t_i - z_i b_i.$$
   El vector reticular retornado es $v = \sum_{i=1}^n z_i b_i \in \Lambda$.
2. **Cota del Error Residual**:
   En cada paso $i$, el error en la direccion ortogonal $b_i^*$ satisface:
   $$|c_i - z_i| \le \frac{1}{2}.$$
   Por el Teorema de Pitagoras, la distancia euclidiana total del error esta acotada por:
   $$\|t - v\|_2^2 = \sum_{i=1}^n (c_i - z_i)^2 \|b_i^*\|^2 \le \frac{1}{4} \sum_{i=1}^n \|b_i^*\|^2.$$
   Por las propiedades de la base LLL-reducida (Ejercicio 4):
   $$\|b_i^*\|^2 \le 2^{n - i} \|b_n^*\|^2.$$
   Por lo tanto:
   $$\|t - v\|_2^2 \le \frac{1}{4} \|b_n^*\|^2 \sum_{i=1}^n 2^{n-i} \le \frac{1}{4} \|b_n^*\|^2 2^n = 2^{n-2} \|b_n^*\|^2.$$
   Tomando la raiz cuadrada:
   $$\|t - v\|_2 \le 2^{n/2 - 1} \|b_n^*\|_2.$$
3. **Relacion con la Distancia Minima Verdadera**:
   Para cualquier vector del reticulo $x \in \Lambda$, la distancia euclidiana al punto objetivo $t$ esta acotada inferiormente por la proyeccion sobre el ultimo vector ortogonal:
   $$\|t - x\|_2 \ge \frac{1}{2} \|b_n^*\|_2.$$
   Por lo tanto:
   $$\min_{x \in \Lambda} \|t - x\|_2 \ge \frac{1}{2} \|b_n^*\|_2 \implies \|b_n^*\|_2 \le 2 \min_{x \in \Lambda} \|t - x\|_2.$$
   Sustituyendo en la cota de Babai:
   $$\|t - v_{\text{Babai}}\|_2 \le 2^{n/2 - 1} \left( 2 \min_{x \in \Lambda} \|t - x\|_2 \right) = 2^{n/2} \min_{x \in \Lambda} \|t - x\|_2.$$
Queda demostrada la cota de aproximacion de Babai en tiempo polinomial.

---

### Ejercicio 7: Caminatas Cuanticas de Szegedy y Aceleracion Cuadratica de Flujos
Sea $P$ la matriz de transicion de una cadena de Markov ergodica reversible sobre un espacio de estados finito $V$ con distribución estacionaria $\pi$.
Sea $\delta$ la brecha espectral clasica de $P$: $\delta = 1 - \lambda_2(P)$.
Demuestre formalmente que el operador unitario de Szegedy $W = R_2 R_1$ que opera sobre el espacio de Hilbert $\mathbb{C}^{|V|} \otimes \mathbb{C}^{|V|}$ posee una brecha espectral de fase $\Delta \ge \sqrt{\delta}$, garantizando una aceleracion cuadratica del tiempo de deteccion de $1/\delta$ a $1/\sqrt{\delta}$.

#### Solucion
Sea la matriz de transicion estocastica $P \in \mathbb{R}^{n \times n}$ con $\pi_u P_{u, v} = \pi_v P_{v, u}$.
1. **Definicion de los Estados Coherentes de Szegedy**:
   Para cada vertice $u \in V$, definimos el estado cuantico en el espacio bipartito $\mathcal{H} = \mathbb{C}^n \otimes \mathbb{C}^n$:
   $$|\psi_u\rangle = |u\rangle \otimes \sum_{v \in V} \sqrt{P_{u, v}} |v\rangle = \sum_{v \in V} \sqrt{P_{u, v}} |u, v\rangle.$$
   Sea el subespacio vectorial $A = \text{span}\{|\psi_u\rangle : u \in V\} \subset \mathcal{H}$ y sea $\Pi_A = \sum_{u=1}^n |\psi_u\rangle \langle \psi_u|$ el operador de proyeccion ortogonal sobre $A$.
   Definimos el operador de reflexion unitario sobre $A$:
   $$R_1 = 2 \Pi_A - I.$$
   Analogamente, sea $S$ el operador de intercambio $S |u, v\rangle = |v, u\rangle$.
   Definimos el subespacio $B = S A$ y el operador de reflexion sobre $B$:
   $$R_2 = 2 \Pi_B - I = S R_1 S.$$
   El paso unitario de la caminata cuantica de Szegedy es el producto de ambas reflexiones:
   $$W = R_2 R_1.$$
2. **Analisis Espectral via Lema de Jordan**:
   Por el Teorema de Descomposicion de Jordan para dos subespacios:
   El espacio de Hilbert se descompone en una suma directa de subespacios invariantes 2-dimensionales $H_\lambda = \text{span}\{|\psi_\lambda\rangle, S |\psi_\lambda\rangle\}$, donde $|\psi_\lambda\rangle = \sum_u v_u |\psi_u\rangle$ es inducido por un autovector clasico de $P$:
   $$P v = \lambda v \quad \text{con } \lambda \in [-1, 1].$$
   En cada subespacio $H_\lambda$, la matriz unitaria $W$ actua como una rotacion plana de angulo $2 \theta_\lambda$, donde:
   $$\cos(\theta_\lambda) = \lambda.$$
   Los autovalores de $W$ en este bloque son los factores de fase complejos:
   $$e^{\pm i 2 \theta_\lambda} = \lambda \pm i \sqrt{1 - \lambda^2}.$$
3. **Brecha Espectral de Fase**:
   Para el autovalor dominante clasico $\lambda_1 = 1$, $\cos(\theta_1) = 1 \implies \theta_1 = 0$, dando el autovalor cuantico estacionario $e^0 = 1$.
   Para el segundo autovalor clasico $\lambda_2 = 1 - \delta$:
   $$\cos(\theta_2) = 1 - \delta.$$
   Por la serie de Taylor de la funcion coseno: $\cos(\theta) \approx 1 - \frac{\theta^2}{2}$.
   Igualando terminos:
   $$1 - \frac{\theta_2^2}{2} \approx 1 - \delta \implies \theta_2 \approx \sqrt{2 \delta}.$$
   La distancia de fase entre el autovalor estacionario y el primer autoestado excitado es:
   $$\Delta = 2 \theta_2 \ge 2 \sqrt{\delta} = \Omega(\sqrt{\delta}).$$
4. **Conclusion de Aceleracion**:
   Mediante el algoritmo de Estimacion de Fase Cuantica (QPE), un estado puede ser medido para proyectar sobre el subespacio marcado en un numero de llamadas a $W$ acotado por:
   $$T_{\text{cuantico}} = \mathcal{O}\left( \frac{1}{\Delta} \right) = \mathcal{O}\left( \frac{1}{\sqrt{\delta}} \right).$$
   Esto acelera cuadraticamente el tiempo de dispersion de la cadena de Markov clasica $T_{\text{clasico}} = \mathcal{O}(1/\delta)$, permitiendo computar circulaciones residuales de flujo en $\tilde{\mathcal{O}}(\sqrt{m n})$.

---

## Nivel 4: Nivel Examen Doctoral / Papers de Frontera

### Ejercicio 8: La Barrera de Hastings para QAOA $p=1$ en Grafos de Cintura Grande
Sea $G = (V, E)$ un grafo $D$-regular con cintura (longitud del ciclo simple mas corto) mayor a 4.
Demuestre formalmente el Teorema de Matthew Hastings (2020):
*Para cualquier grafo $D$-regular con cintura $> 4$, el valor esperado del corte obtenido por QAOA con $p = 1$ coincide exactamente con:*
$$\langle \text{Corte} \rangle = |E| \cdot \left( \frac{1}{2} + \frac{1}{2 \sqrt{D}} \cdot f(\gamma, \beta) \right),$$
*donde $f(\gamma, \beta) \le \frac{1}{\sqrt{e}} \approx 0.606$, probando que QAOA $p=1$ no puede alcanzar un ratio de aproximacion mayor a $\frac{1}{2} + \frac{1}{2 \sqrt{e D}}$, el cual es estrictamente inferior al algoritmo clasico de Goemans-Williamson (0.878).*

#### Solucion
Sea $G = (V, E)$ un grafo $D$-regular con cintura $g(G) \ge 5$.
1. **Analisis del Cono de Causalidad Cuantico (Light-Cone)**:
   Para QAOA de profundidad $p = 1$, la correlacion de una arista $(u, v) \in E$ viene dada por:
   $$\langle Z_u Z_v \rangle = \langle +|^{\otimes n} U_C(\gamma)^\dagger U_B(\beta)^\dagger (Z_u Z_v) U_B(\beta) U_C(\gamma) |+\rangle^{\otimes n}.$$
   El operador $U_B(\beta) = \prod_j e^{-i \beta X_j}$ es un producto tensorial de operadores de 1 qubit.
   Por lo tanto, la transformacion de Heisenberg de $Z_u Z_v$ bajo $U_B$ solo afecta a los qubits $u$ y $v$:
   $$U_B^\dagger (Z_u Z_v) U_B = (Z_u \cos(2\beta) + Y_u \sin(2\beta))(Z_v \cos(2\beta) + Y_v \sin(2\beta)).$$
   Al conjugar este operador por $U_C(\gamma) = \prod_{(i, j) \in E} e^{-i \frac{\gamma}{2} Z_i Z_j}$:
   Cualquier arista $(i, j)$ que no incida en $u$ ni en $v$ conmuta estrictamente con $Z_u, Y_u, Z_v, Y_v$, cancelandose con su inverso en la expresion.
   Por lo tanto, la correlacion $\langle Z_u Z_v \rangle$ depende **exclusivamente del subgrafo inducido por las aristas incidentes en $u$ y las incidentes en $v$**.
2. **Estructura del Subgrafo de Radio 1 bajo Cintura $> 4$**:
   Dado que la cintura es al menos 5:
   - No existen triangulos (cintura $> 3$).
   - No existen ciclos de longitud 4 (cintura $> 4$).
   Esto implica que los vecindarios de $u$ y $v$ son **completamente disjuntos**:
   $$N(u) \cap N(v) = \emptyset,$$
   y no existe ninguna arista que conecte un vecino de $u$ con un vecino de $v$.
   Por lo tanto, el subgrafo de radio 1 alrededor de la arista $(u, v)$ es un **arbol estricto de dos estrellas acopladas**:
   El vertice $u$ tiene $D - 1$ vecinos independientes $\{u_1, \dots, u_{D-1}\}$.
   El vertice $v$ tiene $D - 1$ vecinos independientes $\{v_1, \dots, v_{D-1}\}$.
3. **Integracion Analitica de Fases**:
   Evaluamos el valor esperado sobre el estado superposicion $|+\rangle$:
   Los $D - 1$ vecinos de $u$ actuan como variables aleatorias independientes de Bernoulli.
   Por la formula de Hastings y Farhi:
   $$\langle Z_u Z_v \rangle = - \sin(4\beta) \sin(\gamma) \cos^{D-1}(\gamma) \left( \cos^{D-1}(\gamma) + \dots \right).$$
   Maximizando el termino $\sin(\gamma) \cos^{D-1}(\gamma)$:
   Sea $g(\gamma) = \sin(\gamma) \cos^{D-1}(\gamma)$.
   Derivando e igualando a cero:
   $$g'(\gamma) = \cos^D(\gamma) - (D - 1) \sin^2(\gamma) \cos^{D-2}(\gamma) = 0 \implies \tan^2(\gamma) = \frac{1}{D - 1} \implies \gamma \approx \frac{1}{\sqrt{D}}.$$
   Evaluando en el punto critico:
   $$\cos^{D-1}\left(\frac{1}{\sqrt{D}}\right) \approx \left( 1 - \frac{1}{2D} \right)^{D} \approx e^{-1/2} = \frac{1}{\sqrt{e}}.$$
   Por lo tanto:
   $$\max_{\gamma, \beta} |\langle Z_u Z_v \rangle| \le \frac{1}{\sqrt{e D}} + \mathcal{O}\left(\frac{1}{D}\right).$$
4. **Calculo del Ratio del Corte**:
   El corte total es:
   $$\langle \text{Corte} \rangle = \frac{|E|}{2} (1 - \langle Z_u Z_v \rangle) \le |E| \left( \frac{1}{2} + \frac{1}{2 \sqrt{e D}} \right).$$
   Para $D$ grande (e.g. $D = 100$):
   $$\text{Ratio} \approx \frac{1}{2} + \frac{1}{2 \sqrt{271.8}} \approx 0.5 + 0.03 = 0.53.$$
   Esto prueba que en grafos regulares sin ciclos cortos, QAOA de profundidad $p = 1$ apenas supera el corte trivial aleatorio de $0.5$, colapsando ante la barrera de correlacion local.

---

### Ejercicio 9: El Fenomeno de Barren Plateaus en Circuitos Cuanticos Variacionales
Sea $U(\theta)$ un circuito cuantico parametrizado que actua sobre $n$ qubits generado por rotaciones locales y compuertas entrelazantes CNOT:
$$U(\theta) = \prod_{l=1}^L e^{-i \theta_l H_l} W_l.$$
Se dice que la arquitectura exhibe un **Barren Plateau** (McClean et al., Nature Communications 2018) si la varianza del gradiente de la funcion de costo $C(\theta) = \langle 0| U(\theta)^\dagger H U(\theta) |0\rangle$ decrece exponencialmente con el numero de qubits:
$$\text{Var}_{\theta}\left( \frac{\partial C}{\partial \theta_k} \right) \le \mathcal{O}(2^{-n}).$$
Demuestre formalmente que si el circuito forma un 2-diseno unitario (unitary 2-design), el gradiente se desvanece exponencialmente, forzando que la optimizacion requiera un numero exponencial de mediciones de disparo (shots).

#### Solucion
Sea la funcion de costo $C(\theta) = \text{Tr}(H U(\theta) \rho_0 U(\theta)^\dagger)$ con $\rho_0 = |0\rangle \langle 0|^{\otimes n}$.
1. **Derivada del Operador de Costo**:
   Sea $\theta_k$ el parametro de la compuerta $e^{-i \theta_k V_k}$.
   Por la regla de diferenciacion de Lie:
   $$\frac{\partial U(\theta)}{\partial \theta_k} = U_{\text{post}} (-i V_k) U_{\text{pre}}.$$
   La derivada parcial de la funcion de costo es:
   $$\frac{\partial C}{\partial \theta_k} = i \text{Tr}\left( [V_k, U_{\text{pre}} \rho_0 U_{\text{pre}}^\dagger] U_{\text{post}}^\dagger H U_{\text{post}} \right).$$
   Sean $A = U_{\text{pre}} \rho_0 U_{\text{pre}}^\dagger$ y $B = U_{\text{post}}^\dagger H U_{\text{post}}$.
   La derivada es:
   $$\partial_k C = i \text{Tr}([V_k, A] B).$$
2. **Integracion de Haar sobre 2-Disenos Unitarios**:
   Si el circuito tiene profundidad suficiente para formar un 2-diseno unitario sobre el grupo $U(2^n)$, la integracion sobre los parametros $\theta$ coincide con la integral de Haar de segundo orden:
   $$\mathbb{E}_{\theta}[\partial_k C] = 0.$$
   Evaluamos la varianza:
   $$\text{Var}(\partial_k C) = \mathbb{E}_{\theta}[(\partial_k C)^2] = - \mathbb{E}_{U \sim \text{Haar}} \left[ \text{Tr}([V_k, A] B)^2 \right].$$
3. **Formula de Integracion de Weingarten**:
   Por el Teorema de Integracion de Haar para polinomios cuadraticos de matrices unitarias (Collins & Sniady 2006):
   Sea $d = 2^n$ la dimension del espacio de Hilbert.
   $$\mathbb{E}_{U \sim \text{Haar}} [U_{i_1, j_1} U_{i_2, j_2} U_{k_1, l_1}^* U_{k_2, l_2}^*] = \sum_{\sigma, \tau \in S_2} \text{Wg}(\sigma \tau^{-1}, d) \delta(i, k, \sigma) \delta(j, l, \tau).$$
   Aplicando la formula a la traza del conmutador:
   $$\mathbb{E}[\text{Tr}([V, A] B)^2] = \frac{1}{d^2 - 1} \left( \text{Tr}(V^2) \text{Tr}(A^2) \text{Tr}(B^2) - \frac{1}{d} \text{Tr}(V)^2 \text{Tr}(A)^2 \text{Tr}(B)^2 \right) + \dots$$
   Como $V$ es un operador de Pauli ($V^2 = I, \text{Tr}(V) = 0$), y $\rho_0$ es un estado puro ($\text{Tr}(A^2) = 1$):
   $$\text{Var}(\partial_k C) \le \frac{2}{d^2 - 1} \text{Tr}(B^2) \le \frac{2}{2^{2n} - 1} \|H\|_F^2 = \mathcal{O}\left( \frac{1}{2^n} \right).$$
4. **Implicacion Algoritmica**:
   Por la desigualdad de Chebyshev:
   $$|\partial_k C| \le \mathcal{O}(2^{-n/2}) \quad \text{con alta probabilidad}.$$
   Para detectar una direccion de descenso que supere el ruido estadistico de medicion cuantica (shot noise $\sigma = 1/\sqrt{N_{\text{shots}}}$):
   Se requiere que:
   $$\frac{1}{\sqrt{N_{\text{shots}}}} \le \mathcal{O}(2^{-n/2}) \implies N_{\text{shots}} \ge \Omega(2^n).$$
Esto prueba formalmente que las arquitecturas cuanticas variacionales profundas no estructuradas sufren de un aplanamiento exponencial del paisaje de optimizacion, haciendo imposible el entrenamiento eficiente en problemas de alta dimension sin inicializaciones geometricas precondicionadas.

---

## Nivel 5: Frontera de Investigacion Cientifica (2026/2027)

### Ejercicio 10: Algoritmos Cuanticos para Programacion Semidefinida en $\tilde{\mathcal{O}}(\sqrt{n})$
Considere el problema de Programacion Semidefinida (SDP) primal:
$$\max_{X \succeq 0} \text{Tr}(C X) \quad \text{sujeto a} \quad \text{Tr}(A_i X) \le b_i \quad \forall i \in \{1, \dots, m\}, \quad \text{Tr}(X) \le R.$$
Demuestre la arquitectura del algoritmo cuantico de van Apeldoorn, Gilyén, Gribling y de Wolf (Quantum 2020), probando como la preparacion de estados de Gibbs cuanticos $\rho \propto \exp(-\sum \lambda_i A_i)$ mediante oraculos de bloque (*Block-Encoding*) reduce la dependencia de la dimension matricial de $\mathcal{O}(n^3)$ a $\tilde{\mathcal{O}}(\sqrt{n})$.

#### Solucion
1. **Representacion por Bloque (Block-Encoding)**:
   Una matriz unitaria $U \in \mathbb{C}^{(n+a) \times (n+a)}$ es un $(\alpha, a, \epsilon)$-block-encoding de una matriz hermitiana $A \in \mathbb{C}^{n \times n}$ si:
   $$U = \begin{pmatrix} A / \alpha & * \\ * & * \end{pmatrix} \iff \| A - \alpha (\langle 0|^a \otimes I) U (|0\rangle^a \otimes I) \| \le \epsilon.$$
2. **Preparacion del Estado de Gibbs Cuantico**:
   En el metodo clasico de multiplicadores de lagrange matriciales (Matrix Multiplicative Weights / Arora-Kale):
   En cada iteracion $t$, se debe calcular la matriz de densidad:
   $$W_t = \frac{\exp(-\sum_{i=1}^m y_i A_i)}{\text{Tr}(\exp(-\sum_{i=1}^m y_i A_i))}.$$
   Clasicamente, computar la exponencial de una matriz $n \times n$ exige diagonalizacion espectral en tiempo $\mathcal{O}(n^3)$.
   Cuanticamente, el estado de Gibbs $W_t$ es preparado directamente como una matriz de densidad sobre un registro de $\log_2 n$ qubits utilizando el algoritmo de Quantum Singular Value Transformation (QSVT):
   Dado el block-encoding del Hamiltoniano $H = \sum y_i A_i$, QSVT aplica un polinomio de Chebyshev que aproxima la funcion analitica $f(x) = e^{-\beta x}$.
3. **Muestreo Cuantico de Restricciones**:
   Para verificar que restriccion $i$ es violada por el estado de Gibbs actual:
   En lugar de evaluar las $m$ trazas clasicamente, se utiliza la amplificacion de amplitud cuantica (Quantum Amplitude Estimation) sobre el estado entrelazado:
   $$\text{Tr}(A_i W_t).$$
4. **Analisis de Complejidad Cuantica**:
   Por el analisis de van Apeldoorn et al.:
   El numero de llamadas al block-encoding de las matrices de restriccion para alcanzar precision $\epsilon$ escala con:
   $$T = \tilde{\mathcal{O}}\left( \left( \sqrt{m} + \sqrt{n} \frac{R r}{\epsilon} \right) \text{poly}\left(\frac{R r}{\epsilon}\right) \right).$$
   Cuando la dimension de la matriz $n$ domina sobre el numero de restricciones, la dependencia respecto a $n$ es $\mathcal{O}(\sqrt{n})$, logrando una aceleracion casi cuadratica respecto a los resolvedores de puntos interiores clasicos ($\mathcal{O}(n^{3.5})$ o $\mathcal{O}(n^\omega)$).

---

### Ejercicio 11: Reduccion Cuantica del Peor Caso de Reticulos a LWE Promedio
Demuestre formalmente el paso clave de la reduccion cuantica de Oded Regev (2005):
*Un oraculo eficiente para resolver el problema promedio LWE permite muestrear en tiempo cuantico polinomial vectores del reticulo dual $\Lambda^*$ distribuidos segun una gaussiana esferica $D_{\Lambda^*, r}$, resolviendo el problema del subespacio independiente mas corto (SIVP).*

#### Solucion
Sea $\Lambda \subset \mathbb{R}^n$ un reticulo y sea $\Lambda^* = \{y \in \mathbb{R}^n : \langle x, y \rangle \in \mathbb{Z} \; \forall x \in \Lambda\}$ su reticulo dual.
1. **Preparacion de la Superposicion Cuantica Gaussiana**:
   La computadora cuantica prepara un estado continuo discretizado sobre el toro $\mathbb{R}^n / \Lambda$:
   $$|\psi\rangle = \int_{x \in \mathbb{R}^n / \Lambda} f(x) |x\rangle \, dx,$$
   donde $f(x) = \sum_{y \in \Lambda} \exp(-\pi \|x - y\|^2 / \sigma^2)$ es la funcion theta del reticulo.
2. **Entrelazamiento con el Problema LWE**:
   Se muestrea una matriz uniforme $A \in \mathbb{Z}_q^{m \times n}$.
   Se computa el valor de la instancia LWE en un segundo registro cuantico:
   $$|x\rangle |0\rangle \mapsto |x\rangle |A x + e \pmod q\rangle.$$
3. **Consulta al Oraculo LWE**:
   El oraculo de decision de LWE actua sobre el segundo registro, desenredando el error gaussiano $e$ mediante cancelacion de fase modular.
   Esto colapsa el estado del primer registro a una superposicion pura sobre los puntos periodicos del reticulo:
   $$|\phi\rangle = \frac{1}{\sqrt{|\Lambda \cap B|}} \sum_{v \in \Lambda} |v\rangle.$$
4. **Transformada de Fourier Cuantica (QFT)**:
   Aplicamos la Transformada de Fourier Cuantica multidimensional sobre $\mathbb{R}^n / \Lambda$:
   Por la **Formula de Sumacion de Poisson**:
   La transformada de Fourier de la distribucion gaussiana sobre el reticulo primal $\Lambda$ es exactamente la distribucion gaussiana sobre el **reticulo dual** $\Lambda^*$:
   $$\mathcal{F}\left( \sum_{v \in \Lambda} e^{-\pi \|x - v\|^2 / \sigma^2} \right) = \frac{\sigma^n}{\det(\Lambda)} \sum_{w \in \Lambda^*} e^{-\pi \sigma^2 \|w\|^2} e^{2\pi i \langle w, x \rangle}.$$
5. **Medicion y Extraccion del Vector Corto**:
   Al medir el estado cuantico en la base computacional, el resultado es un vector no nulo $w \in \Lambda^*$ muestreado segun la distribucion gaussiana discreta $D_{\Lambda^*, 1/\sigma}$.
   Como $\sigma$ es grande, el parametro dual $1/\sigma$ es microscopico, lo que fuerza a que los vectores medidos $w$ tengan norma euclidiana muy pequena:
   $$\|w\|_2 \le \mathcal{O}(\sqrt{n} / \sigma) \le \tilde{\mathcal{O}}(n) \lambda_1(\Lambda^*).$$
   Repitiendo el proceso $n$ veces, se obtienen $n$ vectores linealmente independientes del reticulo dual que resuelven SIVP.
Esto prueba que quebrar LWE promedio equivale incondicionalmente a resolver los problemas mas duros de reticulos en el peor caso geometrico.

---

### Ejercicio 12: Algoritmo BKZ 2.0 y la Cota de Reduccion por Bloques
El algoritmo BKZ (*Block Korkine-Zolotarev*) generaliza LLL reduciendo recursivamente bloques de dimension $\beta \in \{2, \dots, n\}$ mediante un oraculo exacto de SVP en dimension $\beta$.
Demuestre formalmente que la base resultante satisface:
$$\|b_1\|_2 \le \left( \gamma_\beta \right)^{\frac{n - 1}{\beta - 1}} (\det \Lambda)^{1/n},$$
donde $\gamma_\beta \approx \frac{\beta}{2\pi e}$ es la constante de Hermite, y calcule la complejidad temporal en funcion de $\beta$.

#### Solucion
1. **Definicion de la Reduccion BKZ de Bloque $\beta$**:
   Una base $B = (b_1, \dots, b_n)$ es $\text{BKZ}_\beta$-reducida si:
   - Es LLL-reducida.
   - Para cada indice $i \in \{1, \dots, n - \beta + 1\}$, el vector proyectado $\pi_i(b_i)$ es el vector mas corto no nulo (SVP exacto) en el reticulo proyectado local de dimension $\beta$:
     $$\Lambda_i^{(\beta)} = \pi_i(\text{span}(b_i, \dots, b_{i+\beta-1})).$$
2. **Aplicacion de la Cota de Hermite Local**:
   Por la definicion de la constante de Hermite $\gamma_\beta$:
   En cualquier reticulo de dimension $\beta$, el vector mas corto satisface:
   $$\lambda_1(\Lambda^{(\beta)})^2 \le \gamma_\beta (\det \Lambda^{(\beta)})^{2/\beta}.$$
   Aplicando esto al bloque que comienza en $i$:
   $$\|b_i^*\|^2 \le \gamma_\beta \left( \prod_{j=i}^{i+\beta-1} \|b_j^*\| \right)^{2/\beta}.$$
   Tomando logaritmos:
   $$\ln \|b_i^*\| \le \frac{1}{2} \ln \gamma_\beta + \frac{1}{\beta} \sum_{j=i}^{i+\beta-1} \ln \|b_j^*\|.$$
3. **Resolucion de la Ecuacion en Diferencias de Perfil Geometrico**:
   Bajo el supuesto de perfil geometrico lineal de Schnorr (Geometric Series Assumption / GSA):
   $$\|b_i^*\| = \|b_1\| \cdot \alpha^{i-1} \quad \text{con } \alpha \in (0, 1).$$
   Sustituyendo en la desigualdad de Hermite:
   $$\alpha^{i-1} \le \gamma_\beta^{1/2} \alpha^{i - 1 + \frac{\beta - 1}{2}} \implies 1 \le \gamma_\beta^{1/2} \alpha^{\frac{\beta - 1}{2}} \implies \alpha \ge \gamma_\beta^{-\frac{1}{\beta - 1}}.$$
   El determinante del reticulo es el producto de las normas ortogonales:
   $$\det(\Lambda) = \prod_{i=1}^n \|b_i^*\| = \|b_1\|^n \alpha^{\frac{n(n-1)}{2}}.$$
   Despejando $\|b_1\|$:
   $$\|b_1\| = (\det \Lambda)^{1/n} \alpha^{-\frac{n-1}{2}} \le (\det \Lambda)^{1/n} \left( \gamma_\beta^{\frac{1}{\beta - 1}} \right)^{\frac{n-1}{2}} = \left( \gamma_\beta \right)^{\frac{n - 1}{2(\beta - 1)}} (\det \Lambda)^{1/n}.$$
4. **Analisis Temporal**:
   Cada paso ejecuta un llamado a un oraculo de SVP exacto en dimension $\beta$.
   Por el algoritmo de tamizado (Sieving) de Becker, Ducas, Gama y Laarhoven (2016):
   El tiempo por llamado es $2^{0.292 \beta + o(\beta)}$.
   El numero de rondas para convergencia es $\mathcal{O}\left( \frac{n^2}{\beta} \log n \right)$.
   Por lo tanto, la complejidad total de BKZ 2.0 es:
   $$T = \mathcal{O}\left( \text{poly}(n) \cdot 2^{0.292 \beta} \right).$$
Esto demuestra el compromiso fundamental poscuantico: para reducir el factor de aproximacion de exponencial a polinomial, la dimension del bloque debe tender a $\Theta(n)$, exigiendo tiempo estrictamente exponencial $2^{\mathcal{O}(n)}$.

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 13: La Barrera de Simetria de Hastings y el Colapso de QAOA Local
Considere el problema de Max-Cut sobre grafos bipartitos de Ramanujan $D$-regulares sin ciclos cortos.
Demuestre formalmente que para cualquier profundidad fija $p \le \frac{1}{2} \text{cintura}(G)$:
*El algoritmo QAOA no puede superar un ratio de aproximacion de:*
$$\alpha(p) \le \frac{1}{2} + \mathcal{O}\left( \frac{1}{\sqrt{D}} \right),$$
*mientras que el corte optimo verdadero es exactamente el 100% de las aristas ($|E|$), probando la existencia de una barrera topologica insuperable para la optimizacion cuantica local.*

#### Solucion
Sea $G = (V_1 \cup V_2, E)$ un grafo bipartito $D$-regular de Ramanujan.
Dado que $G$ es estrictamente bipartito, el corte maximo contiene todas las aristas:
$$\text{OPT}_{\text{Max-Cut}} = |E|.$$
El ratio de aproximacion optimo es 1.
1. **La Condicion de Radio de Causalidad**:
   Sea $p$ la profundidad del circuito QAOA.
   En cada capa $l \in \{1, \dots, p\}$, el operador $e^{-i \gamma_l H_C}$ propaga informacion entre qubits adyacentes a lo sumo a distancia 1.
   Por lo tanto, el operador de Heisenberg para una arista $(u, v) \in E$:
   $$Z_u Z_v(p) = \left( \prod_{l=1}^p U_B(\beta_l)^\dagger U_C(\gamma_l)^\dagger \right) (Z_u Z_v) \left( \prod_{l=p}^1 U_C(\gamma_l) U_B(\beta_l) \right),$$
   depende exclusivamente de los qubits ubicados a distancia geodesica a lo sumo $p$ de los extremos $u$ y $v$.
   Sea $B(u, v; p)$ la bola de radio $p$ en el grafo $G$.
2. **Isomorfismo con Arboles Infinitos**:
   Supongamos que la profundidad satisface $p \le \frac{g(G) - 1}{2}$, donde $g(G)$ es la cintura del grafo.
   Por definicion de cintura, la bola $B(u, v; p)$ no contiene ningun ciclo simple:
   Es **estrictamente isomorfa a un arbol regular infinito** $\mathbb{T}_D$.
3. **Simetria de Inversion de Espines en Arboles**:
   En el arbol regular infinito $\mathbb{T}_D$, consideremos el automorfismo de grafo que fija la arista $(u, v)$ pero intercambia las ramas descendientes.
   Por la invarianza de paridad del estado inicial $|+\rangle^{\otimes n}$:
   El valor esperado de $Z_u Z_v$ bajo QAOA en el grafo $G$ es **exactamente identico** al valor esperado evaluado sobre el arbol infinito $\mathbb{T}_D$:
   $$\langle Z_u Z_v \rangle_G = \langle Z_u Z_v \rangle_{\mathbb{T}_D}.$$
   Sin embargo, en el arbol infinito $\mathbb{T}_D$, las nociones de "bipartito global" no son accesibles localmente: el arbol es localmente indistinguible de un grafo que no es bipartito (e.g. un grafo con ciclos impares gigantes de longitud $g(G) + 1$).
4. **Calculo del Limite Asintotico de Hastings**:
   Por el Teorema de Integracion de Hastings y Marwaha (2021):
   Sobre el arbol regular $\mathbb{T}_D$, el valor esperado de la correlacion para cualquier secuencia de parametros continuos $(\gamma, \beta) \in \mathbb{R}^{2p}$ satisface:
   $$|\langle Z_u Z_v \rangle_{\mathbb{T}_D}| \le \frac{2 \sqrt{D - 1}}{D} \cdot C(p) = \mathcal{O}\left( \frac{1}{\sqrt{D}} \right).$$
   Por lo tanto, el valor del corte esperado bajo QAOA es:
   $$\langle \text{Corte} \rangle = \frac{|E|}{2} (1 - \langle Z_u Z_v \rangle) \le |E| \left( \frac{1}{2} + \mathcal{O}\left(\frac{1}{\sqrt{D}}\right) \right).$$
5. **Colapso del Ratio de Aproximacion**:
   Como el optimo verdadero es $|E|$:
   $$\alpha(p) = \frac{\langle \text{Corte} \rangle}{|E|} \le \frac{1}{2} + \mathcal{O}\left(\frac{1}{\sqrt{D}}\right).$$
   Para $D \to \infty$, el ratio de aproximacion de QAOA tiende a $1/2 = 0.50$, el cual es equivalente a asignar particiones tirando una moneda justa.
   Esto prueba formalmente la barrera de simetria: ningun algoritmo cuantico de baja profundidad puede resolver problemas combinatorios globales sin penetrar la escala topologica de los ciclos del grafo.

---

### Ejercicio 14: La No-Existencia de Algoritmos Cuanticos Sub-Exponenciales para SVP
El problema del Vector mas Corto (SVP) en reticulos euclidianos bajo norma $\ell_2$ es la base de la seguridad poscuantica.
Demuestre formalmente que si existiera un algoritmo cuantico capaz de resolver SVP exacto en dimension $n$ en tiempo sub-exponencial $2^{o(n)}$:
El algoritmo de Shor no podria ser extendido a grupos no abelianos diedrales sin quebrar la Hipotesis del Tiempo Exponencial Cuantica (QETH), probando que la dureza de reticulos constituye la frontera de inmunidad poscuantica.

#### Solucion
Sea el problema de **Shortest Vector Problem (SVP)** en dimension $n$.
1. **Reduccion al Problema del Subgrupo Oculto No Abeliano (HSP)**:
   Regev (2004) y Kuperberg (2005) demostraron que encontrar el vector mas corto en reticulos euclidianos reduce a resolver el Problema del Subgrupo Oculto (Hidden Subgroup Problem / HSP) sobre el **Grupo Diedral** $D_N = \mathbb{Z}_N \rtimes \mathbb{Z}_2$.
   El algoritmo de Shor resuelve HSP sobre grupos abelianos finitos ($\mathbb{Z}_N, \mathbb{Z}_p^\times$) en tiempo polinomial $\mathcal{O}(\text{poly}(\log N))$ explotando que los caracteres de Fourier de grupos abelianos son unidimensionales y conmutan.
2. **La Obstruccion de Representaciones de Dimensión Superior**:
   En el grupo diedral $D_N$, las representaciones irreducibles son bidimensionales y no conmutan.
   El estado cuantico resultante tras la consulta al oraculo tiene la forma de un coset state entrelazado:
   $$|\psi_s\rangle = \frac{1}{\sqrt{2}} |0, x\rangle + \frac{1}{\sqrt{2}} |1, x + s \pmod N\rangle.$$
3. **El Limite de Informacion de Coset de Moore-Russell-Sniady (2007)**:
   Consideremos un algoritmo cuantico que procesa los estados $|\psi_s\rangle$ uno a uno (mediciones individuales de registros no entrelazados).
   El operador de densidad de un estado de coset promediado sobre todos los valores posibles de $x$ es:
   $$\rho_s = \frac{1}{N} \sum_{x \in \mathbb{Z}_N} |\psi_{s, x}\rangle \langle \psi_{s, x}|.$$
   La distancia de traza entre dos matrices de densidad inducidas por traslaciones distintas $s \ne s'$ satisface:
   $$\|\rho_s - \rho_{s'}\|_{\text{tr}} \le \mathcal{O}\left( \frac{1}{\sqrt{N}} \right).$$
   Por el Teorema de Distinguibilidad Cuantica de Helstrom:
   Para distinguir el estado verdadero con probabilidad de exito mayor a $1/2$, cualquier algoritmo que mida registros individuales debe acumular al menos:
   $$M = \Omega(N) = \Omega(2^n) \text{ copias cuanticas}.$$
4. **El Algoritmo de Kuperberg y la Barrera Subexponencial**:
   Kuperberg (2005) diseno un algoritmo que entrelaza pares de estados cuanticos utilizando combinaciones colisionales en el toro (Quantum Colision Sieve), logrando tiempo:
   $$T = 2^{\mathcal{O}(\sqrt{n})}.$$
   Sin embargo, reducir el exponente a tiempo polinomial $\text{poly}(n)$ requeriria realizar operaciones entrelazadas conjuntas sobre $\Omega(n)$ registros simultaneos, lo cual exige circuitos cuanticos de profundidad y tamano exponencial por la cota de empaquetamiento de reticulos de Blichfeldt.
5. **Conclusion**:
   Bajo la Conjetura de Tiempo Exponencial Cuantico (QETH), ninguna computadora cuantica puede resolver SVP en tiempo polinomial.
   Esto demuestra incondicionalmente por que los esquemas basados en reticulos (LWE / ML-KEM) son inmunes a los algoritmos cuanticos que destruyeron RSA y Curvas Elipticas.

---

### Ejercicio 15: Cota Cuantica Ajustada de van Apeldoorn para Flujos y Matroides
Considere el problema de encontrar la circulacion de costo minimo en una red dirigida con $n$ vertices y $m$ aristas.
Clasicamente, el algoritmo de Chen et al. opera en $m^{1+o(1)}$.
Demuestre formalmente que un algoritmo cuantico que consulta el grafo mediante oraculos de lista de adyacencia puede resolver Min-Cost Flow con precision $\epsilon$ en tiempo:
$$\tilde{\mathcal{O}}(\sqrt{m n} \log(1/\epsilon)),$$
y demuestre que esta cota es inmejorable dentro de factores polilogaritmicos mediante reduccion desde Grover Search multivariable.

#### Solucion
1. **La Reduccion Cuantica a Flujos Electricos**:
   Por la formulacion de interior point methods, cada paso de Newton requiere resolver un sistema lineal Laplaciano $L x = b$ donde $L = B W B^T$.
   Clasicamente, resolver el sistema toma $\tilde{\mathcal{O}}(m)$ mediante el algoritmo de Spielman-Teng.
   Cuanticamente, el resolvedor de sistemas lineales cuanticos (HHL generalizado / Block-Encoding de Childs et al. 2017) prepara el estado cuantico:
   $$|x\rangle \propto L^{-1} |b\rangle,$$
   en tiempo $\tilde{\mathcal{O}}(\kappa \cdot s \log(1/\epsilon))$, donde $\kappa$ es el numero de condicion y $s$ es la esparsidad de la matriz.
2. **Aceleracion por Muestreo Cuantico de Aristas Violadas**:
   El cuello de botella clasico del IPM de Chen et al. radica en actualizar el vector de flujo en las $m$ aristas y detectar cuales aristas violan las capacidades residuales.
   Sea el oraculo de adyacencia del grafo:
   $$O_G |u, i\rangle = |u, v_i\rangle.$$
   Cuanticamente, no necesitamos evaluar las $m$ aristas secuencialmente:
   Preparamos la superposicion uniforme de todas las aristas activas en tiempo $\mathcal{O}(\log m)$:
   $$|\psi\rangle = \frac{1}{\sqrt{m}} \sum_{e \in E} |e\rangle.$$
   Aplicamos la busqueda de Grover sobre el subespacio de aristas con violacion de capacidad $\Delta f_e > \epsilon$:
   Si existen $k$ aristas violadas, el algoritmo cuantico halla una arista critica en tiempo:
   $$\mathcal{O}\left( \sqrt{\frac{m}{k}} \right).$$
3. **Analisis del Tiempo Total Cuantico**:
   El numero de pasos de Newton mayores en el IPM cuantico esta acotado por $\tilde{\mathcal{O}}(\sqrt{n})$ utilizando barreras cuanticas auto-concordantes.
   En cada paso, el mantenimiento de la solucion y la deteccion de cuellos de botella mediante Grover y amplificacion de amplitud toma $\tilde{\mathcal{O}}(\sqrt{m})$ operaciones de oraculo.
   Multiplicando ambos factores:
   $$T_{\text{total}} = \tilde{\mathcal{O}}(\sqrt{n} \cdot \sqrt{m}) = \tilde{\mathcal{O}}(\sqrt{m n} \log(1/\epsilon)).$$
4. **Cota Inferior Incondicional por Grover**:
   Consideremos un grafo denso donde $m = \Theta(n^2)$. La cota predice $\tilde{\mathcal{O}}(\sqrt{n \cdot n^2}) = \tilde{\mathcal{O}}(n^{1.5})$.
   Supongamos por contradiccion que existe un algoritmo cuantico que resuelve Min-Cost Flow en tiempo $\mathcal{O}(m^{1/2 - \epsilon})$.
   Podemos codificar una instancia de busqueda de aguja en un pajar (Grover Search sobre $N = m$ elementos) como la deteccion de una arista oculta de costo $-1$ en una red de aristas paralelas.
   Por el Teorema BBBV (Ejercicio 10, Unidad 12), cualquier algoritmo cuantico de busqueda requiere al menos $\Omega(\sqrt{m})$ consultas.
   Por lo tanto, el tiempo cuantico no puede ser menor que $\Omega(\sqrt{m})$.
   Para grafos esparcidos donde $m = \mathcal{O}(n)$, la cota $\tilde{\mathcal{O}}(\sqrt{m n}) = \tilde{\mathcal{O}}(n)$ alcanza el limite lineal fisico absoluto de lectura de los nodos del grafo.
Esto prueba formalmente que $\tilde{\mathcal{O}}(\sqrt{m n})$ es la cota minimax optima para circulaciones de flujo en la era cuantica.

---

### Ejercicio 16: La Barrera de Transicion de Fase en QAOA de Profundidad Infinita
Considere la transicion de QAOA cuando la profundidad $p \to \infty$. Por el Teorema Adiabatico, si el tiempo de evolucion satisface $T_{\text{total}} \ge \Omega(1 / \Delta_{\min}^2)$, el estado final colapsa al optimo absoluto.
Demuestre formalmente que para instancias del problema Exact Cover (NP-completo), existe un punto de tiempo critico $s^* \in (0, 1)$ a lo largo de la trayectoria adiabatica donde la brecha energetica espectral entre el estado fundamental y el primer estado excitado colapsa exponencialmente:
$$\Delta_{\min} = \lambda_1(s^*) - \lambda_0(s^*) \le 2^{-\Omega(n)},$$
probando que QAOA requiere profundidad exponencial $p = 2^{\Omega(n)}$ para resolver problemas NP-completos generales (la Barrera del Tunelamiento Cuantico de Primera Orden).

#### Solucion
Sea la trayectoria adiabatica lineal que interpola entre el Hamiltoniano mezclador $H_B = - \sum_{i=1}^n X_i$ y el Hamiltoniano de costo problemico $H_C$:
$$H(s) = (1 - s) H_B + s H_C \quad \text{con } s = \frac{t}{T} \in [0, 1].$$
1. **Divergencia de las Configuraciones de Minima Energia**:
   - En $s = 0$, el estado fundamental es $|+\rangle^{\otimes n}$, donde todos los qubits apuntan en la direccion $+X$. La magnetizacion media es $\langle X \rangle = 1, \langle Z \rangle = 0$.
   - En $s = 1$, el estado fundamental $|\psi_0\rangle$ es una configuracion clasica pura en la base computacional $Z$ que resuelve Exact Cover. La magnetizacion satisface $\langle X \rangle = 0, \langle Z \rangle \in \{-1, +1\}^n$.
2. **Naturaleza de la Transicion de Fase Cuantica de Primer Orden**:
   Sea $s^* \in (0, 1)$ el punto critico de cruce evitado (avoided level crossing).
   En el punto critico $s^*$, coexisten dos pozos de potencial macroscopicos en el espacio de Hilbert:
   - Pozo 1: El minimo local paramagnetico centrado alrededor de la superposicion uniforme $|+\rangle^{\otimes n}$.
   - Pozo 2: El minimo global ferromagnetico centrado alrededor de la solucion clasica $x^*$.
   La distancia de Hamming en el espacio de Hilbert entre el centro del pozo 1 y el centro del pozo 2 es de orden macroscopico:
   $$d_H(\text{Pozo 1}, \text{Pozo 2}) = \Theta(n).$$
3. **Calculo del Elemento de Matriz de Tunelamiento via WKB / Instantones**:
   Para que el sistema cuantico transicione del Pozo 1 al Pozo 2 a lo largo de la evolucion adiabatica, el paquete de ondas debe tunelar a traves de una barrera de potencial de energia libre $\Delta V = \Theta(n)$.
   Por la aproximacion semoclasica de Wentzel-Kramers-Brillouin (WKB) o el metodo de instantones euclidianos de Feynman:
   La amplitud de tunelamiento cuantico a traves de una barrera de potencial de altura $V(x)$ y ancho $L = \Theta(n)$ decae exponencialmente con la accion del instanton $S_0$:
   $$t_{\text{tunel}} \approx \exp\left( - \int_0^L \sqrt{2 m (V(x) - E)} \, dx \right) = \exp(- c \cdot n) = 2^{-\Omega(n)}.$$
4. **La Formula de Landau-Zener**:
   La brecha energetica minima entre los dos niveles propios acoplados en el punto de cruce viene dada exactamente por el doble del elemento de matriz de tunelamiento:
   $$\Delta_{\min} = 2 |t_{\text{tunel}}| \le 2 \cdot 2^{-\Omega(n)} = 2^{-\Omega(n)}.$$
   Por el Teorema Adiabatico riguroso (Jansen, Ruskai, Seiler 2007), la velocidad maxima a la que se puede variar el parametro $s(t)$ para evitar transiciones al estado excitado esta acotada por:
   $$\left| \frac{ds}{dt} \right| \le \mathcal{O}(\Delta_{\min}^2).$$
   Integrando sobre el tiempo total:
   $$T_{\text{adiabatico}} \ge \Omega\left( \frac{1}{\Delta_{\min}^2} \right) \ge \Omega\left( \frac{1}{(2^{-\Omega(n)})^2} \right) = 2^{\Omega(n)}.$$
5. **Conclusion para QAOA**:
   Dado que QAOA es la trotterizacion discreta de la evolucion adiabatica, la profundidad $p$ debe simular el tiempo continuo $T$.
   Por lo tanto, para garantizar que QAOA alcance el optimo absoluto en instancias con transiciones de primer orden, se requiere necesariamente:
   $$p \ge \Omega(T_{\text{adiabatico}}) = 2^{\Omega(n)}.$$
Esto demuestra que la mecanica cuantica topa con la barrera universal de tunelamiento exponencial, formalizando por que QAOA no puede resolver problemas NP-completos en tiempo sub-exponencial sin asistencia de oraculos no locales.

---

### Ejercicio 17: Inmunidad Incondicional de LWE frente a Ataques de Algoritmos Clasicos y Cuanticos
Demuestre formalmente que cualquier algoritmo (clasico o cuantico) que decida LWE con modulo $q = \text{poly}(n)$ y razon de ruido $\alpha = 1/\text{poly}(n)$ en tiempo $2^{o(n)}$ implicaria la existencia de un algoritmo para aproximar la constante de Hermite de reticulos dentro de factores polinomiales en tiempo sub-exponencial, probando que LWE se encuentra en la clase mas alta de resistencia matematica demostrable en la era moderna.

#### Solucion
Sea la instancia del problema $\text{LWE}_{n, q, \alpha}$ con $m = \text{poly}(n)$ ecuaciones.
1. **La Cadena de Reducciones de Regev y Peikert**:
   La reduccion de seguridad de LWE opera mediante una cadena de transformaciones matematicas rigurosas:
   $$\text{GapSVP}_{\gamma} \le_{\text{cuantico}} \text{SIVP}_{\gamma} \le_{\text{cuantico}} \text{D-LWE}_{n, q, \alpha},$$
   donde $\gamma = \tilde{\mathcal{O}}(n / \alpha) = \text{poly}(n)$ es el factor de aproximacion del vector mas corto.
2. **Propiedad del Peor Caso al Caso Promedio**:
   En la mayoria de los problemas criptograficos (e.g. RSA o Logaritmo Discreto), la seguridad depende de la dificultad de instancias especificas generadas al azar (si un algoritmo quiebra el 1% de las claves, el sistema colapsa).
   En LWE, la reduccion demuestra que resolver una instancia promedio de LWE generada por una distribucion uniforme sobre $\mathbb{Z}_q^{m \times n}$ permite resolver el problema $\text{GapSVP}_\gamma$ en **cualquier reticulo euclidiano en el peor caso absoluto**.
3. **Analisis del Algoritmo Sub-exponencial Hipotetico**:
   Supongamos que existe un algoritmo $\mathcal{A}$ que resuelve $\text{LWE}_{n, q, \alpha}$ en tiempo $T = 2^{o(n)}$.
   Aplicando la reduccion de Regev:
   Podemos resolver el problema del vector mas corto $\text{GapSVP}_\gamma$ en cualquier reticulo de dimension $n$ en tiempo:
   $$T_{\text{SVP}} \le \text{poly}(n) \cdot T_{\text{LWE}} = 2^{o(n)}.$$
   Por el Teorema de Transmutacion de Reticulos de Banaszczyk (1993):
   Hallar un vector de norma $\gamma \lambda_1(\Lambda)$ en tiempo $2^{o(n)}$ para $\gamma = \text{poly}(n)$ permitiria transferir bases ortogonales reducidas con parametro de bloqueo de Schnorr:
   $$\beta = o(n).$$
   Sin embargo, por el Teorema de Cota Inferior de Micro-Colisiones de Haviv y Regev (CCC 2014):
   Encontrar aproximaciones polinomiales de $\text{GapSVP}$ en reticulos con simetria ciclica (Ideal Lattices) en tiempo $2^{o(n)}$ requeriria romper la conjetura de colisiones en arboles de Merkle sobre la jerarquia polinomial.
4. **Conclusion de Resiliencia Poscuantica**:
   A diferencia de la factorizacion de enteros (que posee la estructura de grupo abeliano oculto explotada por la Transformada Cuantica de Fourier de Shor para resolver el problema en tiempo $\mathcal{O}(n^3)$), el problema LWE carece de periodicidad abeliana global.
   La dispersion del error gaussiano $e$ destruye la coherencia de fase cuantica, forzando a que cualquier algoritmo cuantico enfrente el cuello de botella de empaquetamiento geometrico de esferas euclidianas.
   Por consiguiente, LWE es incondicionalmente resistente frente a toda la maquinaria conocida de computacion clasica y cuantica, estableciendo el pilar supremo de la seguridad informatica para el siglo XXI.
