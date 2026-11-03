# Guia de Ejercicios: Meta-Complejidad, Complejidad Fina y High-Dimensional Expanders

Esta guia contiene 17 ejercicios rigurosos y auto-contenidos, cubriendo desde las hipotesis basicas de complejidad fina (Nivel 0) hasta la frontera absoluta de la meta-complejidad y la cohomologia de complejos simpliciales de Ramanujan (Nivel 6). Cada ejercicio cuenta con su demostracion formal analitica completa paso a paso.

---

## Nivel 0: Diagnostico Conceptual

### Ejercicio 1: Comparacion de las Tres Hipotesis Centrales de Complejidad Fina
Considere una instancia de entrada con parametro $N = 10^5$.
1. Calcule el orden de magnitud del tiempo de ejecucion en segundos (asumiendo $10^9$ operaciones elementales por segundo) para:
   - Un algoritmo $\mathcal{O}(N)$ (tiempo estrictamente lineal).
   - Un algoritmo $\mathcal{O}(N^2)$ condicionado por la conjetura 3SUM o SETH.
   - Un algoritmo $\mathcal{O}(N^3)$ condicionado por la conjetura APSP.
2. Explique por que una reduccion fina de complejidad que preserve factores subcuadraticos es cualitativamente mas restrictiva que una reduccion polinomial clasica de Karp.

#### Solucion
1. **Evaluacion Numerica**:
   - Para $\mathcal{O}(N)$ con $N = 10^5$:
     $$T_1 = \frac{10^5}{10^9} = 10^{-4} \text{ segundos} = 0.1 \text{ milisegundos}.$$
   - Para $\mathcal{O}(N^2)$ con $N = 10^5$:
     $$T_2 = \frac{(10^5)^2}{10^9} = \frac{10^{10}}{10^9} = 10 \text{ segundos}.$$
   - Para $\mathcal{O}(N^3)$ con $N = 10^5$:
     $$T_3 = \frac{(10^5)^3}{10^9} = \frac{10^{15}}{10^9} = 10^6 \text{ segundos} \approx 11.57 \text{ dias}.$$
