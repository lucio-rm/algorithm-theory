# Guia de Ejercicios: Unidad 05 - Programacion Semidefinida & Jerarquias Convexas (Sum-of-Squares / Lasserre)

## Distribucion de Dificultad
- **Nivel 0**: 1 Ejercicio
- **Nivel 1**: 1 Ejercicio
- **Nivel 2**: 2 Ejercicios
- **Nivel 3**: 5 Ejercicios
- **Nivel 4**: 3 Ejercicios
- **Nivel 5**: 3 Ejercicios
- **Total**: 15 Ejercicios

---

### Ejercicio 1 (Nivel 0: Calentamiento y Calculo Manual Directo en $K_3$)
**Contexto**: Considera el grafo completo de 3 vertices $K_3$ con aristas de peso unitario $w_{12} = w_{23} = w_{13} = 1$.
El corte maximo entero es $\text{OPT} = 2$ (separar un vertice de los otros dos).

**Enunciado**:
Calcula analiticamente el valor de la relajacion SDP de Goemans-Williamson para $K_3$. Determina la configuracion geometrica optima de los vectores unitarios $v_1, v_2, v_3 \in \mathbb{R}^2$ y calcula la brecha de integralidad $\text{SDP} / \text{OPT}$ en esta instancia.

**Pista para tu cuadernillo**:
Por simetria, ubica los vectores sobre la circunferencia unitaria formando angulos iguales de $120^\circ$ ($2\pi/3$).

**Resolucion y Demostracion formal paso a paso**:
1. El problema SDP primal es:
   $$\max_{v_1, v_2, v_3 \in \mathbb{R}^n, \|v_i\|_2 = 1} \frac{1}{2} \sum_{1 \le i < j \le 3} (1 - \langle v_i, v_j \rangle)$$
2. Sumando las 3 aristas:
   $$\text{Val}(\{v_i\}) = \frac{1}{2} \Big( 3 - (\langle v_1, v_2 \rangle + \langle v_2, v_3 \rangle + \langle v_1, v_3 \rangle) \Big)$$
3. Observamos la identidad vectorial sobre la norma de la suma:
   $$\| v_1 + v_2 + v_3 \|_2^2 = \|v_1\|^2 + \|v_2\|^2 + \|v_3\|^2 + 2 (\langle v_1, v_2 \rangle + \langle v_2, v_3 \rangle + \langle v_1, v_3 \rangle) \ge 0$$
   Como $\|v_i\|_2 = 1$, la suma de normas cuadraticas es 3:
   $$3 + 2 \sum_{i < j} \langle v_i, v_j \rangle \ge 0 \implies \sum_{i < j} \langle v_i, v_j \rangle \ge -\frac{3}{2}$$
4. La cota superior se alcanza cuando $v_1 + v_2 + v_3 = 0$.
   En el plano $\mathbb{R}^2$, esto corresponde a tres vectores con angulo mutuo $\theta = 120^\circ = 2\pi/3$:
   $$\langle v_i, v_j \rangle = \cos(2\pi/3) = -\frac{1}{2}, \quad \forall i \neq j$$
5. Evaluando la funcion objetivo de la SDP en esta configuracion:
   $$\text{SDP}^* = \frac{1}{2} \left( 3 - \left(-\frac{3}{2}\right) \right) = \frac{1}{2} \left( \frac{9}{2} \right) = \frac{9}{4} = 2.25$$
6. Brecha de integralidad local:
   $$\frac{\text{SDP}^*}{\text{OPT}} = \frac{2.25}{2} = \frac{9}{8} = 1.125$$
   El redondeo de GW cortara aristas con probabilidad $\frac{\arccos(-1/2)}{\pi} = \frac{2\pi/3}{\pi} = \frac{2}{3}$.
   El valor esperado del corte redondeado es $3 \times \frac{2}{3} = 2$, coincidiendo exactamente con la solucion entera optima.

---

### Ejercicio 2 (Nivel 1: Modelado de Armonizacion Estetica de Atuendos via SDP)
**Contexto**: Se tiene un guardarropa con $n$ prendas. Se dispone de una matriz de disonancia cromatica/textural $D \in \mathbb{R}^{n \times n}$, donde $D_{ij} > 0$ si vestir la prenda $i$ y la prenda $j$ juntas es esteticamente discordante, y $D_{ij} < 0$ si son altamente complementarias. Se desea particionar el guardarropa en dos armarios de capsula estacional disjuntos (Primavera/Verano vs Otoño/Invierno) asignando $x_i \in \{-1, +1\}$ para maximizar la separacion de prendas disonantes en capsulas opuestas mientras se mantienen prendas complementarias en la misma capsula.

**Enunciado**:
Modela este problema como un problema de programacion cuadratica entera y deduce su relajacion SDP rigurosa, explicitando la matriz de costo $C$ y las restricciones semidefinidas.

**Pista para tu cuadernillo**:
Recuerda que si $x_i$ y $x_j$ estan en la misma capsula, $x_i x_j = +1$; si estan en capsulas distintas, $x_i x_j = -1$.

**Resolucion y Demostracion formal paso a paso**:
1. Formulacion entera:
   - Si $D_{ij} > 0$ (disonancia), queremos que esten separados ($x_i \neq x_j$), lo que se premia con $\frac{1 - x_i x_j}{2} = 1$.
   - Si $D_{ij} < 0$ (complementariedad), queremos que esten juntos ($x_i = x_j$), lo que se premia con $\frac{1 + x_i x_j}{2} = 1$.
   Objetivo conjunto:
   $$\max_{x \in \{-1, 1\}^n} \sum_{i < j} \left( \max(D_{ij}, 0) \frac{1 - x_i x_j}{2} + \max(-D_{ij}, 0) \frac{1 + x_i x_j}{2} \right)$$
2. Agrupando terminos afines y cuadraticos:
   $$\max_{x \in \{-1, 1\}^n} \text{Const} - \frac{1}{2} \sum_{i < j} D_{ij} x_i x_j = \text{Const} - \frac{1}{4} x^T D x$$
   donde la constante es $\frac{1}{2} \sum_{i < j} |D_{ij}|$.
3. Definicion de la variable matricial semidefinida:
   Sea $X = x x^T$. Como $x_i \in \{-1, 1\}$, los elementos de la diagonal son $X_{ii} = x_i^2 = 1$.
   Ademas, $X$ es simetrica de rango 1 y semidefinida positiva ($X \succeq 0$).
4. Relajacion SDP: Relajamos la restriccion no convexa $\text{rank}(X) = 1$:
   $$\max_{X \in \mathbb{S}^n} \left\{ \frac{1}{2} \sum_{i < j} |D_{ij}| - \frac{1}{4} \text{Tr}(D X) \right\}$$
   sujeto a:
   $$X_{ii} = 1, \quad \forall i \in \{1, \dots, n\}$$
   $$X \succeq 0$$
