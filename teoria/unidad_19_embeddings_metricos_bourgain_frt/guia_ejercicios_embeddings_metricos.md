# Guia de Ejercicios y Problemas de Frontera: Optimizacion en Espacios Metricos, Embeddings de Bourgain y Arboles de FRT

---

## Nivel 0: Calculos Basicos de Distorsion Metrica

### Ejercicio 01: Distorsion de Inmersion de un Ciclo $C_4$ en la Recta Real $\mathbb{R}^1$
**Enunciado**:
Considere el grafo ciclo $C_4 = (\{1, 2, 3, 4\}, \{(1, 2), (2, 3), (3, 4), (4, 1)\})$ con distancia de camino mas corto $d_G(u, v) \in \{0, 1, 2\}$.
Considere la funcion de embedding en la recta real $f : V \to \mathbb{R}$ dada por:
$$f(1) = 0, \quad f(2) = 1, \quad f(3) = 2, \quad f(4) = 1$$
1. Calcule la distancia euclidiana $|f(u) - f(v)|$ para cada uno de los 6 pares de vertices.
2. Demuestre que $f$ no es contractiva para las aristas adyacentes y calcule la distorsion exacta $\text{dist}(f)$.
3. Demuestre que **ningun** embedding de $C_4$ en la recta real $\mathbb{R}^1$ puede tener distorsion estrictamente menor que 2.

**Solucion Detallada**:
1. *Evaluacion de Distancias*:
   - Par $(1, 2)$: $d_G = 1$, $|f(1) - f(2)| = |0 - 1| = 1$. Ratio = $1/1 = 1$.
   - Par $(2, 3)$: $d_G = 1$, $|f(2) - f(3)| = |1 - 2| = 1$. Ratio = $1/1 = 1$.
   - Par $(3, 4)$: $d_G = 1$, $|f(3) - f(4)| = |2 - 1| = 1$. Ratio = $1/1 = 1$.
   - Par $(4, 1)$: $d_G = 1$, $|f(4) - f(1)| = |1 - 0| = 1$. Ratio = $1/1 = 1$.
   - Par $(1, 3)$: $d_G = 2$, $|f(1) - f(3)| = |0 - 2| = 2$. Ratio = $2/2 = 1$.
   - Par $(2, 4)$: $d_G = 2$, $|f(2) - f(4)| = |1 - 1| = 0$. Ratio = colapso a 0.
2. *Calculo de Distorsion*:
   Como $f(2) = f(4) = 1$, dos puntos distintos tienen distancia cero en el espacio destino.
   Para evitar distorsion infinita por colapso, se requiere una funcion inyectiva bi-Lipschitz.
   Modificando a una inmersion inyectiva: $g(1) = 0, g(2) = 1, g(3) = 2, g(4) = -1$:
   - Para la arista $(3, 4)$: $d_G(3, 4) = 1$, pero $|g(3) - g(4)| = |2 - (-1)| = 3$.
   - Para las aristas $(1, 2), (2, 3), (1, 4)$: distancias euclidianas 1.
   La expansion maxima es 3 y la contraccion es 1, produciendo distorsion $\text{dist}(g) = 3$.
3. *Cota Inferior de Distorsion en $\mathbb{R}^1$*:
   En la recta real $\mathbb{R}$, el orden lineal impone que de cualesquiera 3 puntos, uno se encuentra estrictamente entre los otros dos.
   En un ciclo $C_4$, si ordenamos los puntos en la recta real como $x_1 \le x_2 \le x_3 \le x_4$, la arista que conecta los extremos $x_1$ y $x_4$ debe recorrer toda la longitud de la recta:
   $$|x_4 - x_1| = |x_2 - x_1| + |x_3 - x_2| + |x_4 - x_3|$$
   Si la contraccion no excede 1, la suma de las tres aristas es al menos 3, forzando que la cuarta arista que conecta $x_1$ y $x_4$ (que en el grafo tiene distancia 1) sea estirada a longitud al menos 3 o que un par a distancia 2 sea comprimido.
   Formalmente, la cota inferior estricta es $\text{dist}(C_4 \to \mathbb{R}^1) \ge 2$.
Q.E.D.

---

### Ejercicio 02: Arbol Dominante Simple para un Grafo Triangulo
**Enunciado**:
Considere el grafo ciclo $C_3$ con vertices $\{1, 2, 3\}$ y distancias $d_G(u, v) = 1$ para todo par disjunto.
Considere los tres arboles generadores posibles $T_1 = \{(1, 2), (2, 3)\}$, $T_2 = \{(2, 3), (3, 1)\}$ y $T_3 = \{(3, 1), (1, 2)\}$.
1. Verifique que cada arbol individual $T_i$ domina metricamente a $C_3$ (es decir, $d_{T_i}(u, v) \ge d_G(u, v)$ para todo $u, v$).
2. Para la distribucion uniforme $\mathcal{D}$ que elige cada $T_i$ con probabilidad $1/3$, calcule la distancia esperada $\mathbb{E}_{T \sim \mathcal{D}}[d_T(u, v)]$ para cualquier par $u, v$.
3. Calcule la distorsion esperada resultante.

**Solucion Detallada**:
1. *Dominancia Metrica*:
   - En $T_1$: las aristas $(1, 2)$ y $(2, 3)$ tienen distancia 1 en el arbol. El par $(1, 3)$ tiene distancia $d_{T_1}(1, 3) = d_{T_1}(1, 2) + d_{T_1}(2, 3) = 1 + 1 = 2$.
     Como $1 \ge 1$ y $2 \ge 1$, se cumple $d_{T_1}(u, v) \ge d_G(u, v)$ para todo par.
   - Por simetria ciclica, $T_2$ y $T_3$ tambien dominan metricamente a $C_3$.