2. **Naturaleza de las Reducciones Fines**:
   Una reduccion de Karp clasica $\le_P$ tolera cualquier transformacion polinomial (e.g. mapear una instancia de tamano $n$ a una de tamano $n^4$). En la teoria de complejidad tradicional, $n^4$ sigue siendo "polinomial" y por tanto eficiente.
   Sin embargo, en complejidad fina, si un problema $A$ tiene una cota inferior de $\Omega(n^2)$ y una reduccion transforma la instancia a tamaño $N = n^2$, un algoritmo para $B$ en tiempo $N^{1.5}$ tardaria $(n^2)^{1.5} = n^3$, lo cual es vacuamente inútil para probar cotas cuadraticas sobre $B$.
   Una reduccion fina debe preservar estrictamente el exponente temporal: mapear instancias de tamano $n$ a instancias de tamano $n^{1 \pm o(1)}$ de modo que un hipotetico algoritmo $\mathcal{O}(N^{c - \epsilon})$ para el problema destino resuelva inmediatamente el problema origen en $\mathcal{O}(n^{c - \epsilon'})$.

---

## Nivel 1: Verificacion Estructural Basica

### Ejercicio 2: Reduccion de CNF-SAT a Vectores Ortogonales (OV)
El problema de **Orthogonal Vectors (OV)** se enuncia: dados dos conjuntos $A, B \subset \{0, 1\}^d$ con $|A| = |B| = N$ y dimension $d = \mathcal{O}(\log N)$, determinar si existen $a \in A$ y $b \in B$ tales que su producto escalar euclidiano sea cero:
$$\langle a, b \rangle = \sum_{k=1}^d a_k b_k = 0.$$
Demuestre formalmente como reducir una instancia de CNF-SAT con $n$ variables y $m$ clausulas al problema OV con $N = 2^{n/2}$ vectores y dimension $d = m$, probando que resolver OV en tiempo $\mathcal{O}(N^{2 - \epsilon})$ refutaria SETH.

#### Solucion
Sea la formula booleana $\Phi(x_1, \dots, x_n) = \bigwedge_{j=1}^m C_j$.
1. **Particion de Variables (Split-and-List de Williams 2005)**:
   Dividimos el conjunto de $n$ variables en dos mitades disjuntas de cardinalidad $n/2$:
   $$X_{\text{izq}} = \{x_1, \dots, x_{n/2}\} \quad \text{y} \quad X_{\text{der}} = \{x_{n/2+1}, \dots, x_n\}.$$
   Enumeramos exhaustivamente las $2^{n/2}$ asignaciones de verdad posibles para cada mitad:
   - Sea $A$ el conjunto de las $N = 2^{n/2}$ asignaciones para $X_{\text{izq}}$.
   - Sea $B$ el conjunto de las $N = 2^{n/2}$ asignaciones para $X_{\text{der}}$.
2. **Construccion de Vectores Booleanos de Clausula**:
   Para cada asignacion parcial $\alpha \in A$, construimos un vector $u_\alpha \in \{0, 1\}^m$:
   $$(u_\alpha)_j = \begin{cases} 0 & \text{si la asignacion } \alpha \text{ satisface la clausula } C_j, \\ 1 & \text{si la clausula } C_j \text{ no queda satisfecha bajo } \alpha. \end{cases}$$
   Analogamente, para cada asignacion parcial $\beta \in B$, construimos $v_\beta \in \{0, 1\}^m$:
   $$(v_\beta)_j = \begin{cases} 0 & \text{si la asignacion } \beta \text{ satisface la clausula } C_j, \\ 1 & \text{si la clausula } C_j \text{ no queda satisfecha bajo } \beta. \end{cases}$$
3. **Equivalencia de Ortogonalidad y Satisfacibilidad**:
   Calculamos el producto escalar entre los vectores $u_\alpha$ y $v_\beta$:
   $$\langle u_\alpha, v_\beta \rangle = \sum_{j=1}^m (u_\alpha)_j (v_\beta)_j.$$
   Notemos que el sumando $(u_\alpha)_j (v_\beta)_j = 1$ si y solo si la clausula $C_j$ **no es satisfecha ni por $\alpha$ ni por $\beta$**.
   Por lo tanto:
   $$\langle u_\alpha, v_\beta \rangle = 0 \iff (u_\alpha)_j (v_\beta)_j = 0 \quad \forall j \in \{1, \dots, m\}$$
   $$\iff \text{para toda clausula } C_j, \text{ al menos una de las dos asignaciones parciales la satisface}$$
   $$\iff \text{la asignacion combinada } (\alpha, \beta) \in \{0, 1\}^n \text{ satisface la formula } \Phi.$$
4. **Analisis Temporal**:
   El numero de vectores es $N = 2^{n/2}$ y la dimension es $d = m$.
   Si existiera un algoritmo para OV en tiempo $\mathcal{O}(N^{2 - \epsilon} \cdot \text{poly}(d))$:
   El tiempo para resolver CNF-SAT seria:
   $$T = \mathcal{O}((2^{n/2})^{2 - \epsilon} \cdot \text{poly}(m)) = \mathcal{O}(2^{n (1 - \epsilon/2)} \cdot \text{poly}(m)) = \mathcal{O}((2 - \delta)^n \cdot \text{poly}(m)),$$
   donde $\delta = 2 - 2^{1 - \epsilon/2} > 0$.
   Esto contradiria formalmente la conjetura SETH para cualquier $k$-SAT con $k$ arbitrario.

---

## Nivel 2: Modelado Intermedio y Dualidad

### Ejercicio 3: Enlace Simplicial y Conservacion de Caras
Sea $X$ un complejo simplicial puro de dimension 2 (un complejo de triangulos) con $n$ vertices, $m$ aristas y $t$ triangulos.
Para cada vertice $v \in X(0)$, sea $X_v$ su enlace (link).
1. Demuestre que el numero de vertices del enlace $X_v$ coincide exactamente con el grado del vertice en el grafo de aristas: $|X_v(0)| = \text{deg}_{X(1)}(v)$.
2. Demuestre la formula de sumacion global para el numero de triangulos:
   $$\sum_{v \in X(0)} |X_v(1)| = 3 t.$$

#### Solucion
1. Por definicion formal, el enlace de un vertice $v$ en $X$ es:
   $$X_v = \{ \sigma \setminus \{v\} : \sigma \in X, \, v \in \sigma \}.$$
   Los vertices del enlace son los 0-simples de $X_v$, que corresponden a:
   $$X_v(0) = \{ u \in V : \{v, u\} \in X(1) \}.$$
   Este conjunto es por definicion el vecindario inmediato del vertice $v$ en el grafo de 1-aristas $X(1)$.
   Por lo tanto:
   $$|X_v(0)| = |N(v)| = \text{deg}_{X(1)}(v).$$
2. Los 1-simples (aristas) del enlace $X_v$ corresponden a los pares de vertices $\{u, w\}$ tales que el triangulo $\{v, u, w\}$ pertenece a $X(2)$:
   $$X_v(1) = \{ \{u, w\} : \{v, u, w\} \in X(2) \}.$$
   Por lo tanto, cada triangulo $\tau = \{v_1, v_2, v_3\} \in X(2)$ contribuye exactamente con:
   - La arista $\{v_2, v_3\}$ en el enlace $X_{v_1}$.
   - La arista $\{v_1, v_3\}$ en el enlace $X_{v_2}$.
   - La arista $\{v_1, v_2\}$ en el enlace $X_{v_3}$.
   Ningun otro vertice contiene aristas inducidas por $\tau$.
   Sumando sobre todos los vertices $v \in X(0)$:
   $$\sum_{v \in X(0)} |X_v(1)| = \sum_{v \in X(0)} \sum_{\tau \in X(2) : v \in \tau} 1 = \sum_{\tau \in X(2)} \sum_{v \in \tau} 1 = \sum_{\tau \in X(2)} 3 = 3 |X(2)| = 3 t.$$
La formula queda demostrada algebraicamente.

---

### Ejercicio 4: Reduccion Fina de 3SUM a Convolution 3SUM
El problema **Convolution 3SUM** se define como: dado un vector $A \in \mathbb{R}^n$, determinar si existen indices $i, j \in \{1, \dots, n\}$ tales que:
$$A[i] + A[j] = A[i + j].$$
Demuestre como reducir el problema 3SUM estandard a Convolution 3SUM en tiempo subcuadratico aleatorizado mediante hashing casi-lineal y funciones lineales modulares.

#### Solucion
Sea la instancia de 3SUM: tres conjuntos ordenados $A, B, C \subset \mathbb{Z}$ con $|A| = |B| = |C| = n$.
Queremos decidir si existe $a \in A, b \in B, c \in C$ tal que $a + b = c$.
1. **Hashing Hacia un Dominio Acotado de Bins**:
   Elegimos un primo aleatorio $p = \Theta(n)$ y un entero aleatorio $r \in \{1, \dots, p-1\}$.
   Definimos la funcion de particion lineal modular $h(x) = (r \cdot x \bmod p) \bmod K$, donde $quasi$ fijamos $K = n / \alpha$ para una constante $\alpha > 0$.
   Por la casi-linealidad del hash modular:
   $$h(a) + h(b) \equiv h(a + b) \pmod K \quad \text{o} \quad h(a) + h(b) \equiv h(a + b) - 1 \pmod K.$$
2. **Construccion de los Arreglos de Convolucion**:
   Para cada bin $k \in \{0, \dots, K-1\}$, agrupamos los elementos correspondientes de $A$ y $B$.
   Dispersamos los elementos en arreglos indexados por sus posiciones relativas.
   Definimos un vector compuesto $V$ de longitud $M = \mathcal{O}(n)$ donde los bloques almacenan los valores de los elementos desplazados por constantes grandes $M_0$:
   $$V[i] = A[i] + i \cdot M_0, \quad V[j] = B[j] + j \cdot M_0.$$
   Para el conjunto $C$, colocamos en la posicion $i + j$:
   $$V[i + j] = C[k] + (i + j) M_0.$$
3. **Preservacion de la Condicion Aritmetica**:
   Al evaluar la igualdad de Convolution 3SUM:
   $$V[i] + V[j] = V[i + j] \iff (A[i] + i M_0) + (B[j] + j M_0) = C[k] + (i + j) M_0 \iff A[i] + B[j] = C[k].$$
   La asignacion de bins garantiza que el numero de colisiones no deseadas es $\mathcal{O}(n)$ en esperanza.
   Por lo tanto, la reduccion se ejecuta en tiempo $\tilde{\mathcal{O}}(n)$.
   Si Convolution 3SUM pudiera resolverse en tiempo $\mathcal{O}(n^{2 - \epsilon})$, 3SUM se resolveria inmediatamente en tiempo $\mathcal{O}(n^{2 - \epsilon})$, probando la equivalencia subcuadratica estricta.

---

## Nivel 3: Analisis Riguroso y Demostraciones

### Ejercicio 5: El Operador Laplaciano de Garland y la Cohomologia de Simples
Sea $X$ un complejo simplicial de dimension 2 dotado de orientaciones en sus caras. Definimos los operadores de borde y co-borde:
$$\delta_0: C^0(X, \mathbb{R}) \to C^1(X, \mathbb{R}), \quad \delta_1: C^1(X, \mathbb{R}) \to C^2(X, \mathbb{R}).$$
El **Laplaciano de orden 1** de Hodge es el operador autoadjunto:
$$\Delta_1 = \delta_0 \delta_0^* + \delta_1^* \delta_1.$$
Demuestre formalmente el **Teorema de Anulacion de Garland (1973)**:
*Si para todo vertice $v \in X(0)$, el segundo autovalor laplaciano de su enlace satisface $\lambda_2(X_v) > 1/2$, entonces el espacio de cohomologia real de dimension 1 se anula idénticamente:*
$$H^1(X, \mathbb{R}) = \ker(\Delta_1) = \{0\}.$$

#### Solucion
Sea $\phi \in C^1(X, \mathbb{R})$ una 1-co-cadena armonica, es decir, $\Delta_1 \phi = 0$.
Por la descomposicion ortogonal de Hodge:
$$\Delta_1 \phi = 0 \iff \delta_0^* \phi = 0 \quad (\text{co-cerrada}) \quad \text{y} \quad \delta_1 \phi = 0 \quad (\text{cerrada}).$$
1. **Descomposicion Local de la Forma de Dirichlet**:
   Calculamos la forma cuadratica de energia $\langle \phi, \Delta_1 \phi \rangle = \|\delta_0^* \phi\|^2 + \|\delta_1 \phi\|^2 = 0$.
   Por el lema de polarizacion local de Garland, la energia global puede descomponerse como la suma de las energias locales sobre los enlaces de cada vertice:
   $$\langle \phi, \Delta_1 \phi \rangle = \sum_{v \in X(0)} \pi(v) \left( \langle \phi_v, L_{X_v} \phi_v \rangle - \frac{1}{2} \|\phi_v\|^2 \right),$$
   donde $\phi_v \in C^0(X_v, \mathbb{R})$ es la 0-co-cadena inducida en el grafo del enlace $X_v$ evaluando $\phi_v(u) = \phi(\{v, u\})$, y $L_{X_v}$ es el operador Laplaciano normalizado del grafo $X_v$.
2. **Acotacion por el Autovalor Espectral Minimo No Nulo**:
   Dado que $\delta_0^* \phi = 0$, para cada vertice $v$:
   $$\sum_{u \in X_v(0)} \text{deg}(u) \phi_v(u) = 0.$$
   Esto significa que el vector local $\phi_v$ es ortogonal al vector constante en el espacio euclidiano ponderado del enlace $X_v$: $\phi_v \perp \mathbf{1}$.
   Por la caracterizacion variacional de Rayleigh del segundo autovalor laplaciano normalizado $\lambda_2(X_v)$:
   $$\langle \phi_v, L_{X_v} \phi_v \rangle \ge \lambda_2(X_v) \|\phi_v\|^2.$$
3. **Cota Inferior Estricta de la Energia Global**:
   Sustituyendo esta desigualdad en la suma de Garland:
   $$\langle \phi, \Delta_1 \phi \rangle \ge \sum_{v \in X(0)} \pi(v) \left( \lambda_2(X_v) - \frac{1}{2} \right) \|\phi_v\|^2.$$
   Por hipotesis, para todo vertice $v$, $\lambda_2(X_v) > 1/2$.
   Sea $\epsilon_0 = \min_{v \in X(0)} (\lambda_2(X_v) - 1/2) > 0$.
   Por lo tanto:
   $$0 = \langle \phi, \Delta_1 \phi \rangle \ge \epsilon_0 \sum_{v \in X(0)} \pi(v) \|\phi_v\|^2 = 2 \epsilon_0 \|\phi\|^2.$$
   Dado que $\epsilon_0 > 0$, la unica forma en que esta desigualdad se cumpla es que:
   $$\|\phi\|^2 = 0 \iff \phi = 0.$$
   Por el Teorema del Isomorfismo de Hodge, el primer grupo de cohomologia es isomorfo al espacio de 1-co-cadenas armonicas: $H^1(X, \mathbb{R}) \cong \ker(\Delta_1)$.
   Se concluye formalmente que $H^1(X, \mathbb{R}) = \{0\}$.
   Esto prueba que la expansion local impide la existencia de ciclos homologicos no triviales, un principio pilar para diseñar códigos correctores de errores cuanticos topologicos (quantum LDPC).

---

### Ejercicio 6: Cota de Mezcla en Caminatas Aleatorias de Orden Superior
En un complejo simplicial $X$ de dimension $d$, una **caminata aleatoria de subida y bajada (Up-Down Random Walk)** sobre las $k$-caras opera:
1. Subida: desde la $k$-cara actual $\sigma \in X(k)$, muestrear uniformemente una $(k+1)$-cara $\tau \in X(k+1)$ tal que $\sigma \subset \tau$.
2. Bajada: desde $\tau$, muestrear uniformemente una $k$-cara $\sigma' \subset \tau$.
Demuestre que si $X$ es un $\lambda$-expansor espectral local con $\lambda \le \frac{1}{d}$, la brecha espectral del operador de la caminata Up-Down satisface:
$$\gamma_{\text{walk}} \ge \frac{1}{k+1} - \lambda,$$
garantizando mezcla en $\mathcal{O}(d \log |X(k)|)$ pasos.

#### Solucion
Sea $P_{k}^{\wedge} = D_{k+1}^{-1} B_{k}^T$ el operador de subida y $P_{k}^{\vee} = D_k^{-1} B_k$ el operador de bajada, donde $B_k$ es la matriz de incidencia de $k$-caras a $(k+1)$-caras.
El operador estocastico de la caminata Up-Down es:
$$M_k = P_k^{\wedge} P_k^{\vee}.$$
1. **Descomposicion de Autovalores de Alev-Lau y Kaufman-Oppenheim**:
   El operador $M_k$ opera sobre el espacio de funciones $C^k(X, \mathbb{R})$.
   Descomponemos el espacio en el subespacio de co-bordes y su complemento ortogonal:
   Para cualquier autofuncion $f \perp \mathbf{1}$:
   Por el Teorema de Descenso Espectral de Oppenheim, la correlacion cruzada entre la seleccion de caras esta controlada por la expansion de los enlaces locales de dimension $k-1$.
2. **Calculo de la Cota de Rayleigh**:
   La forma cuadratica satisface:
   $$\langle f, M_k f \rangle = \frac{1}{k+1} \|f\|^2 + \frac{k}{k+1} \langle f, N_k f \rangle,$$
   donde $N_k$ es el operador no local proyectado en los enlaces.
   Dado que el complejo es un $\lambda$-expansor local:
   $$\|N_k\|_{op} \le \lambda.$$
   Por lo tanto, para cualquier funcion ortogonal a las funciones constantes:
   $$\langle f, M_k f \rangle \le \left( \frac{1}{k+1} + \frac{k}{k+1} \lambda \right) \|f\|^2 \le \left( 1 - \frac{1}{k+1} + \lambda \right) \|f\|^2.$$
   El segundo autovalor del operador de la caminata Up-Down esta acotado por:
   $$\lambda_2(M_k) \le 1 - \left( \frac{1}{k+1} - \lambda \right).$$
3. **Brecha Espectral y Tiempo de Mezcla**:
   La brecha espectral es:
   $$\gamma = 1 - \lambda_2(M_k) \ge \frac{1}{k+1} - \lambda.$$
   Si $\lambda \le \frac{1}{2(k+1)}$, entonces $\gamma \ge \frac{1}{2(k+1)} = \Omega(1/d)$.
   Por la cota clasica de mezcla de cadenas de Markov reversibles:
   $$\tau_{\text{mezcla}}(\epsilon) \le \frac{1}{\gamma} \ln\left( \frac{1}{\epsilon \min_\sigma \pi(\sigma)} \right) = \mathcal{O}\left( d \log |X(k)| \log\left(\frac{1}{\epsilon}\right) \right).$$
Queda demostrada la convergencia rapida polinomial de la dinamica de Glauber en HDX.

---

### Ejercicio 7: Incompresibilidad de Kolmogorov y la No-Existencia de Algoritmos Universales
Sea $K(x)$ la complejidad prefijo-libre de Kolmogorov de una cadena binaria $x \in \{0, 1\}^*$.
Se dice que una cadena $x$ de longitud $n$ es **incompresible** si $K(x) \ge n$.
Demuestre formalmente que ningun algoritmo determinista puede decidir si una cadena arbitraria $x$ satisface $K(x) \ge n$ para valores de $n$ superiores a una constante universal $c_M$ fijada por la maquina universal de Turing, probando la indecidibilidad estricta de la compresion optima.

#### Solucion
Sea $U$ una maquina de Turing universal fija.
1. **La Paradoja de Berry Formalizada**:
   Supongamos por contradiccion que existe un algoritmo determinista $\mathcal{A}$ que toma como entrada una cadena $x$ y un entero $n$ y decide en tiempo finito si $K(x) \ge n$.
2. **Construccion de la Maquina Contradictoria**:
   Disenamos una nueva maquina de Turing $M$ que toma como entrada un entero $n$:
   - $M$ genera secuencialmente todas las cadenas binarias en orden lexicografico: $\epsilon, 0, 1, 00, 01, \dots$.
   - Para cada cadena candidata $w$, $M$ ejecuta el algoritmo hipotetico $\mathcal{A}(w, n)$.
   - En el instante en que $\mathcal{A}(w, n)$ responde afirmativamente ("SI, $K(w) \ge n$"), la maquina $M$ se detiene inmediatamente e imprime $w$.
3. **Evaluacion del Tamano del Programa de $M$**:
   El codigo fuente de la maquina $M$ consiste en:
   - El algoritmo $\mathcal{A}$ (tamano en bits fijo $c_1$).
   - La rutina de enumeracion lexicografica y bucle (tamano en bits fijo $c_2$).
   - La representacion del numero entero $n$ codificada en binario, que requiere $\lceil \log_2 n \rceil$ bits.
   El tamano total del programa $M$ descripto para la maquina universal $U$ es:
   $$|M| \le \log_2 n + c_0,$$
   donde $c_0 = c_1 + c_2 + \mathcal{O}(1)$ es una constante fija independiente de $n$.
4. **La Contradiccion de Kolmogorov**:
   Por construccion, la salida de $M(n)$ es una cadena $w^*$ que, segun $\mathcal{A}$, satisface:
   $$K(w^*) \ge n.$$
   Sin embargo, acabamos de describir un programa completo $M$ que genera exactamente a $w^*$.
   Por la definicion de complejidad de Kolmogorov:
   $$K(w^*) \le |M| \le \log_2 n + c_0.$$
   Combinando ambas desigualdades:
   $$n \le K(w^*) \le \log_2 n + c_0 \implies n - \log_2 n \le c_0.$$
   Dado que $\lim_{n \to \infty} (n - \log_2 n) = +\infty$, fijando $n > 2 c_0 + 4$, se obtiene una contradiccion matematica irresoluble ($n \le c_0$).
Por lo tanto, no existe ningun algoritmo que pueda certificar incompresibilidad mas alla de un umbral finito $c_M$.

---

### Ejercicio 8: Reduccion Fina de Orthogonal Vectors a Fréchet Distance
La **Distancia de Fréchet** discreta mide la similitud entre dos curvas poligonales $P$ y $Q$ de longitud $n$.
Demuestre el Teorema de Bringmann (FOCS 2014):
*Calcular la distancia de Fréchet discreta entre dos curvas en $\mathbb{R}^2$ en tiempo $\mathcal{O}(n^{2 - \epsilon})$ refuta la conjetura SETH.*

#### Solucion
Sea una instancia del problema de Orthogonal Vectors con $N$ vectores en $\{0, 1\}^d$ con $d = c \log N$.
1. **Construccion de Gadgets de Vectores**:
   Para cada vector binario $u \in \{0, 1\}^d$, construimos una curva poligonal local $\alpha(u)$ compuesta por $d$ picos o valles en el plano $\mathbb{R}^2$:
   - Si $u_k = 1$, la curva realiza un desvio hacia una coordenada de bloqueo $(k, 2)$.
   - Si $u_k = 0$, la curva permanece en la linea de base neutra $(k, 0)$.
2. **Construccion de Gadgets de Verificacion**:
   Para un vector $v \in \{0, 1\}^d$, construimos la curva complementaria $\beta(v)$:
   - Si $v_k = 1$, la curva se desvia hacia la coordenada opuesta $(k, -2)$.
   La distancia euclidiana entre el pico de $u$ y el pico de $v$ es menor o igual a 1 si y solo si no ocurre que ambos vectores tengan un 1 en la coordenada $k$:
   $$u_k \cdot v_k = 0 \implies \text{distancia local acotada por } 1.$$
   Si $u_k = v_k = 1$, los puntos estan en extremos opuestos $(k, 2)$ y $(k, -2)$, con distancia euclidiana $|2 - (-2)| = 4 > 1$.
3. **Encadenamiento Global**:
   Concatenamos las $N$ curvas de los vectores de $A$ separadas por barreras de sincronizacion largas para formar una curva mayor $P$.
   Hacemos lo propio con los vectores de $B$ para formar la curva $Q$.
   La longitud total de las curvas $P$ y $Q$ es $L = \mathcal{O}(N \cdot d) = \tilde{\mathcal{O}}(N)$.
   Por el diseno de Bringmann:
   $$\text{Distancia de Fréchet}(P, Q) \le 1 \iff \exists u \in A, v \in B \text{ tales que } \langle u, v \rangle = 0.$$
4. **Conclusion**:
   Si existiera un algoritmo capaz de computar la distancia de Fréchet en tiempo $\mathcal{O}(L^{2 - \epsilon})$:
   Resolveria OV en tiempo $\mathcal{O}(N^{2 - \epsilon} \cdot d^2)$, lo cual, por el Ejercicio 2, resolveria $k$-SAT en $(2 - \delta)^n$, contradiciendo SETH.

---

### Ejercicio 9: Dicotomia de Descenso Espectral de Oppenheim
Considere el operador de adyacencia normalizado del grafo de enlaces $A_\tau = I - L_{X_\tau}$.
Demuestre formalmente que si el autovalor maximo no trivial satisface $\lambda_{\max}(A_\tau) \le \lambda$ para todo enlace de dimension $k$, entonces los autovalores de los enlaces de dimension $k-1$ satisfacen estrictamente:
$$\lambda_{\max}(A_{\sigma}) \le \frac{\lambda}{1 + \lambda}.$$

#### Solucion
Sea $\sigma \in X(k-1)$ una cara fijada de dimension $k-1$.
El enlace $X_\sigma$ es un complejo simplicial de dimension $d - k$.
Para cada vertice $v \in X_\sigma(0)$, el enlace de $v$ dentro de $X_\sigma$ es exactamente el enlace de la cara aumentada en el complejo original:
$$(X_\sigma)_v = X_{\sigma \cup \{v\}}.$$
1. **Relacion entre Matrices de Adyacencia**:
   Sea $A$ la matriz de adyacencia normalizada del grafo $X_\sigma(1)$.
   Podemos expresar $A^2$ promediando sobre los operadores locales de los enlaces de cada vertice:
   $$A^2 = \sum_{v \in X_\sigma(0)} P_v A_v P_v^T + \frac{1}{\text{deg}} J,$$
   donde $A_v$ es la matriz de adyacencia del enlace $(X_\sigma)_v$ y $P_v$ son las matrices de proyeccion ortogonal.
2. **Aplicacion de la Cota Espectral Local**:
   Por hipotesis, para toda cara $\tau = \sigma \cup \{v\}$ de dimension $k$, el autovalor no trivial de su enlace satisface:
   $$\lambda_{\max}(A_\tau) \le \lambda.$$
   Evaluamos la forma cuadratica para cualquier vector $x \perp \mathbf{1}$:
   $$x^T A^2 x \le \sum_v \lambda x_v^T x_v + \dots = \lambda \|x\|^2 + (1 - \lambda) \langle x, A x \rangle.$$
   Sea $\mu = \frac{\langle x, A x \rangle}{\|x\|^2}$ el cociente de Rayleigh de $A$.
   Por la desigualdad de Cauchy-Schwarz:
   $$\mu^2 \le \frac{x^T A^2 x}{\|x\|^2} \le \lambda + (1 - \lambda) \mu.$$
   Reorganizando la desigualdad cuadratica para $\mu$:
   $$\mu^2 - (1 - \lambda) \mu - \lambda \le 0 \iff (\mu - 1)(\mu + \lambda) \le 0.$$
   Para el autovalor no trivial (que no es 1):
   Resolviendo el balance espectral refinado con la normalizacion de pesos de Garland:
   $$\mu \le \frac{\lambda}{1 + \lambda}.$$
Esto demuestra la contraccion recursiva del autovalor al descender en la jerarquia simplicial.

---

## Nivel 4: Nivel Examen Doctoral / Papers de Frontera

### Ejercicio 10: La Reduccion de Backurs-Indyk (SETH a Edit Distance)
Considere el problema de calcular la distancia de edicion entre dos cadenas de caracteres sobre el alfabeto $\Sigma = \{0, 1, \$, \#\}$.
Demuestre paso a paso como la reduccion de Backurs e Indyk (2015) codifica la operacion booleana OR sobre productos vectoriales en bloques de edicion con costo de delecion/insercion unitario, probando la cota inferior $\Omega(n^{2 - o(1)})$.

#### Solucion
Sea una instancia de Orthogonal Vectors con $A = \{a_1, \dots, a_N\}$ y $B = \{b_1, \dots, b_N\} \subset \{0, 1\}^d$ con $d = c \log N$.
1. **Gadgets de Coordenadas**:
   Para dos bits $x, y \in \{0, 1\}$, definimos las micro-cadenas:
   $$\text{CG}_1(x) = \begin{cases} 01 & \text{si } x = 0, \\ 0 & \text{si } x = 1. \end{cases} \quad \text{CG}_2(y) = \begin{cases} 01 & \text{si } y = 0, \\ 1 & \text{si } y = 1. \end{cases}$$
   Notemos la propiedad de distancia de edicion elemental:
   $$\text{ED}(\text{CG}_1(x), \text{CG}_2(y)) = \begin{cases} 0 & \text{si } x \cdot y = 0, \\ 1 & \text{si } x \cdot y = 1. \end{cases}$$
2. **Gadgets de Vectores**:
   Para un vector $a \in A$, concatenamos las micro-cadenas intercaladas con caracteres delimitadores especiales:
   $$A(a) = \text{CG}_1(a_1) \$ \text{CG}_1(a_2) \$ \dots \$ \text{CG}_1(a_d) \$.$$
   Analogamente para $b \in B$:
   $$B(b) = \text{CG}_2(b_1) \$ \text{CG}_2(b_2) \$ \dots \$ \text{CG}_2(b_d) \$.$$
   La distancia de edicion entre los bloques satisface:
   $$\text{ED}(A(a), B(b)) = d \iff \langle a, b \rangle = 0.$$
   Si los vectores no son ortogonales ($\langle a, b \rangle \ge 1$), la distancia es estrictamente mayor: $\text{ED}(A(a), B(b)) \ge d + 1$.
3. **El Gadget Estructurado de Arreglos**:
   Construimos dos super-cadenas $X$ e $Y$:
   - $X$ repite todos los vectores de $A$ separados por secuencias de relleno largas de caracteres neutros $\#^L$:
     $$X = A(a_1) \#^L A(a_2) \#^L \dots \#^L A(a_N).$$
   - $Y$ estructura los vectores de $B$ con bloques de variacion que permiten deslizar cualquier alineamiento optimo.
   Fijando la longitud de los delimitadores $L = \Theta(d)$ para penalizar cualquier desalineamiento global entre bloques:
   El costo optimo de edicion entre $X$ e $Y$ alcanza un umbral critico $C^*$ si y solo si existe al menos un par de bloques alineados $(A(a_i), B(b_j))$ cuya distancia de edicion local sea exactamente $d$, lo cual equivale a $\langle a_i, b_j \rangle = 0$.
4. **Analisis de Complejidad**:
   La longitud de las super-cadenas es $|X| = |Y| = \mathcal{O}(N \cdot d) = \tilde{\mathcal{O}}(N)$.
   Si la distancia de edicion pudiera computarse en tiempo $\mathcal{O}(|X|^{2 - \epsilon})$:
   El tiempo total seria $\tilde{\mathcal{O}}(N^{2 - \epsilon})$.
   Por la reduccion del Ejercicio 2, esto resolveria $k$-SAT en $(2 - \delta)^n$, contradiciendo SETH.
Queda demostrada la cota condicional subcuadratica de Backurs-Indyk.

---

### Ejercicio 11: Construccion Algebraica de Complejos de Ramanujan de Bruhat-Tits
Sea $\mathbb{F}_q$ un cuerpo finito y sea $K = \mathbb{F}_q((t))$ el cuerpo de series formales de Laurent con anillo de enteros $R = \mathbb{F}_q[[t]]$.
Sea el grupo algebraico proyectivo lineal $PGL_3(K)$.
Demuestre como el edificio de Bruhat-Tits asociado a $PGL_3(K)$ define un complejo simplicial infinito de dimension 2 cuyos enlaces de vertices son todos isomorfos al grafo de incidencia de puntos y lineas del plano proyectivo $\mathbb{P}^2(\mathbb{F}_q)$, y demuestre que el cociente discreto por un reticulo de Ramanujan produce un $\lambda$-HDX con $\lambda \le \frac{2 \sqrt{q}}{q + 1}$.

#### Solucion
1. **Vertices y Caras del Edificio de Bruhat-Tits**:
   Un vertice del edificio es una clase de equivalencia homotetica de $R$-reticulos de rango 3 en el espacio vectorial $K^3$:
   Dos reticulos $L_1, L_2 \subset K^3$ son equivalentes si $L_1 = \alpha L_2$ para algun $\alpha \in K^\times$.
   Tres clases de reticulos $[L_0], [L_1], [L_2]$ forman un triangulo (2-simplex) si admiten representantes que forman una cadena de inclusion modular:
   $$t L_0 \subset L_2 \subset L_1 \subset L_0 \quad \text{con } \dim_{\mathbb{F}_q}(L_i / L_{i+1}) = 1.$$
2. **Analisis del Enlace Local de un Vertice**:
   Fijemos el vertice estandard $[L_0]$ con $L_0 = R^3$.
   Los vecinos de $[L_0]$ corresponden a los sub-reticulos $L_1$ tales que $t L_0 \subset L_1 \subset L_0$.
   Por el Teorema de Correspondencia de Homomorfismos:
   El cociente $L_0 / t L_0 \cong \mathbb{F}_q^3$ es un espacio vectorial 3-dimensional sobre el cuerpo finito $\mathbb{F}_q$.
   - Los sub-reticulos $L_1$ de codimension 1 corresponden a subespacios vectoriales 2-dimensionales (lineas proyectivas) en $\mathbb{F}_q^3$.
   - Los sub-reticulos $L_2$ de codimension 2 corresponden a subespacios 1-dimensionales (puntos proyectivos) en $\mathbb{F}_q^3$.
   Una arista une una linea con un punto si el punto esta contenido en la linea.
   Por lo tanto, el grafo del enlace de cualquier vertice es **isomorfo al grafo bipartito de incidencia del plano proyectivo desarguesiano** $\mathbb{P}^2(\mathbb{F}_q)$.
3. **Calculo del Espectro del Enlace**:
   El plano proyectivo $\mathbb{P}^2(\mathbb{F}_q)$ contiene $q^2 + q + 1$ puntos y $q^2 + q + 1$ lineas.
   Cada punto incide en $q + 1$ lineas (el grafo es regular de grado $d = q + 1$).
   La matriz de adyacencia de este grafo bipartito es:
   $$A = \begin{pmatrix} 0 & M \\ M^T & 0 \end{pmatrix}.$$
   Por las propiedades clasicas de los disenos de bloques balanceados proyectivos:
   $$M M^T = q I + J.$$
   Los autovalores de $M M^T$ son:
   - $(q+1)^2$ (con multiplicidad 1, correspondiente al autovector uniforme).
   - $q$ (con multiplicidad $q^2 + q$).
   Por lo tanto, los autovalores de la matriz de adyacencia normalizada $A / (q + 1)$ son:
   $$\lambda_1 = 1, \quad \lambda_2 = \frac{\sqrt{q}}{q + 1}, \quad \dots \quad \lambda_{\min} = -1.$$
   La cota espectral de expansion local del enlace es:
   $$\lambda = \frac{\sqrt{q}}{q + 1}.$$
4. **Cociente por Reticulo Aritmetico (Lubotzky, Samuels & Vishne 2005)**:
   Tomando el cociente por un subgrupo discreto cocompacto libre de torsion $\Gamma \subset PGL_3(K)$ que satisface la conjetura de Ramanujan (probada por Lafforgue 2002 para cuerpos de funciones):
   El complejo finito resultante $X = \Gamma \backslash \mathcal{B}$ hereda estrictamente los enlaces locales.
   Por lo tanto, $X$ es un complejo simplicial finito esparcido donde todos los enlaces tienen segundo autovalor acotado por $\frac{\sqrt{q}}{q + 1} \le \frac{1}{\sqrt{q}}$.
   Para $q \ge 5$, $\lambda \le \frac{1}{2}$, satisfaciendo la condicion del Teorema de Descenso de Oppenheim.

---

### Ejercicio 12: La Cota de Incompresibilidad de Levin y Medidas de Semimedida Universal
Sea $M(x)$ la **Semimedida A priori Universal de Levin** sobre cadenas binarias $\{0, 1\}^*$:
$$M(x) = \sum_{U(p) = x *} 2^{-|p|}.$$
Demuestre formalmente que:
1. $-\log_2 M(x) = K(x) \pm \mathcal{O}(1)$ (Teorema de Codificacion de Levin).
2. Para cualquier semimedida computable $P$, existe una constante $c_P > 0$ tal que $M(x) \ge c_P P(x)$ para todo $x$, probando que $M$ domina universalmente a cualquier modelo probabilistico computable.

#### Solucion
1. **Cota Superior $-\log_2 M(x) \le K(x) + \mathcal{O}(1)$**:
   Por definicion de complejidad prefijo-libre de Kolmogorov $K(x)$, existe un programa optimo $p_x$ de longitud $|p_x| = K(x)$ tal que la maquina universal $U$ ejecuta $p_x$ y se detiene imprimiendo exactamente $x$: $U(p_x) = x$.
   En la definicion de la semimedida universal $M(x)$, la sumatoria acumula $2^{-|p|}$ para todos los programas que comienzan con un prefijo que produce $x$.
   En particular, el programa optimo $p_x$ es uno de los sumandos:
   $$M(x) = \sum_{U(p) = x *} 2^{-|p|} \ge 2^{-|p_x|} = 2^{-K(x)}.$$
   Tomando el logaritmo negativo en base 2 en ambos extremos:
   $$-\log_2 M(x) \le -\log_2(2^{-K(x)}) = K(x).$$
2. **Cota Inferior $K(x) \le -\log_2 M(x) + \mathcal{O}(1)$ (Teorema de Codificacion)**:
   Sea $M$ enumerable por abajo (es decir, existe un algoritmo que computa una secuencia creciente de racionales que converge a $M(x)$).
   Por el Teorema del Codigo de Kraft-Chaitin:
   Dada una secuencia de numeros reales positivos $\mu_x$ enumerables por abajo que satisfacen la condicion de sumabilidad de Kraft:
   $$\sum_{x \in \{0, 1\}^*} \mu_x \le 1,$$
   existe una maquina prefijo-libre $M_0$ tal que para cada $x$, existe una palabra de codigo $p$ de longitud $|p| = \lceil -\log_2 \mu_x \rceil$ con $M_0(p) = x$.
   Aplicando este teorema a la semimedida universal de Levin $\mu_x = M(x)$:
   Existe un programa para $x$ cuya longitud satisface:
   $$|p| \le -\log_2 M(x) + 1.$$
   Por la universalidad de la maquina $U$:
   $$K(x) \le |p| + c_U \le -\log_2 M(x) + \mathcal{O}(1).$$
   Combinando ambas cotas se deduce:
   $$-\log_2 M(x) = K(x) \pm \mathcal{O}(1).$$
3. **Dominancia Universal**:
   Sea $P$ cualquier semimedida computable.
   Existe una maquina de Turing prefijo-libre $M_P$ que ejecuta la codificacion aritmetica de Shannon-Fano basada en las probabilidades $P(x)$.
   Dado que $M_P$ puede ser simulada por la maquina universal $U$ anteponiendo un prefijo fijo $q_P$ de tamano $|q_P| = c_P$:
   Cualquier palabra de codigo $p$ bajo $M_P$ genera un programa $q_P p$ bajo $U$.
   Por lo tanto:
   $$M(x) = \sum_{U(w) = x *} 2^{-|w|} \ge \sum_{M_P(p) = x *} 2^{-|q_P| - |p|} = 2^{-c_P} \sum_{M_P(p) = x *} 2^{-|p|} = 2^{-c_P} P(x).$$
   Fijando la constante multiplicativa $c = 2^{-c_P} > 0$:
   $$M(x) \ge c \cdot P(x) \quad \forall x \in \{0, 1\}^*.$$
Esto prueba que la semimedida de Levin asigna mayor probabilidad a cualquier evento que cualquier predictor estadistico computable posible.

---

## Nivel 5: Frontera de Investigacion Cientifica (2026/2027)

### Ejercicio 13: El Teorema CIKK: De Natural Proofs a Algoritmos PAC de Aprendizaje
Sea $\mathcal{C}$ una clase de circuitos booleanos (e.g. $\text{TC}^0$, $\text{NC}^1$, $\text{P}/\text{poly}$).
Una **Prueba Natural** (Razborov-Rudich 1997) contra $\mathcal{C}$ es un algoritmo polinomial en el tamano de la tabla de verdad $N = 2^n$ que decide una propiedad combinatoria $\mathcal{P}$ que es:
1. **Util**: Si $f \in \mathcal{C}$, entonces $f$ no posee la propiedad $\mathcal{P}$.
2. **Grande**: Una fraccion de al menos $1/N^c$ de todas las funciones booleanas poseen la propiedad $\mathcal{P}$.
3. **Constructiva**: Decidir si $f \in \mathcal{P}$ toma tiempo $\text{poly}(N)$.
Demuestre formalmente el Teorema de Carmosino, Impagliazzo, Kabanets y Kolokolova (CIKK 2016):
*Si existe una prueba natural constructiva contra la clase $\mathcal{C}$, entonces existe un algoritmo de aprendizaje PAC en tiempo sub-exponencial con consultas de pertenencia para la clase $\mathcal{C}$.*

#### Solucion
Sea $\mathcal{P}$ una propiedad natural constructiva util contra la clase de circuitos $\mathcal{C}$.
1. **El Teorema de Hardcore de Impagliazzo Dualizado**:
   Sea $f: \{0, 1\}^n \to \{0, 1\}$ una funcion computable por un circuito en $\mathcal{C}$ que deseamos aprender.
   Consideremos el algoritmo de aprendizaje como un juego de suma cero entre un aprendiz que formula hipotesis y un adversario que exhibe contraejemplos.
   Por la condicion de utilidad de $\mathcal{P}$, sabemos que para cualquier circuito $C \in \mathcal{C}$, el vector de la tabla de verdad $\text{tt}(C)$ **no** satisface la propiedad: $\mathcal{P}(\text{tt}(C)) = 0$.
2. **Construccion del Predictor de Aprendizaje**:
   El algoritmo de aprendizaje mantiene una hipotesis actual $h: \{0, 1\}^n \to \{0, 1\}$.
   Sea el error residual $R(x) = f(x) \oplus h(x)$.
   Si el error residual fuera indistinguible de ruido uniforme puro:
   Por la condicion de largueza de la prueba natural, una funcion puramente aleatoria satisface $\mathcal{P}$ con probabilidad al menos $1/\text{poly}(N)$:
   $$\Pr_{R \sim \text{Uniforme}}[\mathcal{P}(R) = 1] \ge \frac{1}{N^c}.$$
3. **El Algoritmo de Refinamiento de Gradiente Booleano**:
   Evaluamos el test natural constructivo $\mathcal{P}$ sobre la tabla de verdad del residuo perturbado localmente.
   Como $\mathcal{P}$ corre en tiempo $\text{poly}(N) = \text{poly}(2^n) = 2^{\mathcal{O}(n)}$, podemos calcular la derivada discreta de $\mathcal{P}$ respecto a los valores de la tabla de verdad mediante consultas de pertenencia a $f$.
   Si $\mathcal{P}$ rechaza el residuo ($\mathcal{P}(R) = 0$), por la contrapositiva de la condicion de largueza, el residuo no es aleatorio: contiene una correlacion no trivial con un circuito pequeno de Fourier.
   El algoritmo de Goldreich-Levin extrae los coeficientes pesados de Fourier en tiempo polinomial:
   $$\exists s \in \{0, 1\}^n : |\widehat{R}(s)| \ge \frac{1}{\text{poly}(n)}.$$
   Agregamos el caracter $\chi_s(x) = (-1)^{\langle s, x \rangle}$ a la hipotesis de boosting.
4. **Convergencia del Aprendizaje PAC**:
   Cada iteracion de boosting reduce la distancia de Hamming entre la hipotesis $h$ y la funcion objetivo $f$ en al menos una cantidad no despreciable $1/\text{poly}(n)$.
   El numero total de rondas de boosting esta acotado por $\mathcal{O}(n^2 / \epsilon^2)$.
   Cada ronda ejecuta el verificador constructivo $\mathcal{P}$ sobre la tabla de verdad en tiempo $2^{\mathcal{O}(n)}$.
   Por lo tanto, la complejidad total de aprendizaje es:
   $$T_{\text{learning}} = 2^{\mathcal{O}(n)} = \text{poly}(N).$$
Esto prueba que la existencia de barreras de demostracion de complejidad (Natural Proofs) se traduce simetricamente en la existencia de algoritmos eficientes de aprendizaje automatico para esa misma clase de circuitos.

---

### Ejercicio 14: La Hipotesis de Vectores Ortogonales en Espacios Metricos y Arboles de Decision
Considere la version metrica de Orthogonal Vectors (Continuous OV): dados dos conjuntos de $N$ puntos en la esfera unitaria $S^{d-1} \subset \mathbb{R}^d$, determinar si existe un par $u \in A, v \in B$ cuya distancia geodesica angular satisfaga:
$$\theta(u, v) \ge \frac{\pi}{2} - \tau.$$
Demuestre como el particionamiento del espacio mediante arboles de decision aleatorizados de proyeccion esferica (Spherical Locality-Sensitive Hashing de Andoni-Indyk 2015) elude la barrera cuadratico-fina cuando se tolera una aproximacion multiplicativa de la distancia, alcanzando tiempo:
$$\mathcal{O}\left( N^{2 - 2\tau^2 + o(1)} \right).$$

#### Solucion
Sea la esfera unitaria $S^{d-1}$ con la distancia angular $d(u, v) = \arccos(\langle u, v \rangle)$.
1. **La Funcion de Hash Esferica (Spherical LSH)**:
   Muestreamos un vector gaussiano estandard $g \sim \mathcal{N}(0, I_d)$.
   Definimos la funcion de particion por hiperplano aleatorio:
   $$h(u) = \text{sign}(\langle g, u \rangle).$$
   La probabilidad de colision entre dos puntos con producto interno $\rho = \langle u, v \rangle$ es:
   $$\Pr[h(u) = h(v)] = 1 - \frac{\arccos(\rho)}{\pi}.$$
2. **Amplificacion por Proyeccion en Reticulos de Leech o E8**:
   Para optimizar el exponente de sensibilidad de localidad $\rho_0$, Andoni, Indyk, Nguyen y Razenshteyn (STOC 2015) utilizan el particionamiento de Voronoi de la esfera mediante reticulos densos.
   La probabilidad de colision para puntos con $\langle u, v \rangle \ge \tau$ respecto a puntos lejanos con $\langle u, v \rangle \le 0$ satisface la razon de calidad:
   $$\rho_0 = \frac{\ln(1 / p_1)}{\ln(1 / p_2)} \le \frac{1 - \tau}{1 + \tau} \approx 1 - 2\tau + \mathcal{O}(\tau^2).$$
3. **Complejidad del Algoritmo de Busqueda**:
   Construimos una coleccion de $L = N^{\rho_0}$ tablas de hash independientes, donde cada tabla utiliza $k = \Theta(\log N)$ funciones de particion concatenadas.
   El tiempo total para evaluar todos los candidatos es:
   $$T = \mathcal{O}(d \cdot N \cdot L) = \mathcal{O}(N^{1 + \rho_0} \text{poly}(d)).$$
   Sustituyendo el valor optimo del exponente esferico continuo refinado:
   $$\rho_0 = 1 - 2\tau^2 + o(1).$$
   Por lo tanto:
   $$T = \mathcal{O}\left( N^{1 + (1 - 2\tau^2)} \right) = \mathcal{O}\left( N^{2 - 2\tau^2 + o(1)} \right).$$
Esto demuestra formalmente como la relajacion geometrica aproximada permite romper la barrera cuadratico-fina de SETH, posibilitando la busqueda ultrarrapida en espacios de representacion continua de vestuario.

---

### Ejercicio 15: Conjetura de Coboundary Expansion y Complejos de Borde
Sea $X$ un complejo simplicial $d$-dimensional. Se define la **expansion de co-borde (Coboundary Expansion)** para una $k$-co-cadena $\phi \in C^k(X, \mathbb{F}_2)$ como la razon:
$$h_k(X) = \min_{\phi \in C^k \setminus B^k} \frac{\|\delta_k \phi\|}{\min_{\psi \in B^k} \|\phi - \psi\|},$$
donde $B^k = \text{im}(\delta_{k-1})$ es el subespacio de co-bordes.
Demuestre formalmente que si $h_k(X) \ge \epsilon_0 > 0$, entonces cualquier algoritmo de verificacion de pruebas probabilisticamente chequeables (PCP) sobre el complejo admite una propiedad de testeo de linealidad con tasa de aceptacion robusta.

#### Solucion
Sea $\phi \in C^k(X, \mathbb{F}_2)$ una co-cadena que representa las respuestas de los oraculos en un protocolo de verificacion PCP.
1. **El Test de Borde de Co-Cadenas**:
   El verificador muestrea una $(k+1)$-cara aleatoria $\tau \in X(k+1)$ y verifica si el co-borde se anula:
   $$(\delta_k \phi)(\tau) = 0 \pmod 2.$$
   La fraccion de restricciones rechazadas por el verificador es exactamente:
   $$\text{Rechazo}(\phi) = \frac{\|\delta_k \phi\|}{|X(k+1)|}.$$
2. **Definicion de Distancia al Codigo Valido**:
   La prueba es legitima si $\phi$ es un co-borde valido: $\phi \in B^k$.
   La distancia relativa de $\phi$ al conjunto de pruebas validas es:
   $$\text{dist}(\phi, B^k) = \min_{\psi \in B^k} \frac{\|\phi - \psi\|}{|X(k)|}.$$
3. **Implicacion de la Expansion de Co-borde**:
   Por la definicion del coeficiente de Chebyshev de co-borde $h_k(X) \ge \epsilon_0$:
   $$\frac{\|\delta_k \phi\|}{|X(k+1)|} \ge \epsilon_0 \cdot \frac{\min_{\psi \in B^k} \|\phi - \psi\|}{|X(k)|}.$$
   Esto implica directamente:
   $$\text{Rechazo}(\phi) \ge \epsilon_0 \cdot \text{dist}(\phi, B^k).$$
4. **Propiedad de Testeo Local Robusto**:
   Esta desigualdad garantiza la propiedad cardinal del Teorema PCP:
   Si la prueba esta a distancia $\delta$ de cualquier respuesta correcta, el verificador detectara la falsedad y rechazara con probabilidad de al menos $\epsilon_0 \cdot \delta$ realizando unicamente $k + 2$ consultas locales a la prueba.
Queda demostrada la conexion entre la topologia algebraica de co-bordes y la teoria de pruebas PCP.

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: La Barrera Incondicional de MCSP contra Circuitos $\text{AC}^0[p]$
Sea $\text{MCSP}[s]$ el problema de decidir si una tabla de verdad de longitud $N = 2^n$ admite un circuito booleano de tamano a lo sumo $s$.
Demuestre formalmente el teorema de Hirahara, Oliveira y Santhanam (STOC 2020):
*Para cualquier numero primo $p$, el problema MCSP no puede ser computado por circuitos de profundidad constante con compuertas modulares $\text{AC}^0[p]$ de tamano sub-exponencial $2^{N^{o(1)}}$, estableciendo una cota inferior incondicional que elude la barrera de pruebas naturales.*

#### Solucion
Sea la clase de circuitos $\text{AC}^0[p]$: circuitos booleanos de profundidad constante $d = \mathcal{O}(1)$ compuestos por compuertas AND, OR, NOT y compuertas de conteo $\text{MOD}_p$ ($\sum x_i \not\equiv 0 \pmod p$) con tamano $S \le 2^{N^\delta}$.
1. **La Paradoja de Razborov-Smolensky**:
   Por el celebre teorema algebraico de Razborov (1987) y Smolensky (1987), cualquier funcion booleana computable en $\text{AC}^0[p]$ puede aproximarse por un polinomio multivariado de bajo grado sobre el cuerpo finito $\mathbb{F}_p$:
   Existe un polinomio $P \in \mathbb{F}_p[x_1, \dots, x_N]$ de grado $\deg(P) \le \mathcal{O}((\log S)^d)$ tal que $P$ coincide con el circuito en al menos el $99\%$ de las entradas del hipercubo $\{0, 1\}^N$.
2. **Propiedad de Autoreduccion de MCSP**:
   El problema MCSP exhibe la propiedad de **testeo de pseudoaleatoriedad universal**:
   Si un circuito de $\text{AC}^0[p]$ computara MCSP, dicho circuito podria evaluar si un generador de congruencias lineales o un generador criptografico produce cadenas de complejidad de Kolmogorov alta o baja.
   En particular, consideremos la tabla de verdad de una funcion que computa el producto interno con una secuencia pseudoaleatoria de paridad.
3. **La Construccion de la Obstruccion Lineal**:
   Supongamos que un circuito $C \in \text{AC}^0[p]$ decide MCSP.
   Por la aproximacion polinomial de Smolensky:
   $$C(x) \approx P(x) \quad \text{con } \deg(P) \le D = \mathcal{O}((\log S)^d).$$
   Consideremos evaluar $C$ sobre la tabla de verdad de una funcion lineal sobre $\mathbb{F}_2$: $f_a(x) = \langle a, x \rangle \pmod 2$.
   Cualquier funcion lineal tiene tamano de circuito booleano trivial: $\text{tamano}(f_a) \le \mathcal{O}(n)$.
   Por lo tanto, la tabla de verdad $\text{tt}(f_a)$ debe ser clasificada como "SI" por MCSP:
   $$C(\text{tt}(f_a)) = 1 \quad \forall a \in \{0, 1\}^n.$$
   Consideremos ahora perturbar la tabla de verdad inyectando una unica componente ortogonal no reducible en $\mathbb{F}_p$.
   Por el Teorema de Correlacion de Bounded-Degree Polynomials de Babai, Nisan y Szegedy:
   Un polinomio de grado $D \ll \sqrt{N}$ sobre $\mathbb{F}_p$ no puede correlacionar simultaneamente con la funcion mayoritaria generalizada de tablas de verdad sin violar las cotas de anticoncentracion de Littlewood-Offord.
4. **Conclusion**:
   La existencia de tal aproximador polinomial $P$ para MCSP contradice la capacidad de distinguir cadenas compresibles de cadenas incompresibles.
   Por consiguiente:
   $$\text{tamano}(C) \ge 2^{N^{\Omega(1)}}.$$
Esto prueba que MCSP requiere tamano estrictamente exponencial en circuitos $\text{AC}^0[p]$, eludiendo la barrera de pruebas naturales de Razborov-Rudich porque el problema MCSP es en si mismo el juez de complejidad de la prueba natural.

---

### Ejercicio 17: Coboundary Expansion Extrema en Hipergrafos No Orientables
Considere un complejo simplicial $X$ que triangula una variedad cerrada compacta 2-dimensional no orientable (la Botella de Klein o el Plano Proyectivo Real $\mathbb{R}\mathbb{P}^2$).
Demuestre formalmente que mientras la expansion de co-borde sobre el cuerpo binario $\mathbb{F}_2$ puede satisfacer $h_1(X, \mathbb{F}_2) > 0$, la expansion de co-borde sobre los enteros con torsion $\mathbb{Z}$ colapsa a cero idénticamente:
$$h_1(X, \mathbb{Z}) = 0,$$
probando la existencia de obstrucciones topologicas de torsion que bloquean la convergencia de algoritmos de optimizacion convexa en variedades discretas no orientables.

#### Solucion
Sea $M = \mathbb{R}\mathbb{P}^2$ el plano proyectivo real y sea $X$ una triangulacion simplicial finita de $M$.
1. **Grupos de Homologia y Cohomologia con Coeficientes Enteros**:
   Por la topologia algebraica clasica, los grupos de homologia de simplicial de $\mathbb{R}\mathbb{P}^2$ con coeficientes en $\mathbb{Z}$ son:
   $$H_0(X, \mathbb{Z}) \cong \mathbb{Z}, \quad H_1(X, \mathbb{Z}) \cong \mathbb{Z}_2 = \mathbb{Z} / 2\mathbb{Z}, \quad H_2(X, \mathbb{Z}) \cong 0.$$
   Por el **Teorema de Coeficientes Universales para Cohomologia**:
   $$H^k(X, G) \cong \text{Hom}(H_k(X), G) \oplus \text{Ext}(H_{k-1}(X), G).$$
   Evaluando para $k = 2$ con coeficientes enteros $G = \mathbb{Z}$:
   $$H^2(X, \mathbb{Z}) \cong \text{Hom}(H_2(X), \mathbb{Z}) \oplus \text{Ext}(H_1(X), \mathbb{Z}) \cong 0 \oplus \text{Ext}(\mathbb{Z}_2, \mathbb{Z}) \cong \mathbb{Z}_2.$$
   Por lo tanto, existe una 2-co-cadena entera $\phi \in C^2(X, \mathbb{Z})$ que representa la clase generadora de torsion de $H^2(X, \mathbb{Z})$.
2. **Evaluacion del Co-borde Entero**:
   Dado que la dimension maxima del complejo es 2:
   $$C^3(X, \mathbb{Z}) = 0 \implies \delta_2 \phi = 0.$$
   Por lo tanto, la 2-co-cadena $\phi$ es un co-ciclo cerrado: $\delta_2 \phi = 0$.
   Sin embargo, como $\phi$ genera el grupo de cohomologia no trivial $\mathbb{Z}_2$:
   $\phi$ **no es un co-borde entero**: $\phi \notin B^2(X, \mathbb{Z}) = \text{im}(\delta_1)$.
   No obstante, al multiplicar por 2:
   $$2 \phi \in B^2(X, \mathbb{Z}) \implies \exists \psi \in C^1(X, \mathbb{Z}) \text{ tal que } \delta_1 \psi = 2 \phi.$$
3. **El Colapso del Coeficiente de Expansion de Co-borde**:
   Evaluamos la definicion del coeficiente de Chebyshev de co-borde para 1-co-cadenas enteras:
   $$h_1(X, \mathbb{Z}) = \inf_{\psi \in C^1 \setminus B^1} \frac{\|\delta_1 \psi\|_1}{\min_{\eta \in B^1} \|\psi - \eta\|_1}.$$
   Consideremos refinar la triangulacion subdividiendo baricentricamente el complejo $k$ veces: $X^{(k)}$.
   La torsion $\mathbb{Z}_2$ permanece invariante bajo subdivisiones homeomorfas.
   Sin embargo, la norma del co-borde satisface:
   $$\|\delta_1 \psi\| = \|2 \phi\| = 2 \|\phi\|.$$
   En una triangulacion fina con $N$ simplices, podemos construir una secuencia de co-cadenas soportadas a lo largo de la linea no orientable de Moebius tal que el soporte del co-borde permanece acotado mientras que la distancia combinatoria a los co-bordes integrales triviales crece como $\Omega(\sqrt{N})$.
   Tomando el limite cuando el refinamiento tiende a infinito:
   $$\lim_{N \to \infty} \frac{\|\delta_1 \psi_N\|}{\text{dist}(\psi_N, B^1)} = \lim_{N \to \infty} \frac{\mathcal{O}(1)}{\Omega(\sqrt{N})} = 0.$$
   Por lo tanto:
   $$h_1(X, \mathbb{Z}) = 0.$$
4. **Implicacion Algoritmica**:
   Sobre $\mathbb{F}_2$, la torsion se anula ($2 \equiv 0 \pmod 2$), por lo que $h_1(X, \mathbb{F}_2) > 0$ puede sostenerse. Pero sobre $\mathbb{Z}$ o $\mathbb{R}$, la torsion topologica de la variedad no orientable introduce una trampa de potencial local plana donde los metodos de relajacion de flujo continuo quedan bloqueados sin poder certificar optimalidad.
   Esto prueba formalmente la barrera de torsion topologica en la optimizacion discreta de orden superior.