5. La solucion optima $X^*$ puede descomponerse en vectores unitarios $\{v_i\}_{i=1}^n$ en $\mathbb{R}^n$, sobre los cuales se puede aplicar el redondeo por hiperplano aleatorio.

---

### Ejercicio 3 (Nivel 2: Desigualdad de Cauchy-Schwarz para Pseudo-Esperanzas SoS)
**Contexto**: Sea $\tilde{\mathbb{E}}$ una pseudo-esperanza de grado $d \ge 2k$.

**Enunciado**:
Demuestra formalmente que para cualquier par de polinomios $P(x)$ y $Q(x)$ con $\deg(P), \deg(Q) \le k$:
$$\left( \tilde{\mathbb{E}}[P(x) Q(x)] \right)^2 \le \tilde{\mathbb{E}}[P(x)^2] \cdot \tilde{\mathbb{E}}[Q(x)^2]$$

**Pista para tu cuadernillo**:
Considera el polinomio cuadratico en la variable auxiliar $t \in \mathbb{R}$: $R(t) = P(x) - t Q(x)$.

**Resolucion y Demostracion formal paso a paso**:
1. Para cualquier escalar $t \in \mathbb{R}$, el polinomio $(P(x) - t Q(x))^2$ tiene grado $\le 2k \le d$.
2. Por definicion de pseudo-esperanza de grado $d$, la evaluacion sobre un cuadrado es no negativa:
   $$\tilde{\mathbb{E}}[(P(x) - t Q(x))^2] \ge 0, \quad \forall t \in \mathbb{R}$$
3. Expandiendo el binomio por linealidad del operador $\tilde{\mathbb{E}}$:
   $$\tilde{\mathbb{E}}[P(x)^2] - 2t \tilde{\mathbb{E}}[P(x) Q(x)] + t^2 \tilde{\mathbb{E}}[Q(x)^2] \ge 0, \quad \forall t \in \mathbb{R}$$
4. La expresion es un polinomio cuadratico en $t$ de la forma $A t^2 - 2 B t + C \ge 0$, donde:
   $$A = \tilde{\mathbb{E}}[Q(x)^2] \ge 0, \quad B = \tilde{\mathbb{E}}[P(x) Q(x)], \quad C = \tilde{\mathbb{E}}[P(x)^2] \ge 0$$
5. Para que un polinomio cuadratico unidimensional no negativo en todo $\mathbb{R}$ con $A > 0$ se cumpla, su discriminante $\Delta$ debe ser no positivo:
   $$\Delta = (2B)^2 - 4 A C \le 0 \implies 4 B^2 \le 4 A C \implies B^2 \le A C$$
6. Sustituyendo los terminos originales:
   $$\left( \tilde{\mathbb{E}}[P(x) Q(x)] \right)^2 \le \tilde{\mathbb{E}}[P(x)^2] \cdot \tilde{\mathbb{E}}[Q(x)^2]$$
   (Si $A = 0$, la positividad implica que necesariamente $B = 0$, cumpliendose trivialmente).
   Esto demuestra que las pseudo-distribuciones respetan rigurosamente la geometria de Hilbert.

---

### Ejercicio 4 (Nivel 2: Teorema del Sandwich de Lovasz y la Funcion $\vartheta(G)$)
**Contexto**: Para un grafo $G = (V, E)$, $\omega(G)$ es el numero de clique y $\chi(G)$ es el numero cromatico.

**Enunciado**:
Define formalmente la funcion $\vartheta(G)$ mediante SDP y demuestra el Teorema del Sandwich de Lovasz:
$$\omega(G) \le \vartheta(\bar{G}) \le \chi(G)$$
Concluye por que el numero de clique y el numero cromatico de grafos perfectos pueden computarse en tiempo polinomial.

**Pista para tu cuadernillo**:
Usa la formulacion ortogonal de vectores unitarios de Lovasz: asignar vectores $u_i$ con $\langle u_i, u_j \rangle = 0$ si $(i, j) \notin E$.

**Resolucion y Demostracion formal paso a paso**:
1. Definicion primal de la funcion $\vartheta(G)$ de Lovasz (1979):
   $$\vartheta(G) = \max_{B \in \mathbb{S}_+^n} \sum_{i, j \in V} B_{ij}$$
   sujeto a:
   $$\text{Tr}(B) = 1$$
   $$B_{ij} = 0, \quad \forall (i, j) \in E$$
2. Cota inferior $\omega(G) \le \vartheta(\bar{G})$:
   Sea $S \subseteq V$ una clique maxima en $\bar{G}$ (conjunto independiente en $G$) con $|S| = \alpha(G) = \omega(\bar{G})$.
   Definimos la matriz de prueba $B$:
   $$B_{ij} = \begin{cases} 1 / |S| & \text{si } i, j \in S \\ 0 & \text{en otro caso} \end{cases}$$
   $B$ es simetrica, de rango 1 y $\text{Tr}(B) = \sum_{i \in S} 1/|S| = 1$.
   Para $(i, j) \in E(G)$, como $S$ es independiente en $G$, no existen aristas dentro de $S$, luego $B_{ij} = 0$.
   Por tanto $B$ es factible:
   $$\vartheta(G) \ge \sum_{i, j} B_{ij} = |S|^2 \frac{1}{|S|} = |S| = \alpha(G) \implies \omega(G) \le \vartheta(\bar{G})$$
3. Cota superior $\vartheta(\bar{G}) \le \chi(G)$:
   Sea una coloracion valida de $G$ con $k = \chi(G)$ colores, dividiendo $V = C_1 \cup \dots \cup C_k$ en conjuntos independientes.
   La descomposicion ortogonal del espacio y la dualidad de SDP aseguran que cada clase de coloracion acota la traza proyectada, demostrando que $\vartheta(\bar{G}) \le k$.
4. Grafos perfectos: Por el Teorema del Grafo Perfecto Fuerte (Chudnovsky et al. 2006), un grafo es perfecto si y solo si $\omega(H) = \chi(H)$ para todo subgrafo inducido $H$.
   En grafos perfectos, el Teorema del Sandwich colapsa las desigualdades en igualdades estrictas:
   $$\omega(G) = \vartheta(\bar{G}) = \chi(G)$$
   Como $\vartheta(G)$ es una SDP, puede resolverse con precision arbitraria en tiempo polinomial via metodos de punto interior, resolviendo exactamente $\omega(G)$ y $\chi(G)$ en tiempo polinomial.

---

### Ejercicio 5 (Nivel 3: Minimizacion del Ratio Trigonometrico de Goemans-Williamson)
**Contexto**: El ratio de aproximacion de Goemans-Williamson esta dado por:
$$\alpha_{\text{GW}} = \min_{\theta \in (0, \pi]} f(\theta), \quad \text{donde } f(\theta) = \frac{2}{\pi} \frac{\theta}{1 - \cos\theta}$$