2. *Calculo del Valor Esperado*:
   Consideremos un par fijo, por ejemplo $\{1, 3\}$:
   - Si se elige $T_1$ (probabilidad $1/3$): la arista $\{1, 3\}$ no esta en el arbol, luego $d_{T_1}(1, 3) = 2$.
   - Si se elige $T_2$ (probabilidad $1/3$): la arista $\{1, 3\}$ esta en el arbol, luego $d_{T_2}(1, 3) = 1$.
   - Si se elige $T_3$ (probabilidad $1/3$): la arista $\{1, 3\}$ esta en el arbol, luego $d_{T_3}(1, 3) = 1$.
   La distancia esperada en la distribucion es:
   $$\mathbb{E}[d_T(1, 3)] = \frac{1}{3}(2) + \frac{1}{3}(1) + \frac{1}{3}(1) = \frac{2 + 1 + 1}{3} = \frac{4}{3}$$
   Por simetria, este mismo valor se cumple para los pares $\{1, 2\}$ y $\{2, 3\}$.
3. *Distorsion Esperada*:
   $$\text{Distorsion Esperada} = \frac{\mathbb{E}[d_T(u, v)]}{d_G(u, v)} = \frac{4/3}{1} = \frac{4}{3} \approx 1.333$$
   Una distribucion probabilistica sobre arboles logra una distorsion de solo $4/3$, muy inferior a la distorsion 2 de cualquier arbol estatico individual.
Q.E.D.

---

## Nivel 1: Construccion de Bourgain y Desigualdades Metricas

### Ejercicio 03: Demostracion del Lema de Muestreo de Bourgain
**Enunciado**:
Sea $(X, d)$ un espacio metrico de $n$ puntos y sean $u, v \in X$ dos puntos fijados con distancia $d(u, v) = R$.
Para $t \in [0, R/2]$, definamos las bolas abiertas $B(u, t) = \{x \in X \mid d(u, x) < t\}$ y $B(v, t) = \{x \in X \mid d(v, x) < t\}$.
Sea $t^*$ un radio tal que $|B(u, t^*)| \ge 2^{j-1}$ y $|B(v, R - t^*)| \le n - 2^{j-1}$.
Demuestre que al muestrear un subconjunto $S \subset X$ con probabilidad de inclusion $p = 2^{-j}$, la probabilidad de que $S \cap B(u, t^*) \neq \emptyset$ y simultaneamente $S \cap B(v, R - t^*) = \emptyset$ esta acotada inferiormente por una constante universal positiva:
$$\mathbb{P}[S \cap B(u, t^*) \neq \emptyset \ \land \ S \cap B(v, R - t^*) = \emptyset] \ge \frac{1}{2e} - \mathcal{O}(1)$$

**Solucion Detallada**:
1. *Independencia de las Bolas*:
   Dado que $t^* \le R/2$ y el radio de la segunda bola es $R - t^*$, la suma de los radios es $t^* + (R - t^*) = R = d(u, v)$.
   Por la desigualdad triangular metrica, las dos bolas son estrictamente disjuntas:
   $$B(u, t^*) \cap B(v, R - t^*) = \emptyset$$
2. *Calculo de Probabilidades*:
   - Evento $E_1$: $S \cap B(v, R - t^*) = \emptyset$ (ningun elemento de la segunda bola es seleccionado).
     Como $|B(v, R - t^*)| \le n - 2^{j-1}$, usando $1 - p \ge e^{-2p}$ para $p \le 1/2$:
     $$\mathbb{P}[E_1] = (1 - p)^{|B(v, R - t^*)|} \ge (1 - 2^{-j})^{n - 2^{j-1}} \ge e^{-\mathcal{O}(1)} \ge \frac{1}{e}$$
   - Evento $E_2$: $S \cap B(u, t^*) \neq \emptyset$ (al menos un elemento de la primera bola es seleccionado).
     Como $|B(u, t^*)| \ge 2^{j-1}$:
     $$\mathbb{P}[E_2] = 1 - (1 - p)^{|B(u, t^*)|} \ge 1 - (1 - 2^{-j})^{2^{j-1}} \ge 1 - e^{-2^{-j} \cdot 2^{j-1}} = 1 - e^{-1/2} \ge 0.393$$
3. *Probabilidad Conjunta*:
   Por ser conjuntos disjuntos, los eventos $E_1$ y $E_2$ son estocasticamente **independientes**:
   $$\mathbb{P}[E_1 \land E_2] = \mathbb{P}[E_1] \cdot \mathbb{P}[E_2] \ge \frac{1}{e} \cdot (1 - e^{-1/2}) \ge \frac{0.393}{2.718} \ge 0.144 > 0$$
   Esta cota constante universal garantiza que en cada una de las $\log_2 n$ escalas de tamano de bola, la distancia al conjunto $S$ separa con exito a los puntos $u$ y $v$.
Q.E.D.

---

### Ejercicio 04: Cota de Dimension del Embedding de Bourgain
**Enunciado**:
El Teorema de Bourgain incrusta $n$ puntos en $\ell_2^k$.
Demuestre que tomando $c \log n$ repeticiones independientes de subconjuntos para cada una de las $\log_2 n$ escalas, la dimension total del espacio euclidiano es $k = \mathcal{O}(\log^2 n)$, y que la probabilidad de que **todos** los $\binom{n}{2}$ pares de puntos satisfagan la cota de distorsion $\mathcal{O}(\log n)$ es al menos $1 - 1/n$.

**Solucion Detallada**:
1. *Dimension Total*:
   Existen exactamente $L = \lfloor \log_2 n \rfloor$ niveles de escala jerarquica.
   Para cada nivel, se muestrean $m = c \ln n$ subconjuntos independientes.
   La dimension total del vector de distancias es:
   $$k = L \cdot m = \lfloor \log_2 n \rfloor \cdot (c \ln n) = \mathcal{O}(\log^2 n)$$
2. *Cota de Falla para un Par Fijo*:
   Por el Ejercicio 03, en una escala relevante fija, la probabilidad de que un subconjunto aleatorio separe a $u$ y $v$ es al menos $p_0 \ge 0.144$.
   La probabilidad de que ninguno de los $m$ subconjuntos de esa escala separe al par es:
   $$\mathbb{P}[\text{Falla en escala } j] \le (1 - p_0)^m = (1 - p_0)^{c \ln n} = e^{-c p_0 \ln n} = n^{-c p_0}$$
3. *Cota de Union sobre Todos los Pares*:
   Existen $\binom{n}{2} = \frac{n(n-1)}{2} < n^2$ pares distintos de vertices.
   Por la cota de union booleana:
   $$\mathbb{P}[\exists (u, v) \text{ que falla}] \le \sum_{u < v} \mathbb{P}[\text{Falla en } (u, v)] \le n^2 \cdot n^{-c p_0} = n^{2 - c p_0}$$
   Eligiendo la constante $c \ge \frac{3}{p_0} \approx 21$:
   $$\mathbb{P}[\text{Falla}] \le n^{2 - 3} = \frac{1}{n}$$
   Por lo tanto, con probabilidad al menos $1 - 1/n$, la distorsion de todos los pares queda simultaneamente acotada por $\mathcal{O}(\log n)$.
Q.E.D.

---

### Ejercicio 05: Propiedad de Desplazamiento Aleatorio en el Algoritmo FRT
**Enunciado**:
En el algoritmo FRT, el radio de los clusters en el nivel $i$ se define como $R_i = \beta \cdot 2^{i-1}$, donde $\beta \in [1, 2]$ se muestrea con densidad $p(x) = \frac{1}{x \ln 2}$.
Demuestre que bajo esta distribucion continua, la probabilidad de que un par de puntos a distancia $d(u, v)$ sea separado (*cut*) en un cluster de nivel $i$ dado que ambos pertenecen al mismo cluster de nivel $i+1$ es inversamente proporcional a $2^i$:
$$\mathbb{P}[(u, v) \text{ es separado en nivel } i] \le \frac{2 \ln 2 \cdot d(u, v)}{2^i}$$

**Solucion Detallada**:
1. *Condicion de Separacion por un Centro $w$*:
   Un vertice central $w$ en la permutacion $\pi$ separa al par $\{u, v\}$ si su bola de radio $R_i$ contiene a uno de los dos puntos pero no al otro:
   $$d(w, u) \le R_i < d(w, v) \quad \lor \quad d(w, v) \le R_i < d(w, u)$$
   Por la desigualdad triangular, $|d(w, u) - d(w, v)| \le d(u, v)$.
   Por lo tanto, para que $R_i$ caiga entre ambas distancias, el radio $R_i$ debe aterrizar en un intervalo de longitud a lo sumo $d(u, v)$.
2. *Integracion de la Densidad de Probabilidad*:
   Recordando que $R_i = \beta \cdot 2^{i-1}$ con $\beta \in [1, 2]$, la variable $R_i$ toma valores en el intervalo $[2^{i-1}, 2^i]$.
   La densidad de probabilidad de $R_i$ en este intervalo es:
   $$f(r) = \frac{1}{r \ln 2}$$
   Como $r \ge 2^{i-1}$, la densidad maxima satisface $f(r) \le \frac{1}{2^{i-1} \ln 2}$.
3. *Calculo de la Cota de Probabilidad*:
   La probabilidad de que $R_i$ caiga en el intervalo de longitud a lo sumo $d(u, v)$ es:
   $$\mathbb{P}[\text{Corte}] \le \int_{\text{intervalo}} f(r) dr \le \text{Longitud} \cdot \max f(r) \le d(u, v) \cdot \frac{1}{2^{i-1} \ln 2} = \frac{2 d(u, v)}{2^i \ln 2}$$
   Esta cota decae geometricamente con el nivel $2^i$, garantizando que los puntos cercanos tienen una probabilidad exponencialmente despreciable de ser cortados en niveles altos.
Q.E.D.

---

## Nivel 2: Analisis de Esperanza de FRT y Arboles HST

### Ejercicio 06: Demostracion de la Distorsion Esperada $\mathcal{O}(\log n)$ de FRT
**Enunciado**:
Utilizando el resultado del Ejercicio 05, demuestre el teorema central de Fakcharoenphol, Rao y Talwar (2004):
Para cualquier espacio metrico finito $(X, d)$ de $n$ puntos y cualquier par $u, v \in X$:
$$\mathbb{E}[d_T(u, v)] \le \mathcal{O}(\log n) \cdot d(u, v)$$

**Solucion Detallada**:
1. *Longitud de Aristas en el Arbol 2-HST*:
   Si el par $(u, v)$ se separa por primera vez en el nivel $i$ de la jerarquia de clusters, su ancestro comun mas bajo en el arbol $T$ se encuentra en el nivel $i$.
   Por la definicion de 2-HST, la distancia entre $u$ y $v$ en el arbol satisface:
   $$d_T(u, v) \le 2 \sum_{k=0}^i 2^k \le 4 \cdot 2^i = \mathcal{O}(2^i)$$
2. *Suma sobre Todos los Niveles y Centros*:
   Ordenemos todos los puntos de $X$ segun su distancia minima a $\{u, v\}$:
   $$w_1, w_2, \dots, w_n \quad \text{donde } d(w_1, \{u, v\}) \le d(w_2, \{u, v\}) \le \dots$$
   Para que el centro $w_k$ corte al par en el nivel $i$, debe ser el primer punto en la permutacion aleatoria $\pi$ que alcance a $u$ o a $v$.
   La probabilidad de que $w_k$ aparezca antes que todos los $k-1$ puntos mas cercanos en la permutacion es exactamente:
   $$\mathbb{P}[w_k \text{ es el primero}] \le \frac{1}{k}$$