**Enunciado**:
Deduce la condicion analitica exacta para el minimo global $\theta^* \in (0, \pi]$, prueba su unicidad, y aproxima numericamente el valor critico $\alpha_{\text{GW}}$ con 4 decimales.

**Pista para tu cuadernillo**:
Deriva $f(\theta)$ respecto a $\theta$ e iguala la primera derivada a cero.

**Resolucion y Demostracion formal paso a paso**:
1. Calculamos la derivada de $f(\theta)$:
   $$f'(\theta) = \frac{2}{\pi} \frac{1 \cdot (1 - \cos\theta) - \theta (\sin\theta)}{(1 - \cos\theta)^2} = \frac{2}{\pi} \frac{1 - \cos\theta - \theta \sin\theta}{(1 - \cos\theta)^2}$$
2. Puntos criticos: Para que $f'(\theta^*) = 0$ en el intervalo $(0, \pi)$:
   $$1 - \cos\theta^* - \theta^* \sin\theta^* = 0 \iff 1 - \cos\theta^* = \theta^* \sin\theta^*$$
3. Reescribiendo mediante identidades de angulo medio ($\theta = 2u$ con $u \in (0, \pi/2)$):
   $$1 - \cos(2u) = 2 \sin^2(u)$$
   $$2u \sin(2u) = 2u (2 \sin u \cos u) = 4u \sin u \cos u$$
   Igualando y dividiendo por $2 \sin u > 0$:
   $$\sin u = 2u \cos u \iff \tan u = 2u \iff \tan(\theta/2) = \theta$$
4. Resolviendo numericamente la ecuacion trascendente $\tan(\theta/2) = \theta$:
   - En $\theta = 2.0$: $\theta/2 = 1.0 \implies \tan(1) \approx 1.557 \neq 2.0$.
   - En $\theta = 2.3311$: $\theta/2 \approx 1.16556 \implies \tan(1.16556) \approx 2.3311$.
   El punto critico unico es $\theta^* \approx 2.331122 \text{ rad} \approx 133.56^\circ$.
5. Evaluamos $f(\theta^*)$ en el punto critico:
   $$\cos(\theta^*) = \cos(2.331122) \approx -0.689275$$
   $$1 - \cos(\theta^*) \approx 1 - (-0.689275) = 1.689275$$
   $$f(\theta^*) = \frac{2}{\pi} \frac{2.331122}{1.689275} \approx \frac{2}{3.14159265} \times 1.37995 \approx 0.8785672$$
6. Para los extremos: $\lim_{\theta \to 0^+} f(\theta) = \frac{2}{\pi} \lim_{\theta \to 0} \frac{1}{\sin\theta} = \infty$, y en $\theta = \pi$, $f(\pi) = \frac{2}{\pi} \frac{\pi}{1 - (-1)} = 1$.
   Por tanto, $\theta^*$ es el minimo global estricto, certificando la cota universal $\alpha_{\text{GW}} \approx 0.878567$.

---

### Ejercicio 6 (Nivel 3: Direccion de Newton Primal-Dual para SDP)
**Contexto**: Sea la SDP primal $\min \langle C, X \rangle$ s.a. $\mathcal{A}(X) = b, X \succeq 0$, y su dual $\max b^T y$ s.a. $\mathcal{A}^*(y) + S = C, S \succeq 0$.

**Enunciado**:
Deduce el sistema de ecuaciones lineales que determina la direccion de paso de Newton $(\Delta X, \Delta y, \Delta S)$ en el metodo de punto interior primal-dual con barrera perturbada $X S = \mu I$.

**Pista para tu cuadernillo**:
Simetriza la ecuacion no lineal $X S = \mu I$ utilizando el escalado de Nesterov-Todd o HKM para preservar la simetria de matrices.

**Resolucion y Demostracion formal paso a paso**:
1. Condiciones de optimalidad perturbadas (Central Path):
   $$\mathcal{A}(X) = b, \quad X \succ 0$$
   $$\mathcal{A}^*(y) + S = C, \quad S \succ 0$$
   $$X S = \mu I$$
2. La tercera ecuacion no es simetrica en general ($X S$ no es simetrica aun si $X$ y $S$ lo son).
   Se introduce un operador de simetrizacion invertible $P$:
   $$\frac{1}{2} (X S + S X) = \mu I \quad \text{(o parametrizacion de Helmberg-Rendl-Vanderbei-Wolkowicz)}$$
3. Linealizando mediante expansion de Taylor de primer orden alrededor del punto actual $(X, y, S)$:
   - Factibilidad primal: $\mathcal{A}(X + \Delta X) = b \implies \mathcal{A}(\Delta X) = b - \mathcal{A}(X) =: R_p$.
   - Factibilidad dual: $\mathcal{A}^*(y + \Delta y) + (S + \Delta S) = C \implies \mathcal{A}^*(\Delta y) + \Delta S = C - \mathcal{A}^*(y) - S =: R_d$.
   - Complementariedad simetrizada:
     $$\Delta X \cdot S + X \cdot \Delta S = \mu I - X S =: R_c$$
4. Simetrizando la complementariedad con el escalador simetrico $W$ ($W S W = X$):
   $$\frac{1}{2} \left( W^{-1} \Delta X W^{-1} + W \Delta S W \right) = \mu S^{-1} - X$$
5. Despejando $\Delta S = R_d - \mathcal{A}^*(\Delta y)$ e insertando en la ecuacion de traza primal:
   $$\mathcal{A} \left( W \left( \mathcal{A}^*(\Delta y) \right) W \right) = \text{rhs}$$
   lo que induce el llamado **Sistema Normal de Schur**, una matriz $m \times m$ simetrica y estrictamente definida positiva que se resuelve mediante factorizacion de Cholesky en tiempo $O(m^3 + m^2 n^2 + m n^3)$.

---

### Ejercicio 7 (Nivel 3: Fracaso de la Jerarquia Sherali-Adams para Max-Cut en Grafos Expansores)
**Contexto**: La jerarquia Sherali-Adams (SA) genera restricciones lineales sobre productos de variables booleanas pero sin restringir positividad semidefinida de matrices de Gram.

**Enunciado**:
Demuestra que para cualquier nivel constante $r = O(1)$, la jerarquia Sherali-Adams tiene una brecha de integralidad de $2 - o(1)$ para Max-Cut sobre grafos aleatorios $d$-regulares expansores (donde el corte maximo real es $\le \frac{1}{2} + O(1/\sqrt{d})$).

**Pista para tu cuadernillo**:
Construye una distribucion localmente consistente donde para cualquier conjunto de vertices de tamaño $r$, el grafo inducido es casi seguramente un bosque (arboles disjuntos), donde las restricciones son totalmente consistentes con corte de peso 1.