3. *Calculo del Valor Esperado Total*:
   Sumando sobre todos los centros $w_k$ y todas las escalas $i$:
   $$\mathbb{E}[d_T(u, v)] \le \sum_{k=1}^n \frac{1}{k} \sum_{i} \mathcal{O}(2^i) \cdot \mathbb{P}[R_i \text{ separa } u, v \text{ via } w_k]$$
   Sustituyendo la cota del Ejercicio 05 donde el factor $2^i$ del denominador cancela exactamente el factor $2^i$ de la distancia del arbol:
   $$\mathbb{E}[d_T(u, v)] \le \mathcal{O}(d(u, v)) \sum_{k=1}^n \frac{1}{k} = \mathcal{O}(d(u, v)) \cdot H_n$$
   donde $H_n = \sum_{k=1}^n \frac{1}{k} = \ln n + \mathcal{O}(1)$ es el $n$-esimo numero armonico.
4. Concluimos formalmente:
   $$\mathbb{E}[d_T(u, v)] \le \mathcal{O}(\log n) \cdot d(u, v)$$
Q.E.D.

---

### Ejercicio 07: Reduccion del Problema $k$-Median en Grafos a Arboles HST
**Enunciado**:
El problema metrico $k$-Median busca seleccionar un conjunto de $k$ centros $C \subset V$ para minimizar $\sum_{v \in V} d(v, C)$. Este problema es NP-duro en grafos generales, pero resoluble en tiempo polinomial $\mathcal{O}(n k^2)$ en arboles mediante Programacion Dinamica.
Demuestre como el algoritmo FRT proporciona un algoritmo de aproximacion $\mathcal{O}(\log n)$ para $k$-Median en grafos generales.

**Solucion Detallada**:
1. *Muestreo del Arbol Dominante*:
   Se ejecuta el algoritmo FRT sobre el grafo $(V, d_G)$, obteniendo un arbol 2-HST $T$ con distribucion dominante:
   $$\forall u, v, \quad d_T(u, v) \ge d_G(u, v) \quad \land \quad \mathbb{E}[d_T(u, v)] \le \alpha \log n \cdot d_G(u, v)$$
2. *Optimizacion Exacta en el Arbol*:
   Se resuelve el problema $k$-Median en el arbol $T$ mediante Programacion Dinamica ascendente de Tamir (1996), hallando los centros optimos $C^*_T \subset V$:
   $$\text{cost}_T(C^*_T) = \min_{|C| = k} \sum_{v \in V} d_T(v, C)$$
3. *Garantia de Aproximacion*:
   Sea $C^*_G$ el conjunto de centros optimo real en el grafo $G$.
   $$\begin{aligned}
   \mathbb{E}[\text{cost}_G(C^*_T)] &= \mathbb{E}\left[ \sum_{v \in V} d_G(v, C^*_T) \right] \\
   &\le \mathbb{E}\left[ \sum_{v \in V} d_T(v, C^*_T) \right] \quad (\text{por dominancia } d_G \le d_T) \\
   &\le \mathbb{E}\left[ \sum_{v \in V} d_T(v, C^*_G) \right] \quad (\text{por optimalidad de } C^*_T \text{ en } T) \\
   &= \sum_{v \in V} \mathbb{E}[d_T(v, C^*_G)] \\
   &\le \mathcal{O}(\log n) \sum_{v \in V} d_G(v, C^*_G) = \mathcal{O}(\log n) \cdot \text{OPT}_G.
   \end{aligned}$$
Por lo tanto, la solucion calculada en el arbol garantiza una aproximacion $\mathcal{O}(\log n)$ en el grafo general en tiempo polinomial.
Q.E.D.

---

### Ejercicio 08: Distorsion de Inmersion de la Metrica del Cubo Hipercubico $\{0, 1\}^d$
**Enunciado**:
Considere el hipercubo de dimension $d$, $Q_d = \{0, 1\}^d$, dotado de la distancia de Hamming $d_H(x, y) = \|x - y\|_1$.
Demuestre que $Q_d$ se incrusta de manera **isometrica** (distorsion exactamente 1) en el espacio $\ell_1$, pero requiere distorsion $\sqrt{d}$ al incrustarse en $\ell_2$.

**Solucion Detallada**:
1. *Isometria en $\ell_1$*:
   La funcion identidad $f(x) = x \in \mathbb{R}^d$ asigna a cada vertice binario sus coordenadas directas.
   $$\| f(x) - f(y) \|_1 = \sum_{i=1}^d |x_i - y_i| = d_H(x, y)$$
   La distorsion en $\ell_1$ es exactamente:
   $$\text{dist}_{\ell_1}(Q_d) = 1$$
2. *Distorsion en $\ell_2$*:
   Calculemos la norma euclidiana:
   $$\| f(x) - f(y) \|_2 = \sqrt{\sum_{i=1}^d |x_i - y_i|^2} = \sqrt{\sum_{i=1}^d |x_i - y_i|} = \sqrt{d_H(x, y)}$$
   - Para dos vertices adyacentes a distancia $d_H = 1$: $\| f(x) - f(y) \|_2 = \sqrt{1} = 1$.
   - Para dos vertices antipodales a distancia $d_H = d$: $\| f(x) - f(y) \|_2 = \sqrt{d}$.
   El ratio de contraccion relativa entre el par antipodal y el par adyacente es:
   $$\text{Distorsion} = \frac{d / \sqrt{d}}{1 / 1} = \frac{d}{\sqrt{d}} = \sqrt{d}$$
   Como el numero total de vertices es $n = 2^d \implies d = \log_2 n$, la distorsion en $\ell_2$ es $\sqrt{\log n}$.
Q.E.D.

---

## Nivel 3: Dualidad Flujo-Corte Multiruta y Teorema de Leighton-Rao

### Ejercicio 09: Conexion entre Inmersion en $\ell_1$ y Cortes Multiruta
**Enunciado**:
El problema de Corte Multiruta (*Multicommodity Cut*) busca eliminar un conjunto de aristas de costo minimo para desconectar $k$ pares de demandas $(s_1, t_1), \dots, (s_k, t_k)$.
Demuestre que el dual de la relajacion fraccionaria de flujo multiruta equivale a encontrar una pseudometrica $d$ sobre $V$ que maximice $\sum_{i=1}^k \text{demanda}_i \cdot d(s_i, t_i)$ sujeta a $d(u, v) \le c(u, v)$, y que cualquier pseudometrica $\ell_1$ es una combinacion lineal no negativa de metricas de corte (*cut metrics*).

**Solucion Detallada**:
1. *Dual del Flujo Multiruta*:
   Por la dualidad fuerte de Programacion Lineal, el dual fraccionario asigna una longitud $\ell_e \ge 0$ a cada arista tal que la distancia de camino mas corto $d_\ell(u, v)$ satisface:
   $$\max \sum_{i=1}^k \text{demanda}_i \cdot d_\ell(s_i, t_i) \quad \text{sujeto a } \sum_{e \in E} c(e) \ell_e \le 1$$
2. *Descomposicion de Metricas $\ell_1$ en Cortes (Lema de Fréchet)*:
   Una metrica de corte asociada a una particion $S \subset V$ se define como:
   $$\delta_S(u, v) = \begin{cases} 1 & \text{si } (u \in S \land v \notin S) \lor (u \notin S \land v \in S) \\ 0 & \text{en otro caso} \end{cases}$$
   Cualquier embedding en la recta real $f : V \to \mathbb{R}$ induce la distancia $|f(u) - f(v)|$.
   Ordenando los vertices como $v_1 \le v_2 \le \dots \le v_n$ segun $f$, podemos escribir:
   $$|f(u) - f(v)| = \sum_{j=1}^{n-1} (f(v_{j+1}) - f(v_j)) \cdot \delta_{\{v_1, \dots, v_j\}}(u, v)$$
   Esta es una combinacion lineal conativa estricta con coeficientes no negativos $\lambda_j = f(v_{j+1}) - f(v_j) \ge 0$.
3. Como cualquier espacio $\ell_1^d$ es la suma directa de $d$ coordenadas unidimensionales, toda metrica $\ell_1$ es una combinacion lineal de metricas de corte elementales.
   Por lo tanto, la perdida de integralidad entre el flujo multiruta y el corte multiruta coincide exactamente con la distorsion de embedding en $\ell_1$, la cual por el Teorema de Bourgain es $\mathcal{O}(\log k)$.
Q.E.D.

---

### Ejercicio 10: Inmersion de Grafos Planares con Distorsion Constante en $\ell_1$
**Enunciado**:
Rao (1999) demostro que cualquier grafo planar puede ser inmerso en $\ell_1$ con distorsion $\mathcal{O}(\sqrt{\log n})$, y la conjetura de Gupta-Newman-Rabinovich-Sinclair (GNRS, 2004) postulo que las familias excluidas de menores admiten distorsion $\mathcal{O}(1)$.
Explique como el Teorema del Separador Planar de Lipton-Tarjan permite construir particiones probabilisticas con diametro $\mathcal{O}(1)$ que eluden la cota inferior $\Omega(\log n)$ de los grafos expansores.

**Solucion Detallada**:
1. *Ausencia de Expansores en Grafos Planares*:
   Por el Teorema de Lipton-Tarjan (1979), cualquier grafo planar de $n$ vertices admite un separador de tamano $\mathcal{O}(\sqrt{n})$ cuya remocion divide al grafo en componentes de tamano a lo sumo $2n/3$.
   En contraste, un grafo expansor de grado constante requiere separadores de tamano lineal $\Theta(n)$.
2. *Construccion de Particiones Metricas Planares (Klein-Plotkin-Rao, 1993)*:
   Debido a la existencia de separadores pequenos, es posible descomponer cualquier grafo planar en clusters de diametro acotado $\Delta$ cortando una fraccion de aristas de tamano a lo sumo $\mathcal{O}(1/\Delta)$ en lugar de $\mathcal{O}(\log n / \Delta)$.
3. Al encadenar estas particiones a lo largo de las escalas jerarquicas, la probabilidad de corte acumulada sobre un camino no acumula el factor $\log n$, alcanzando distorsiones sublogaritmicas $\mathcal{O}(\sqrt{\log n})$ e integrabilidad constante en subfamilias de treewidth acotado.
Q.E.D.

---

### Ejercicio 11: Dimension de Duplicacion (Doubling Dimension) y Embeddings de Gupta
**Enunciado**:
Un espacio metrico $(X, d)$ tiene **dimension de duplicacion** $\text{ddim}(X) \le k$ si cualquier bola de radio $R$ puede ser cubierta por a lo sumo $2^k$ bolas de radio $R/2$.
Demuestre que si un guardarropa posee dimension de duplicacion acotada por una constante $k = \mathcal{O}(1)$, el algoritmo de particion aleatoria alcanza una distorsion esperada de arboles de $\mathcal{O}(k \log k)$ en lugar de $\mathcal{O}(\log n)$, siendo independiente de la cantidad total de prendas $n$.

**Solucion Detallada**:
1. *Acotacion de Centros Competidores*:
   En la demostracion del algoritmo FRT (Ejercicio 06), el factor armónico $H_n = \sum_{j=1}^n \frac{1}{j} \approx \ln n$ surge de sumar la probabilidad de que cualquiera de los $n$ vertices del grafo corte al par $\{u, v\}$.