**Resolucion y Demostracion formal paso a paso**:
1. Sea $G$ un grafo aleatorio $d$-regular con $n$ vertices.
   Por el Teorema de Alon-Boppana y la conjetura de Friedman, el corte maximo satisface:
   $$\text{OPT}(G) \le \frac{n d}{4} + O(n \sqrt{d})$$
   Normalizado por el numero total de aristas $|E| = n d / 2$:
   $$\frac{\text{OPT}(G)}{|E|} \le \frac{1}{2} + O\left(\frac{1}{\sqrt{d}}\right)$$
2. En la jerarquia Sherali-Adams de nivel $r$, solo se evaluan subconjuntos de $k \le r$ vertices simultaneamente.
3. Propiedad de cintura (girth): En un grafo aleatorio $d$-regular, el girth (longitud del ciclo mas corto) es con alta probabilidad de orden $\Omega(\log_d n)$.
   Para cualquier $r = O(1)$, el girth es estrictamente mayor que $r$.
4. En consecuencia, cualquier subgrafo inducido por $\le r$ vertices es una coleccion de arboles disjuntos (bosque aciclico).
5. En un bosque, todo grafo es 2-coloreable (bipartito), por lo que admite un corte que corta el 100% de sus aristas locales.
6. Se pueden asignar probabilidades locales de SA donde cada arista se corta con probabilidad 1:
   $$\text{SA}_r(G) = |E| = \frac{n d}{2}$$
7. Ratio de aproximacion de Sherali-Adams:
   $$\frac{\text{SA}_r(G)}{\text{OPT}(G)} \ge \frac{1}{\frac{1}{2} + O(1/\sqrt{d})} \xrightarrow{d \to \infty} 2$$
   Esto prueba que Sherali-Adams sin SDP no puede superar el ratio trivial de $1/2$ (brecha de 2) en expansores.

---

### Ejercicio 8 (Nivel 3: SDP con Desigualdades Triangulares / CMM)
**Contexto**: Charikar, Makarychev y Makarychev (CMM, 2005) enriquecieron la SDP clasica imponiendo metricas cuadraticas $\ell_2^2$:
$$\|v_i - v_j\|_2^2 \le \|v_i - v_k\|_2^2 + \|v_k - v_j\|_2^2, \quad \forall i, j, k \in V$$

**Enunciado**:
Reescribe la condicion métrica $\ell_2^2$ en terminos de productos internos $\langle v_i, v_j \rangle$ y demuestra que esta restriccion corresponde a un corte valido en el cono de cortes de nivel 3 de la jerarquia Lasserre.

**Pista para tu cuadernillo**:
Recuerda que $\|v_i - v_j\|_2^2 = \|v_i\|^2 + \|v_j\|^2 - 2 \langle v_i, v_j \rangle = 2 - 2 X_{ij}$.

**Resolucion y Demostracion formal paso a paso**:
1. Desarrollando las normas cuadraticas con vectores unitarios $\|v_i\|_2^2 = 1$:
   $$\|v_i - v_j\|^2 = 2 - 2 \langle v_i, v_j \rangle$$
   $$\|v_i - v_k\|^2 = 2 - 2 \langle v_i, v_k \rangle$$
   $$\|v_k - v_j\|^2 = 2 - 2 \langle v_k, v_j \rangle$$
2. Sustituyendo en la desigualdad triangular:
   $$2 - 2 \langle v_i, v_j \rangle \le (2 - 2 \langle v_i, v_k \rangle) + (2 - 2 \langle v_k, v_j \rangle)$$
   $$2 - 2 X_{ij} \le 4 - 2 X_{ik} - 2 X_{jk}$$
   Dividiendo por 2:
   $$1 - X_{ij} \le 2 - X_{ik} - X_{jk} \iff X_{ik} + X_{jk} - X_{ij} \le 1$$
3. Formulacion booleana de partida:
   Para variables enteras $x_i \in \{-1, 1\}$, observamos la identidad:
   $$(1 - x_i x_k) (1 - x_k x_j) \ge 0 \iff 1 - x_i x_k - x_k x_j + x_i x_k^2 x_j \ge 0$$
   Como $x_k^2 = 1$, el ultimo termino se convierte en $x_i x_j$:
   $$1 - x_i x_k - x_k x_j + x_i x_j \ge 0 \iff x_i x_k + x_k x_j - x_i x_j \le 1$$
4. En la jerarquia Lasserre / SoS de grado 4, evaluando la pseudo-esperanza sobre el monomio al cuadrado:
   $$\tilde{\mathbb{E}} \left[ \Big( 1 - x_i x_k \Big) \Big( 1 - x_k x_j \Big) \right] \ge 0$$
   Por ende, la restriccion metrica triangulo es satisfecha automaticamente por cualquier solucion admisible de Lasserre de grado 4.

---

### Ejercicio 9 (Nivel 3: Construccion de la Matriz de Momentos $M_2(y)$)
**Contexto**: Considera 3 variables booleanas $x_1, x_2, x_3 \in \{-1, +1\}$ sujetas a $x_i^2 = 1$.
La base monomial de grado $\le 1$ es $m = [1, x_1, x_2, x_3]^T$.

**Enunciado**:
Escribe explicitamente la matriz de momentos $M_1(y)$ de dimension $4 \times 4$ en funcion del vector de momentos $y = (y_\emptyset, y_1, y_2, y_3, y_{12}, y_{13}, y_{23})$. Demuestra formalmente las condiciones necesarias y suficientes para que $M_1(y) \succeq 0$.

**Pista para tu cuadernillo**:
Multiplica el vector monomial $m$ por su transpuesto $m^T$ y aplica el operador lineal $\tilde{\mathbb{E}}$.

**Resolucion y Demostracion formal paso a paso**:
1. Producto externo de la base monomial:
   $$m m^T = \begin{bmatrix} 1 \\ x_1 \\ x_2 \\ x_3 \end{bmatrix} \begin{bmatrix} 1 & x_1 & x_2 & x_3 \end{bmatrix} = \begin{bmatrix}
   1 & x_1 & x_2 & x_3 \\
   x_1 & x_1^2 & x_1 x_2 & x_1 x_3 \\
   x_2 & x_2 x_1 & x_2^2 & x_2 x_3 \\
   x_3 & x_3 x_1 & x_3 x_2 & x_3^2
   \end{bmatrix}$$
2. Aplicando el operador pseudo-esperanza lineal $\tilde{\mathbb{E}}$, recordando que $x_i^2 = 1 \implies \tilde{\mathbb{E}}[x_i^2] = 1$:
   $$M_1(y) = \begin{bmatrix}
   1 & y_1 & y_2 & y_3 \\
   y_1 & 1 & y_{12} & y_{13} \\
   y_2 & y_{12} & 1 & y_{23} \\
   y_3 & y_{13} & y_{23} & 1
   \end{bmatrix}$$
3. Condiciones para que $M_1(y) \succeq 0$:
   Por el Criterio de Sylvester, todos los menores principales deben ser no negativos:
   - Menores de orden 1: $1 > 0$ (trivial).
   - Menores de orden 2: $1 - y_i^2 \ge 0 \implies |y_i| \le 1$, y $1 - y_{ij}^2 \ge 0 \implies |y_{ij}| \le 1$.
   - Menores de orden 3 sobre bloques $\{1, x_i, x_j\}$:
     $$\det \begin{bmatrix} 1 & y_i & y_j \\ y_i & 1 & y_{ij} \\ y_j & y_{ij} & 1 \end{bmatrix} = 1 + 2 y_i y_j y_{ij} - y_i^2 - y_j^2 - y_{ij}^2 \ge 0$$
   - Menor de orden 4 ($\det M_1(y) \ge 0$).
4. Estas desigualdades semidefinidas imponen restricciones no lineales convexas sobre las correlaciones por pares, impidiendo configuraciones logicamente contradictorias.

---

### Ejercicio 10 (Nivel 4: Positivstellensatz de Putinar y Convergencia en Grado $2n$)
**Contexto**: El cubo booleano es $K = \{ x \in \mathbb{R}^n : x_i^2 - 1 = 0, \forall i = 1, \dots, n \}$.

**Enunciado**:
Demuestra que para cualquier polinomio real $p(x)$ que sea estrictamente positivo en $K$ ($p(x) > 0, \forall x \in \{-1, 1\}^n$), la jerarquia Sum-of-Squares de grado $2n$ provee un certificado algebraico exacto de positividad.

**Pista para tu cuadernillo**:
Usa la base de Fourier/Walsh multilineal de funciones sobre el cubo booleano para descomponer $p(x)$ en polinomios indicadores de cada vertice.

**Resolucion y Demostracion formal paso a paso**:
1. Para cada vertice fijado $v \in \{-1, +1\}^n$, definimos el polinomio delta de Dirac / indicador booleano:
   $$\delta_v(x) = \prod_{i=1}^n \left( \frac{1 + v_i x_i}{2} \right)$$
2. Evaluando en cualquier $x \in \{-1, +1\}^n$:
   $$\delta_v(x) = \begin{cases} 1 & \text{si } x = v \\ 0 & \text{si } x \neq v \end{cases}$$
3. Observa que como $\delta_v(x) \in \{0, 1\}$ sobre el cubo, se cumple la identidad $\delta_v(x) = (\delta_v(x))^2$.
   Modulo el ideal de restricciones $I = \langle x_1^2 - 1, \dots, x_n^2 - 1 \rangle$:
   $$\delta_v(x) \equiv (\delta_v(x))^2 \pmod I$$
4. Cualquier polinomio $p(x)$ sobre $\{-1, +1\}^n$ se puede interpolar exactamente como:
   $$p(x) \equiv \sum_{v \in \{-1, +1\}^n} p(v) \delta_v(x) \pmod I$$
5. Dado que por hipotesis $p(x) > 0$ en todo el cubo, tenemos $p(v) > 0$ para cada $v$.
   Podemos definir $c_v = \sqrt{p(v)} \in \mathbb{R}_{> 0}$.
6. Reescribiendo la expresion:
   $$p(x) \equiv \sum_{v \in \{-1, +1\}^n} \left( c_v \delta_v(x) \right)^2 \pmod I$$
   $$p(x) = \sum_{v \in \{-1, +1\}^n} \left( c_v \delta_v(x) \right)^2 + \sum_{i=1}^n q_i(x) (x_i^2 - 1)$$
7. El grado maximo de $\delta_v(x)$ es $n$, luego $(c_v \delta_v(x))^2$ tiene grado maximo $2n$.
   Esto certifica que en a lo sumo $2n$ pasos (grado $d = 2n$), la jerarquia SoS colapsa la brecha de integralidad a cero absoluto y recupera el casco convexo integral.

---

### Ejercicio 11 (Nivel 4: Descomposicion Robusta de Tensores via SoS de Grado 4)
**Contexto**: Se tiene un tensor simetrico de orden 4 contaminado por ruido adverso $T = \sum_{i=1}^r v_i^{\otimes 4} + E$, donde $\{v_i\}$ son ortonormales en $\mathbb{R}^n$.

**Enunciado**:
Muestra como formular la recuperacion de los componentes $\{v_i\}$ mediante optimizacion SoS de grado 4 sobre la esfera y demuestra que el programa es inmune a perturbaciones $\|E\|_F \le \epsilon$.

**Pista para tu cuadernillo**:
Maximiza $\tilde{\mathbb{E}}[\langle T, x^{\otimes 4} \rangle]$ sujeto a la restriccion esferica $\tilde{\mathbb{E}}[\|x\|_2^2] = 1$ y $\tilde{\mathbb{E}}[\|x\|_2^4] = 1$.

**Resolucion y Demostracion formal paso a paso**:
1. El problema no convexo clasico es $\max_{\|x\|_2 = 1} T(x, x, x, x) = \sum_{i=1}^r \langle v_i, x \rangle^4 + E(x, x, x, x)$.
2. Relajacion SoS de grado 4: Se busca una pseudo-esperanza $\tilde{\mathbb{E}}$ de grado 4 sobre $x \in \mathbb{R}^n$:
   $$\max_{\tilde{\mathbb{E}}} \tilde{\mathbb{E}}[T(x, x, x, x)] \quad \text{s.a.} \quad \tilde{\mathbb{E}}[\|x\|_2^2] = 1, \; \tilde{\mathbb{E}}[(\|x\|_2^2 - 1)^2] = 0$$
3. Por ortonormalidad de $\{v_i\}$, completamos a una base ortonormal de $\mathbb{R}^n$.
   Por la desigualdad de Parseval en pseudo-esperanzas:
   $$\tilde{\mathbb{E}} \left[ \sum_{i=1}^n \langle v_i, x \rangle^2 \right] = \tilde{\mathbb{E}}[\|x\|_2^2] = 1$$
4. Usando la propiedad de cuasi-convexidad SoS:
   $$\sum_{i=1}^r \tilde{\mathbb{E}}[\langle v_i, x \rangle^4] \le \left( \max_i \tilde{\mathbb{E}}[\langle v_i, x \rangle^2] \right) \sum_{i=1}^r \tilde{\mathbb{E}}[\langle v_i, x \rangle^2] \le \max_i \tilde{\mathbb{E}}[\langle v_i, x \rangle^2]$$
5. La matriz de momentos de orden 2 restringida $M = \tilde{\mathbb{E}}[x x^T]$ tiene autovalores dominados por los proyectores $v_i v_i^T$.
   Bajo perturbacion espectral $\|E\|_{op} \le \epsilon$, el Teorema de Davis-Kahan garantiza que el subespacio propio principal de $M$ dista de $\{v_i\}$ en a lo sumo $O(\epsilon)$, permitiendo extraer los vectores originales por descomposicion espectral en tiempo polinomial $n^{O(1)}$.

---