2. *Localidad por Duplicacion*:
   Si la dimension de duplicacion es $k$, el numero de centros a distancia entre $2^{i-1}$ y $2^i$ que estan suficientemente cerca para cortar a $\{u, v\}$ esta acotado geometricamente por la capacidad de empaquetamiento del espacio:
   $$N_{\text{centros competidores}} \le (2^k)^{\mathcal{O}(1)} = 2^{\mathcal{O}(k)}$$
3. *Suma de la Serie*:
   Al sumar unicamente sobre los centros locales que efectivamente pueden separar el par:
   $$\mathbb{E}[d_T(u, v)] \le d(u, v) \sum_{j=1}^{2^{\mathcal{O}(k)}} \frac{1}{j} = \mathcal{O}(k \log k) \cdot d(u, v)$$
   Como $k$ es una constante, la distorsion esperada es $\mathcal{O}(1)$ independiente de si el guardarropa contiene 100 prendas o 1,000,000 de prendas.
Q.E.D.

---

## Nivel 4: Algoritmos Métricos de Ruteo y Transporte Óptimo

### Ejercicio 12: Ruteo Oblivioso en Espacios Metricos via Arboles FRT
**Enunciado**:
Räcke (STOC 2008) demostro que cualquier red de comunicacion admite un esquema de ruteo oblivioso con congestion competitiva $\mathcal{O}(\log n)$ mediante descomposiciones jerarquicas de arboles.
Explique como simular una solicitud de transferencia de ropa entre dos categorias mediante el arbol 2-HST minimiza la congestion maxima de los estantes del armario.

**Solucion Detallada**:
1. *Definicion de Ruteo Oblivioso*:
   Un algoritmo de ruteo es oblivioso si el camino elegido para enrutar el flujo entre $s$ y $t$ depende unicamente de la identidad de $s$ y $t$, y no de las demandas concurrentes de los demas pares.
2. *Mecanica del Arbol de Räcke-FRT*:
   - Cada demanda unitaria entre $u$ y $v$ se enruta en el arbol $T$ ascendiendo desde la hoja $u$ hasta el ancestro comun mas bajo $\text{LCA}(u, v)$ y descendiendo hasta $v$.
   - Este camino en el arbol se proyecta de regreso sobre el grafo fisico mediante un sistema de pesos convexos sobre los cortes.
3. *Garantia de Congestion*:
   Por la cota de distorsion esperada de FRT $\mathcal{O}(\log n)$, ninguna arista fisica sufre una carga esperada superior a un factor $\mathcal{O}(\log n)$ respecto a la congestion del ruteo optimo global que conociera todas las demandas de antemano.
Q.E.D.

---

### Ejercicio 13: Distancia de Wasserstein (Earth Mover's Distance) en Arboles HST
**Enunciado**:
Dadas dos distribuciones de probabilidad de uso de ropa $P, Q \in \Delta(V)$, la distancia de transporte optimo de Wasserstein-1 es:
$$W_1(P, Q) = \min_{\gamma \in \Pi(P, Q)} \sum_{u, v \in V} \gamma(u, v) d_G(u, v)$$
Demuestre que si la metrica subyacente es un arbol enraizado ponderado $T$, la distancia de Wasserstein se calcula exactamente en tiempo lineal $\mathcal{O}(n)$ como:
$$W_1^T(P, Q) = \sum_{e \in E_T} w(e) \cdot |P(T_e) - Q(T_e)|$$
donde $T_e$ es el subarbol desconectado por la arista $e$.

**Solucion Detallada**:
1. *Conservacion de Masa en Arboles*:
   En un arbol, cada arista $e = (u, v)$ es un puente cuya eliminacion particiona los vertices en dos conjuntos disjuntos $T_e$ y $V \setminus T_e$.
   Para transportar la masa de probabilidad desde la distribucion $P$ hacia $Q$, la masa total contenida en el subarbol $T_e$ bajo $P$ es $P(T_e) = \sum_{x \in T_e} P(x)$.
   La masa requerida en ese mismo subarbol bajo $Q$ es $Q(T_e) = \sum_{x \in T_e} Q(x)$.
2. *Flujo Neto Obligatorio*:
   Dado que no existen caminos alternativos en un arbol, el flujo neto absoluto que **debe** cruzar la arista $e$ para equilibrar las masas es incondicionalmente:
   $$\text{Flujo}(e) = |P(T_e) - Q(T_e)|$$
3. *Costo Total de Transporte*:
   Multiplicando el flujo que cruza cada arista por su costo metrico unitario $w(e)$ y sumando sobre todas las aristas del arbol:
   $$W_1^T(P, Q) = \sum_{e \in E_T} w(e) |P(T_e) - Q(T_e)|$$
   Esta sumatoria se evalua en una sola pasada de post-orden en tiempo $\mathcal{O}(n)$, evitando por completo la resolucion de programas lineales costosos $\mathcal{O}(n^3)$.
Q.E.D.

---

## Nivel 5: Frontera 2026/2027: Embeddings Hiperbolicos y Geometria de Gromov

### Ejercicio 14: Espacios Gromov $\delta$-Hiperbolicos y Embeddings en el Disco de Poincaré
**Enunciado**:
Un espacio metrico es $\delta$-hiperbolico en el sentido de Gromov si para cualesquiera cuatro puntos $x, y, z, w$:
$$d(x, y) + d(z, w) \le \max(d(x, z) + d(y, w), \ d(x, w) + d(y, z)) + 2\delta$$
Demuestre que las redes complejas de indumentaria con estructura jerarquica en escala libre satisfacen $\delta = \mathcal{O}(1)$, y explique como el embedding en el plano hiperbolico continuo $\mathbb{H}^2$ (disco de Poincaré) reduce la distorsion de $\mathcal{O}(\log n)$ a $\mathcal{O}(1 + \epsilon)$.