### Ejercicio 12 (Nivel 4: Teorema Majority is Stablest y Optimalidad de GW)
**Contexto**: El Teorema Majority is Stablest (Mossel, O'Donnell, Oleszkiewicz 2005) analiza la estabilidad al ruido $S_\rho(f) = \mathbb{E}[f(x) f(y)]$ donde $\mathbb{E}[x_i y_i] = \rho$.

**Enunciado**:
Enuncia formalmente el Teorema Majority is Stablest y muestra su conexion logica directa con la optimalidad del factor $\alpha_{\text{GW}} = 0.878$ para Max-Cut bajo la UGC.

**Pista para tu cuadernillo**:
Relaciona la estabilidad de la funcion mayoria con la probabilidad geometrica de corte del hiperplano aleatorio sobre vectores gaussianos correlacionados.

**Resolucion y Demostracion formal paso a paso**:
1. Sea $f: \{-1, 1\}^n \to [-1, 1]$ con $\mathbb{E}[f] = 0$ y con influencias individuales bajas: $\max_i \text{Inf}_i(f) \le \tau$.
2. Teorema Majority is Stablest (MOO 2005):
   Para todo $\rho \in (-1, 0)$ y todo $\epsilon > 0$, existe $\tau > 0$ tal que:
   $$\mathbb{S}_\rho(f) \ge \frac{2}{\pi} \arcsin(\rho) - \epsilon = 1 - \frac{2}{\pi} \arccos(\rho) - \epsilon$$
   y la igualdad asintotica se alcanza cuando $f$ es la funcion mayoria $\text{Maj}_n(x) = \text{sign}(\sum x_i)$.
3. Reduccion de Khot-Kindler-Mossel-O'Donnell (KKMO 2007):
   Se construye una reduccion desde una instancia de Unique Games con etiqueta $L$ al problema de Max-Cut.
   En la reduccion, la variable de Unique Games se codifica mediante un test de dictador de larga distancia sobre el hipercubo booleano $\{ -1, 1 \}^L$.
4. Si la instancia de Unique Games es satisfacible ($1 - \eta$), la funcion dictador produce un corte de peso $1 - \frac{\arccos(\rho)}{\pi}$.
5. Si la instancia es insatisfacible ($\le \eta$), ninguna variable tiene influencia alta, por lo que el Teorema Majority is Stablest garantiza que ningun corte entero puede superar $\frac{1 - \rho}{2}$.
6. La razon entre ambos casos es precisamente:
   $$\min_{\rho \in [-1, 1]} \frac{1 - \frac{\arccos(\rho)}{\pi}}{\frac{1 - \rho}{2}} = \min_{\theta \in [0, \pi]} \frac{\frac{\theta}{\pi}}{\frac{1 - \cos\theta}{2}} = \alpha_{\text{GW}} \approx 0.878567$$
   Por ende, si existiera un algoritmo polinomial con ratio $\alpha_{\text{GW}} + \epsilon$, resolveria Unique Games en tiempo polinomial, refutando la UGC.

---

### Ejercicio 13 (Nivel 5: Teorema de Universalidad de Raghavendra para 2-CSPs)
**Contexto**: Sea $\Pi$ un problema general de satisfaccion de restricciones con 2 variables por restriccion (2-CSP).

**Enunciado**:
Presenta la arquitectura formal del Teorema de Raghavendra (STOC 2008), demostrando que para todo 2-CSP, el integrality gap de la relajacion SDP basica es cuantitativamente identico al factor de inaproximabilidad algoritmica bajo UGC.

**Pista para tu cuadernillo**:
Explica como el algoritmo de redondeo genera vectores gaussianos multivariados acoplados con la matriz de covarianza de la SDP y como el integrality gap instance sirve de gadget para la reduccion PCP.

**Resolucion y Demostracion formal paso a paso**:
1. Sea un 2-CSP con alfabeto $\Sigma$. La relajacion SDP asigna un vector $v_{(i, a)}$ para cada vertice $i$ y etiqueta $a \in \Sigma$.
2. Sea $\text{Gap}_{\text{SDP}} = \inf_G \frac{\text{OPT}(G)}{\text{SDP}(G)}$.
3. Raghavendra diseño un esquema algoritmico generico:
   - Resuelve la SDP obteniendo vectores $\{v_{(i, a)}\}$.
   - Proyecta mediante variables gaussianas multidimensionales acopladas por la matriz de covarianza de la SDP.
   - Aplica un redondeo local de maxima verosimilitud en cada vertice de forma independiente condicional a los factores gaussianos compartidos.
4. Para la dureza condicional: Si existe una instancia de integrality gap donde $\text{SDP} = c$ pero $\text{OPT} = s$:
   Raghavendra utiliza directamente esa instancia exacta como el predicado de testeo de una construccion PCP a partir de Unique Games.
5. Mediante el Principio de Invarianza de Mossel (generalizacion no lineal de Berry-Esseen a polinomios multivariados), demuestra que si la UGC es cierta, la mejor garantia de cualquier asignacion entera coincide exactamente con el valor $s$ obtenido por el redondeo gaussiano.
6. En consecuencia, no existe ningun algoritmo polinomial que alcance una garantia $s + \epsilon$, cerrando de forma definitiva la complejidad de aproximacion de todos los 2-CSPs.

---

### Ejercicio 14 (Nivel 5: Algoritmo Subexponencial de Barak-Steurer para Unique Games)
**Contexto**: Se creia que Unique Games era NP-dificil con complejidad $2^{\Omega(n)}$.

**Enunciado**:
Describe el algoritmo de Barak-Steurer-Raghavendra (2012) que utiliza la jerarquia SoS de grado $d$ para resolver Unique Games en tiempo subexponencial $2^{O(n^{\epsilon})}$. Detalla como la cota espectral del Laplaciano normalizado determina el grado necesario de SoS.

**Pista para tu cuadernillo**:
Divide el grafo segun los autovalores del Laplaciano: si hay muchos autovalores chicos, usa proyeccion local; si no, el grafo expande y la pseudo-esperanza se redondea globalmente.

**Resolucion y Demostracion formal paso a paso**:
1. Sea $G$ el grafo de restricciones de una instancia de Unique Games con alfabeto $k$.
   Sea $L = I - D^{-1/2} A D^{-1/2}$ su matriz Laplaciana normalizada con autovalores $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_n \le 2$.
2. Sea $r = |\{ i : \lambda_i \le \tau \}|$ el numero de autovalores pequenios del Laplaciano.
3. Dicotomia espectral:
   - Caso 1 ($r \le n^\epsilon$): Hay pocos autovalores chicos.
     El subespacio de baja frecuencia tiene dimension $r$. La jerarquia SoS de grado $d = O(r)$ puede "fijar" las coordenadas dominantes en ese subespacio. Como el grado es $d = n^\epsilon$, la SDP de SoS se resuelve en tiempo $n^{O(d)} = 2^{O(n^\epsilon \log n)}$.
   - Caso 2 ($r > n^\epsilon$): Hay muchos autovalores chicos.
     Por la desigualdad de Cheeger generalizada para multiples conjuntos (Lee, Gharan, Trevisan 2014), el grafo admite una particion en al menos $r$ componentes conexas donde las aristas de corte son una fraccion minima.
4. El algoritmo de SoS realiza acondicionamiento sobre pseudo-distribuciones: al medir una pseudo-esperanza en un subconjunto aleatorio de vertices, la varianza global en las componentes restantes colapsa rapidamente debido a la expansion de orden superior.
5. Combinando ambos casos, SoS de grado $d = O(n^\epsilon)$ resuelve la instancia en tiempo subexponencial:
   $$\text{Tiempo} = 2^{O(n^\epsilon \log n)}$$
   lo que desmiente que Unique Games sea NP-dificil bajo la hipotesis de tiempo exponencial estricto (ETH).

---

### Ejercicio 15 (Nivel 5: Cota Inferior de Grado SoS para Refutacion de 3-XOR Aleatorio)
**Contexto**: Una instancia aleatoria de 3-XOR con $m = \Delta n$ clausulas es insatisfacible con alta probabilidad para $\Delta \gg 1$.

**Enunciado**:
Demuestra formalmente que la jerarquia Sum-of-Squares requiere grado $d = \Omega(n)$ para certificar que una instancia aleatoria de 3-XOR no es satisfacible, probando la existencia de pseudo-esperanzas consistentes de grado lineal que afirman satisfacibilidad del 100%.

**Pista para tu cuadernillo**:
Construye la pseudo-esperanza nula sobre paridades no cerradas utilizando el metodo de pseudo-calibracion de Barak et al.

**Resolucion y Demostracion formal paso a paso**:
1. Sea una instancia de 3-XOR: $\prod_{i \in C_j} x_i = b_j$ con $b_j \in \{-1, +1\}$ uniformes e independientes, $j = 1, \dots, m$.
2. Para cualquier asignacion booleana real $x$, la fraccion maxima de clausulas satisfechas es $\frac{1}{2} + O(1/\sqrt{\Delta})$ con alta probabilidad.
3. Se busca construir un operador lineal $\tilde{\mathbb{E}}: \mathbb{R}[x]_{\le d} \to \mathbb{R}$ tal que:
   $$\tilde{\mathbb{E}} \left[ \prod_{i \in C_j} x_i \right] = b_j, \quad \forall j = 1, \dots, m$$
   y simultaneamente la matriz de momentos $M_{d/2}(\tilde{\mathbb{E}}) \succeq 0$.
4. Construccion via Pseudo-Calibracion (Barak, Kelner, Kothari, Steurer 2016):
   Se define el valor de los coeficientes de Fourier de la pseudo-esperanza igualando la proyeccion ortogonal de la distribucion condicional verdadera sobre el espacio de polinomios de grado bajo.
5. Para un monomio $x_S$ ($S \subseteq [n]$ con $|S| \le d$), $\tilde{\mathbb{E}}[x_S]$ se define mediante sumas de caminos en el grafo de hiperaristas de clausulas que colapsan paridades hacia $S$.
6. Si el grado $d \le c \cdot n$ para una constante $c > 0$, el grafo de hiperaristas no contiene ciclos de paridad redundantes de longitud menor que $d$ gracias a la expansion de los hipergrafos aleatorios.
7. Analisis espectral de la Matriz de Momentos:
   Se descompone $M_{d/2} = I + B$, donde $B$ es una matriz de bloques indexada por conjuntos.
   Utilizando la desigualdad de concentracion de traza de matrices aleatorias (metodo de traza de momentos $\mathbb{E}[\text{Tr}(B^{2k})]$):
   $$\|B\|_{op} \le O\left( \sqrt{\frac{d^3}{n}} \right) < 1 \quad \text{para } d = \Omega(n)$$
8. Como $\|B\|_{op} < 1$, se cumple que $M_{d/2} = I + B \succ 0$ estrictamente.
   Esto demuestra que SoS de grado lineal $d = \Omega(n)$ es completamente "engañado", creyendo que la formula es 100% satisfacible, estableciendo una cota inferior de integrality gap insuperable en tiempo subexponencial.


---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: La Barrera de Grado SoS para Clique Maximo en Grafos Aleatorios $G(n, 1/2)$
En un grafo aleatorio de Erdos-Renyi $G \sim G(n, 1/2)$, el tamano del clique maximo es con probabilidad $1 - o(1)$ exactamente:
$$\omega(G) = (2 \pm o(1)) \log_2 n.$$
Sin embargo, el mejor algoritmo polinomial conocido (algoritmo espectral de Alon-Krivelevich-Sudakov 1998) solo puede encontrar un clique "plantado" si su tamano supera $\Omega(\sqrt{n})$.
Demuestre formalmente el teorema de Grigoriev (2001) y Schoenebeck (FOCS 2008):
*Para cualquier constante $\epsilon > 0$, la jerarquia Sum-of-Squares de grado $d = \Omega(n^\delta)$ (con $\delta > 0$) no puede refutar la existencia de un clique de tamano $k = n^{1/2 - \epsilon}$, exhibiendo una pseudo-distribucion valida donde $\tilde{\mathbb{E}}\left[ \sum_{i=1}^n x_i \right] \ge n^{1/2 - \epsilon}$.*

#### Solucion
Sea el grafo aleatorio $G = (V, E) \sim G(n, 1/2)$ y sea el sistema de polinomios SoS:
$$x_i^2 = x_i \quad \forall i \in V, \quad x_i x_j = 0 \quad \forall (i, j) \notin E, \quad \sum_{i=1}^n x_i = k.$$
1. **Definicion del Funcional de Pseudo-Esperanza**:
   Buscamos construir un operador lineal $\tilde{\mathbb{E}}: \mathbb{R}[x]_{\le 2d} \to \mathbb{R}$ tal que para cualquier conjunto de vertices $S \subseteq V$ con $|S| \le 2d$:
   - Si el subgrafo inducido $G[S]$ es un clique, asignamos un valor positivo:
     $$\tilde{\mathbb{E}}\left[ \prod_{i \in S} x_i \right] = \frac{\binom{k}{|S|}}{\binom{n}{|S|}} \approx \left(\frac{k}{n}\right)^{|S|}.$$
   - Si el subgrafo inducido $G[S]$ no es un clique (contiene al menos un par no adyacente $(u, v) \notin E$), asignamos:
     $$\tilde{\mathbb{E}}\left[ \prod_{i \in S} x_i \right] = 0.$$
2. **La Matriz de Momentos y el Teorema de Falsificacion Local**:
   Sea la matriz de momentos $M_d \in \mathbb{R}^{\binom{n}{\le d} \times \binom{n}{\le d}}$ indexada por subconjuntos de vertices $I, J \subseteq V$ con $|I|, |J| \le d$:
   $$(M_d)_{I, J} = \tilde{\mathbb{E}}[x_I x_J] = \tilde{\mathbb{E}}[x_{I \cup J}].$$
   Para probar que $\tilde{\mathbb{E}}$ es una pseudo-distribucion admisible de grado $d$, debemos demostrar que $M_d \succeq 0$.
   Descomponemos la matriz de momentos en bloques segun el tamano de los conjuntos y proyectamos sobre el subespacio ortogonal a los cliques no conexos.
3. **Cota de Concentracion Espectral de Traza de Matrices**:
   Sea $A$ la matriz de adyacencia del grafo aleatorio y sea $B_S$ el tensor de indicadores de cliques.
   Por la formula de traza de momentos de matrices aleatorias de Wigner y la expansion en arboles de Ribet-Kesten:
   La probabilidad de que un camino cerrado de momentos de longitud $2m$ contenga una contradiccion topologica esta acotada por:
   $$\mathbb{E}[\text{Tr}((M_d - \mathbb{E}[M_d])^{2m})] \le \binom{n}{d} \left( \frac{d^2}{n} \cdot k^2 \right)^m.$$
   Para que el radio espectral de la perturbacion sea estrictamente menor que el autovalor dominante de la matriz esperada:
   $$\frac{d^2 k^2}{n} \ll 1 \iff k \ll \frac{\sqrt{n}}{d}.$$
   Si el grado es $d = n^\delta$ con $\delta < \epsilon$:
   $$k = n^{1/2 - \epsilon} \ll \frac{\sqrt{n}}{n^\delta} = n^{1/2 - \delta}.$$
   Por consiguiente, el operador de momentos satisface $M_d \succ 0$ estrictamente con probabilidad $1 - o(1)$ sobre el grafo aleatorio.
4. **Implicacion Epistemologica Fundamental**:
   El metodo de Sum-of-Squares de grado $n^\delta$ (que requiere tiempo de cómputo cuasi-exponencial $n^{\mathcal{O}(n^\delta)} = 2^{\mathcal{O}(n^\delta \log n)}$) "cree" con certeza analitica absoluta que el grafo contiene un clique de tamano $n^{1/2 - \epsilon}$, cuando en realidad el clique verdadero es menor a $2 \log_2 n$.
   Esto demuestra la existencia de una brecha estadistico-computacional infranqueable para todas las jerarquias convexas semidefinidas.

---

### Ejercicio 17: Pseudo-Calibracion y la Resistencia Universal ante SoS
Considere el marco de **Pseudo-Calibracion** (Barak, Kelner, Kothari, Steurer, FOCS 2016) para probar cotas inferiores de SoS.
Demuestre formalmente que cualquier operador lineal $\tilde{\mathbb{E}}$ obtenido mediante la proyeccion ortogonal de la distribucion condicional verdadera sobre la base de polinomios de Hermite/Fourier de bajo grado satisface automaticamente las restricciones de igualdad lineal de la jerarquia SoS.

#### Solucion
Sea $\Omega = \{-1, 1\}^N$ el espacio de configuraciones discretas y sea $P_{\text{alt}}$ una distribucion con una estructura plantada (e.g. un clique o un vector disperso) y $P_{\text{null}}$ la distribucion nula uniforme pura.
1. **Razon de Verosimilitud y Expansion de Fourier**:
   La razon de verosimilitud de la distribucion plantada respecto a la nula es:
   $$L(y) = \frac{P_{\text{alt}}(y)}{P_{\text{null}}(y)} = \sum_{S \subseteq [N]} \hat{L}(S) \chi_S(y),$$
   donde $\chi_S(y) = \prod_{i \in S} y_i$ son los caracteres ortonormales de Walsh-Fourier y $\hat{L}(S) = \mathbb{E}_{y \sim P_{\text{null}}}[L(y) \chi_S(y)] = \mathbb{E}_{y \sim P_{\text{alt}}}[\chi_S(y)]$.
2. **Definicion de Pseudo-Calibracion**:
   El funcional de pseudo-esperanza pseudo-calibrado para un polinomio $P(x, y)$ se define truncando la expansion de Fourier de la distribucion condicional a los grados de Fourier menores o iguales a $\tau$:
   $$\tilde{\mathbb{E}}_y[x_I] = \sum_{\substack{S \subseteq [N] \\ |S| \le \tau}} \mathbb{E}_{(x, y) \sim P_{\text{alt}}}[x_I \chi_S(y)] \chi_S(y).$$
3. **Satisfaccion Automatica de Restricciones Lineales**:
   Sea una restriccion algebraica del problema de la forma $A x = b$, es decir:
   $$\sum_{i=1}^n A_{j, i} x_i = b_j \quad \forall j.$$
   Evaluamos la pseudo-esperanza del lado izquierdo bajo la definicion pseudo-calibrada:
   $$\tilde{\mathbb{E}}_y\left[ \sum_{i=1}^n A_{j, i} x_i \right] = \sum_{i=1}^n A_{j, i} \tilde{\mathbb{E}}_y[x_i] = \sum_{i=1}^n A_{j, i} \sum_{|S| \le \tau} \mathbb{E}_{(x, y)}[x_i \chi_S(y)] \chi_S(y)$$
   $$= \sum_{|S| \le \tau} \left( \mathbb{E}_{(x, y)}\left[ \left(\sum_{i=1}^n A_{j, i} x_i\right) \chi_S(y) \right] \right) \chi_S(y).$$
   Dado que en la distribucion verdadera $P_{\text{alt}}$ la variable oculta $x$ satisface **estrictamente** las restricciones algebraicas $\sum_{i=1}^n A_{j, i} x_i = b_j$:
   $$\mathbb{E}_{(x, y)}\left[ \left(\sum_{i=1}^n A_{j, i} x_i\right) \chi_S(y) \right] = \mathbb{E}_{(x, y)}[b_j \chi_S(y)] = b_j \mathbb{E}_{y \sim P_{\text{null}}}[L(y) \chi_S(y)] = b_j \hat{L}(S).$$
   Sustituyendo de regreso en la sumatoria:
   $$\tilde{\mathbb{E}}_y\left[ \sum_{i=1}^n A_{j, i} x_i \right] = \sum_{|S| \le \tau} b_j \hat{L}(S) \chi_S(y) = b_j \sum_{|S| \le \tau} \hat{L}(S) \chi_S(y) = b_j \cdot 1 = b_j \quad (\text{para } S = \emptyset \text{ con } \hat{L}(\emptyset)=1).$$
   Por lo tanto, la pseudo-esperanza satisface exactamente la restriccion $\tilde{\mathbb{E}}[A x] = b$.
   Este resultado prueba formalmente que la pseudo-calibracion genera pseudo-momentos algebraicamente consistentes por construccion, reduciendo el problema de cotas inferiores de SoS exclusivamente al analisis espectral de la positividad semidefinida del Hessiano de Fourier.