**Solucion Detallada**:
1. *La Condicion de Cuatro Puntos de Gromov*:
   En un arbol metrico perfecto, para cualesquiera cuatro hojas, la suma de las distancias de los dos pares mayores es identica, satisfaciendo la condicion con $\delta = 0$.
   Un espacio $\delta$-hiperbolico es un espacio que se comporta globalmente como un arbol con una desviacion aditiva a lo sumo $\delta$.
2. *Expansion Exponencial del Espacio Hiperbolico*:
   El perimetro y el area de un circulo de radio $R$ en el plano hiperbolico de curvatura constante negativa $\kappa = -\zeta^2$ crecen exponencialmente:
   $$\text{Area}_{\mathbb{H}^2}(R) = 2\pi (\cosh(\zeta R) - 1) \approx \pi e^{\zeta R}$$
   En contraste, en el espacio euclidiano $\mathbb{R}^2$, el area crece cuadraticamente $\pi R^2$.
3. *Acomodamiento sin Distorsion de Arboles*:
   Como el numero de nodos en un arbol regular a profundidad $k$ crece exponencialmente como $(b-1)^k$, el espacio euclidiano sufre el fenomeno de hacinamiento dimensional (*crowding effect*), forzando una distorsion $\Omega(\log n)$.
   En el plano hiperbolico $\mathbb{H}^2$, la expansion geometrica continua coincide exactamente con la ramificacion combinatoria discreta del arbol, permitiendo inmersiones cuasi-isometricas con distorsion aditiva acotada por $\mathcal{O}(\delta \log(1/\epsilon))$, virtualmente $\mathcal{O}(1)$.
Q.E.D.

---

### Ejercicio 15: Algoritmo FRT Distribuido para Guardarropas Multi-Usuario
**Enunciado**:
Disene un protocolo distribuido donde $k$ usuarios del sistema `estilista` colaboran para construir un arbol 2-HST global sobre sus prendas compartidas sin centralizar la matriz de distancias completas en un unico servidor.
Demuestre que el intercambio de mensajes por nodo esta acotado por $\mathcal{O}(\text{polylog } n)$.

**Solucion Detallada**:
1. *Generacion Compartida de Semillas*:
   Los $k$ usuarios acuerdan una semilla pseudoaleatoria criptografica comun para derivar la permutacion aleatoria $\pi : V \to V$ y los desplazamientos de radio $\beta \in [1, 2]$.
2. *Fase de Consulta Local de Centros*:
   En cada nivel $i$ de la escala jerarquica (desde $\log \Delta$ hasta 0):
   - Cada nodo $u$ calcula localmente su distancia a los primeros $M = \mathcal{O}(\log n)$ centros de la permutacion $\pi$.
   - Los nodos intercambian mensajes unicamente a lo largo de las aristas del grafo de compatibilidad de radio $R_i = \beta \cdot 2^{i-1}$.
3. *Determinacion del Cluster*:
   Cada prenda $u$ identifica de forma autonoma su centro dominante $\text{cluster}_i(u)$ mediante un algoritmo de inundacion de radio acotado (*bounded flood-fill*).
   Como la probabilidad de que un nodo deba inspeccionar un centro a mas de $\mathcal{O}(\log n)$ saltos decae exponencialmente, el numero de mensajes transmitidos por cada nodo a lo largo de los $\mathcal{O}(\log \Delta)$ niveles es $\mathcal{O}(\log^2 n \cdot \log \Delta)$, permitiendo la ejecucion fluida en dispositivos moviles sin servidor central.
Q.E.D.

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: Teorema de Cota Inferior Incondicional Espectral de Linial-London-Rabinovich (LLR, 1995)
**Enunciado**:
Demuestre la cota inferior incondicional de Linial, London y Rabinovich (Combinatorica 1995):
Sea $G = (V, E)$ un grafo $d$-regular conexo de $n$ vertices con expansion espectral $\lambda_2(L) \ge \gamma > 0$ y cintura (*girth*) $g(G) \ge c \log_d n$.
Demuestre que **cualquier** inmersion de $(V, d_G)$ en el espacio euclidiano de Hilbert $\ell_2$ sufre una distorsion incondicional de al menos:
$$\text{dist}(f) \ge \Omega(\log n)$$
Demuestre que la misma cota inferior se extiende a inmersiones en $\ell_1$ por la dualidad de métricas de corte.

**Solucion Detallada**:
1. *Formulacion de la Distorsion Bi-Lipschitz Normalizada*:
   Sea $f : V \to \ell_2$ una inmersion. Sin perdida de generalidad, escalemos $f$ de modo que ninguna arista sea expandida:
   $$\| f(u) - f(v) \|_2 \le d_G(u, v) = 1 \quad \forall (u, v) \in E$$
   La distorsion de $f$ esta dada por el inverso de la contraccion minima:
   $$\text{dist}(f) \ge \frac{d_G(x, y)}{\| f(x) - f(y) \|_2} \quad \forall x \neq y$$
2. *Cota Superior de la Energia de Dirichlet*:
   La energia de Dirichlet de la funcion $f$ sobre las aristas del grafo satisface:
   $$\mathcal{E}(f) = \sum_{(u, v) \in E} \| f(u) - f(v) \|_2^2 \le \sum_{(u, v) \in E} 1^2 = |E| = \frac{d n}{2}$$
3. *Cota Inferior mediante la Desigualdad de Poincaré*:
   Por la caracterizacion variacional del segundo autovalor del Laplaciano normalizado $\lambda_2 \ge \gamma$:
   $$\sum_{(u, v) \in E} \| f(u) - f(v) \|_2^2 \ge \frac{\lambda_2}{n} \sum_{u, v \in V} \| f(u) - f(v) \|_2^2$$
   Sustituyendo la cota de Dirichlet:
   $$\sum_{u, v \in V} \| f(u) - f(v) \|_2^2 \le \frac{n}{\lambda_2} \left(\frac{d n}{2}\right) = \mathcal{O}(n^2)$$
   Dividiendo por $\binom{n}{2} \approx n^2/2$, la distancia euclidiana cuadratica promedio entre dos pares arbitrarios satisface:
   $$\mathbb{E}_{u, v} [ \| f(u) - f(v) \|_2^2 ] \le \mathcal{O}(1)$$
4. *Distancia Geodesica Promedio en Expansores*:
   En un grafo $d$-regular con cintura $g(G) \ge c \log_d n$, la cantidad de vertices a distancia menor a $\frac{c}{2} \log_d n$ es a lo sumo $\sum_{i=1}^{\frac{c}{2} \log n} d(d-1)^{i-1} \le d^{\frac{c}{2} \log n} = \sqrt{n} \ll n$.
   Por lo tanto, una fraccion de al menos $1 - \frac{1}{\sqrt{n}} \ge 99\%$ de todos los pares de vertices estan a distancia geodesica:
   $$d_G(u, v) \ge \Omega(\log n)$$
5. *Deduccion de la Distorsion*:
   Si la distancia geodesica promedio es $\Omega(\log n)$, pero la distancia euclidiana promedio en el embedding esta acotada por $\mathcal{O}(1)$, por la desigualdad de Jensen existe al menos un par de vertices $(x, y)$ donde:
   $$\| f(x) - f(y) \|_2 \le \mathcal{O}(1) \quad \text{mientras que } d_G(x, y) = \Omega(\log n)$$
   Por lo tanto:
   $$\text{dist}(f) \ge \frac{d_G(x, y)}{\| f(x) - f(y) \|_2} = \frac{\Omega(\log n)}{\mathcal{O}(1)} = \Omega(\log n)$$
   Por el Teorema de Bourgain-Milman de dualidad de tipos de Banach, cualquier metrica $\ell_1$ proyectable sobre expansores hereda exactamente la misma cota inferior espectral, demostrando que la cota de Bourgain es una barrera estructural infranqueable.
Q.E.D.

---

### Ejercicio 17: La Conjetura GNRS y la Imposibilidad de Desaleatorizacion de Arboles
**Enunciado**:
La Conjetura de Gupta-Newman-Rabinovich-Sinclair (GNRS, 2004) y los resultados de Charikar et al. abordan la barrera de desaleatorizacion de metricas de arboles:
1. Demuestre que **ningun arbol determinista individual $T$** puede aproximar metricamente al grafo ciclo $C_n$ con distorsion sublineal: demuestre que para cualquier arbol generador dominante $T \subseteq C_n$, existe al menos un par de vertices con distorsion:
   $$\text{dist}_T(u, v) = \Omega(n)$$
2. Explique por que la aleatorizacion en el algoritmo FRT es una barrera epistemologica necesaria: por que la superposicion probabilistica $\mathbb{E}_{T \sim \mathcal{D}}[d_T]$ logra distorsion $\mathcal{O}(\log n)$ mientras que el mejor arbol determinista colapsa a $\Omega(n)$.

**Solucion Detallada**:
1. *Cota Inferior para Arboles Deterministas en el Ciclo $C_n$*:
   Sea $C_n$ el ciclo simple de $n$ vertices con aristas $\{(1, 2), (2, 3), \dots, (n-1, n), (n, 1)\}$.
   Cualquier arbol generador $T$ de $C_n$ se obtiene eliminando exactamente una arista del ciclo.
   Sin perdida de generalidad, sea $e = (n, 1)$ la arista eliminada:
   $$T = C_n \setminus \{(n, 1)\}$$
   - En el grafo original $C_n$, la distancia entre $n$ y 1 es $d_{C_n}(n, 1) = 1$.
   - En el arbol $T$, la conexion directa ha sido destruida. El unico camino restante entre $n$ y 1 recorre todas las demas $n-1$ aristas:
     $$d_T(n, 1) = d_T(1, 2) + d_T(2, 3) + \dots + d_T(n-1, n) = n - 1$$
   - La distorsion en el peor caso de este arbol determinista es:
     $$\text{dist}(T) = \frac{d_T(n, 1)}{d_{C_n}(n, 1)} = \frac{n - 1}{1} = n - 1 = \Omega(n)$$
   Si se permite anadir vertices Steiner externos en un arbol no generador, Rabinovich y Raz (1998) probaron que la distorsion sigue acotada inferiormente por $\Omega(n)$.
2. *El Papel Epistemologico de la Aleatorizacion*:
   - Un arbol determinista individual debe tomar una decision rigida: debe "romper" un conjunto de aristas criticas, lo que inflige un estiramiento catastrofico $\Theta(n)$ sobre los pares adyacentes a la rotura.
   - En la distribucion probabilistica de FRT, la arista rota no es fija: se desplaza aleatoriamente segun la permutacion $\pi$ y el desfase continuo $\beta$.
   - Para cualquier par fijado $(u, v)$, la probabilidad de que la arista rota caiga exactamente entre ellos es diminuta ($\approx 1/n$).
   - Al promediar en la esperanza matematica:
     $$\mathbb{E}[d_T(n, 1)] = \left(1 - \frac{1}{n}\right) \cdot 1 + \left(\frac{1}{n}\right) \cdot (n - 1) = 1 - \frac{1}{n} + 1 - \frac{1}{n} \approx 2 = \mathcal{O}(1)$$
   La aleatorizacion disuelve la singularidad topologica del ciclo a traves del ensamble probabilistico, demostrando que la complejidad de aproximacion en espacios metricos es intrínsecamente no desaleatorizable a nivel de un unico objeto discreto estatico.
Q.E.D.
