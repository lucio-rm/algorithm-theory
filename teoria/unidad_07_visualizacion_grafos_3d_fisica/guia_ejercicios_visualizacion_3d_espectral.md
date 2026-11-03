# Guia de Ejercicios: Unidad 07 - Visualizacion 3D de Grafos, Modelos de Fuerzas y Geometria Espectral

## Distribucion de Dificultad
- **Nivel 0**: 1 Ejercicio
- **Nivel 1**: 1 Ejercicio
- **Nivel 2**: 2 Ejercicios
- **Nivel 3**: 5 Ejercicios
- **Nivel 4**: 3 Ejercicios
- **Nivel 5**: 3 Ejercicios
- **Total**: 15 Ejercicios

---

### Ejercicio 1 (Nivel 0: Calentamiento y Calculo Espectral Manual de $C_4$)
**Contexto**: Considera el grafo ciclo no dirigido de 4 vertices $C_4$ con aristas $E = \{(1, 2), (2, 3), (3, 4), (4, 1)\}$.

**Enunciado**:
Escribe la matriz Laplaciana $L = D - A$ de dimension $4 \times 4$. Calcula analiticamente sus 4 autovalores ordenados $\lambda_1 \le \lambda_2 \le \lambda_3 \le \lambda_4$ y sus autovectores ortonormales correspondientes. Determina la disposicion de coordenadas en $\mathbb{R}^3$ que genera el metodo de proyeccion de Hall.

**Pista para tu cuadernillo**:
Observa la estructura circulante de la matriz Laplaciana de un ciclo. Los autovectores corresponden a senos y cosenos discretos (Transformada Discreta de Fourier).

**Resolucion y Demostracion formal paso a paso**:
1. Cada vertice tiene grado 2, luego $D = 2 I_4$.
   La matriz de adyacencia y la matriz Laplaciana son:
   $$A = \begin{bmatrix}
   0 & 1 & 0 & 1 \\
   1 & 0 & 1 & 0 \\
   0 & 1 & 0 & 1 \\
   1 & 0 & 1 & 0
   \end{bmatrix}, \quad
   L = D - A = \begin{bmatrix}
   2 & -1 & 0 & -1 \\
   -1 & 2 & -1 & 0 \\
   0 & -1 & 2 & -1 \\
   -1 & 0 & -1 & 2
   \end{bmatrix}$$
2. Calculo de autovalores resolviendo $\det(L - \lambda I) = 0$:
   Al ser una matriz circulante, los autovalores estan dados por:
   $$\lambda_k = 2 - 2 \cos\left( \frac{2 \pi k}{4} \right) = 2 - 2 \cos\left( \frac{\pi k}{2} \right), \quad k \in \{0, 1, 2, 3\}$$
   - Para $k = 0$: $\lambda_1 = 2 - 2(1) = 0$.
     Autovector trivial normalizado: $v_1 = \frac{1}{2} [1, 1, 1, 1]^T$.
   - Para $k = 1$: $\lambda_2 = 2 - 2(0) = 2$.
     Autovector normalizado: $v_2 = \frac{1}{\sqrt{2}} [1, 0, -1, 0]^T$.
   - Para $k = 3$: $\lambda_3 = 2 - 2(0) = 2$.
     Autovector normalizado: $v_3 = \frac{1}{\sqrt{2}} [0, 1, 0, -1]^T$.
   - Para $k = 2$: $\lambda_4 = 2 - 2(-1) = 4$.
     Autovector normalizado: $v_4 = \frac{1}{2} [1, -1, 1, -1]^T$.
3. Autovalores ordenados:
   $$\lambda_1 = 0 \le \lambda_2 = 2 \le \lambda_3 = 2 \le \lambda_4 = 4$$
4. Coordenadas de Hall en $\mathbb{R}^3$:
   Se seleccionan los 3 autovectores no triviales: $x = v_2, y = v_3, z = v_4$.
   Las posiciones de los 4 vertices en $\mathbb{R}^3$ son:
   - Vertice 1: $(x_1, y_1, z_1) = (1/\sqrt{2}, 0, 1/2) \approx (0.707, 0, 0.5)$.
   - Vertice 2: $(x_2, y_2, z_2) = (0, 1/\sqrt{2}, -1/2) \approx (0, 0.707, -0.5)$.
   - Vertice 3: $(x_3, y_3, z_3) = (-1/\sqrt{2}, 0, 1/2) \approx (-0.707, 0, 0.5)$.
   - Vertice 4: $(x_4, y_4, z_4) = (0, -1/\sqrt{2}, -1/2) \approx (0, -0.707, -0.5)$.
   Observa que en el plano $XY$, los vertices forman un cuadrado perfecto de radio $1/\sqrt{2}$, y en el eje $Z$ oscilan alternadamente entre $+0.5$ y $-0.5$, maximizando la separacion bipartita.

---

### Ejercicio 2 (Nivel 1: Modelado Formal de la Red de Flujo 3D del Estilista)
**Contexto**: Se desea modelar visualmente la red espaciotemporal de indumentaria como un sistema dinámico físico en $\mathbb{R}^3$.
Se tienen $N_P$ prendas, $N_D$ días y $N_O$ observadores.

**Enunciado**:
Define formalmente:
1. El espacio de coordenadas tridimensional acotado en una caja $\mathcal{B} = [-W, W] \times [-H, H] \times [-L, L]$.
2. La función de energía potencial total del sistema $U(P)$ que combina la repulsión nodal, la atracción elástica por aristas de flujo, y la restricción de anclaje de planos $Z$ por categorías.

**Pista para tu cuadernillo**:
Separa las fuerzas en el plano horizontal $XY$ de las fuerzas restauradoras hacia los planos z-estratificados correspondientes a cada capa.

**Resolucion y Demostracion formal paso a paso**:
1. Espacio de configuracion:
   Cada nodo $i \in V$ tiene una posicion $p_i = (x_i, y_i, z_i) \in \mathcal{B} \subset \mathbb{R}^3$.
2. Estratificacion vertical de planos Z:
   Se definen planos de anclaje nominales:
   - Capa Observadores: $Z_{\text{obs}} = +L/2$.
   - Capa Prendas en Closet: $Z_{\text{prendas}} = 0$.
   - Capa Lavadero / Desinfeccion: $Z_{\text{lav}} = -L/2$.
3. Potencial elastico de anclaje vertical:
   Para cada nodo $i \in V$, sea $z_i^*$ la cota vertical correspondiente a su tipo.
   $$U_{\text{anclaje}}(P) = \frac{1}{2} K_z \sum_{i \in V} (z_i - z_i^*)^2$$
4. Potencial repulsivo de Coulomb en $\mathbb{R}^3$:
   $$U_{\text{rep}}(P) = \sum_{i < j} \frac{k_r^2}{\|p_i - p_j\|_2 + \epsilon}$$
5. Potencial atractivo elastico por aristas:
   Para cada arco $(i, j) \in E$ con peso de flujo $w_{ij} \ge 0$:
   $$U_{\text{attr}}(P) = \frac{1}{2} \sum_{(i, j) \in E} \frac{w_{ij}}{k_a} \|p_i - p_j\|_2^2$$
6. Potencial total del sistema:
   $$U_{\text{total}}(P) = U_{\text{rep}}(P) + U_{\text{attr}}(P) + U_{\text{anclaje}}(P)$$
   El gradiente negativo $\mathbf{F}_i = -\nabla_{p_i} U_{\text{total}}$ determina el campo vectorial de fuerzas mecánicas que impulsa la simulacion interactiva hacia el equilibrio de mínima tensión.

---

### Ejercicio 3 (Nivel 2: Propiedades Fundamentales del Laplaciano y Conectividad)
**Contexto**: Sea $L = D - A$ la matriz Laplaciana de un grafo no dirigido $G = (V, E)$ ponderado con pesos $w_{ij} \ge 0$.

**Enunciado**:
Demuestra formalmente:
1. Que el vector constante $\mathbf{1} = [1, 1, \dots, 1]^T$ pertenece al kernel de $L$ ($L \mathbf{1} = \mathbf{0}$) con autovalor $\lambda_1 = 0$.
2. Que $L$ es semidefinida positiva ($L \succeq 0$).
3. Que la multiplicidad algebraica y geometrica de $\lambda = 0$ es exactamente igual al numero de componentes conexas de $G$.

**Pista para tu cuadernillo**:
Expresa la forma cuadratica $x^T L x$ como una suma de terminos al cuadrado sobre las aristas del grafo.

**Resolucion y Demostracion formal paso a paso**:
1. Para cada fila $i$ de la matriz Laplaciana:
   $$(L \mathbf{1})_i = \sum_{j=1}^n L_{ij} \cdot 1 = D_{ii} - \sum_{j \neq i} A_{ij} = \deg(v_i) - \deg(v_i) = 0$$
   Como se cumple para toda fila $i$, $L \mathbf{1} = \mathbf{0}$. Esto demuestra que $\lambda_1 = 0$ es un autovalor de $L$ con autovector asociado $\mathbf{1}$.
2. Desarrollando la forma cuadratica para cualquier vector $x \in \mathbb{R}^n$:
   $$x^T L x = x^T D x - x^T A x = \sum_{i=1}^n D_{ii} x_i^2 - \sum_{i=1}^n \sum_{j=1}^n A_{ij} x_i x_j$$
   Como $D_{ii} = \sum_{j=1}^n w_{ij}$ y $A_{ij} = w_{ij} = w_{ji}$:
   $$x^T L x = \sum_{i < j} w_{ij} x_i^2 + \sum_{i < j} w_{ij} x_j^2 - 2 \sum_{i < j} w_{ij} x_i x_j = \sum_{(i, j) \in E} w_{ij} (x_i - x_j)^2$$
   Dado que $w_{ij} \ge 0$ y $(x_i - x_j)^2 \ge 0$, cada termino de la suma es no negativo.
   Por tanto, $x^T L x \ge 0$ para todo $x \in \mathbb{R}^n$, lo que prueba que $L \succeq 0$.
3. Condicion para que $x^T L x = 0$:
   $$x^T L x = 0 \iff \sum_{(i, j) \in E} w_{ij} (x_i - x_j)^2 = 0 \iff x_i = x_j \quad \forall (i, j) \in E \text{ con } w_{ij} > 0$$
   Esto implica que $x$ debe ser constante en cada componente conexa de $G$.
   Si $G$ tiene $k$ componentes conexas $C_1, C_2, \dots, C_k$, el espacio nulo de $L$ esta generado exactamente por las funciones indicatrices disjuntas $\{\mathbf{1}_{C_1}, \mathbf{1}_{C_2}, \dots, \mathbf{1}_{C_k}\}$.
   Por tanto, la dimension del kernel de $L$ (multiplicidad del autovalor 0) es exactamente $k$, concluyendo la demostracion.

---

### Ejercicio 4 (Nivel 2: Cota de Desplazamiento y Convergencia de Fruchterman-Reingold)
**Contexto**: El algoritmo de Fruchterman-Reingold actualiza posiciones segun:
$$\Delta p_i(t) = \min(\|F_i(t)\|, T(t)) \cdot \frac{F_i(t)}{\|F_i(t)\|}$$
con enfriamiento lineal: $T(t) = T_0 \left( 1 - \frac{t}{K} \right)$ para $t = 0, 1, \dots, K$.

**Enunciado**:
Demuestra que la distancia euclidea total que puede recorrer cualquier nodo a lo largo de las $K$ iteraciones esta uniformemente acotada por una constante dependiente unicamente de $T_0$ y $K$, y calcula explicitamente dicha cota.

**Pista para tu cuadernillo**:
Aplica la desigualdad triangular a la suma de desplazamientos vectoriales $\|\sum_{t=0}^K \Delta p_i(t)\|$ y suma la progresion aritmetica de temperaturas.

**Resolucion y Demostracion formal paso a paso**:
1. El desplazamiento instantaneo en el paso $t$ satisface:
   $$\|\Delta p_i(t)\|_2 = \left\| \min(\|F_i(t)\|, T(t)) \cdot \frac{F_i(t)}{\|F_i(t)\|} \right\|_2 = \min(\|F_i(t)\|, T(t)) \le T(t)$$
2. La distancia euclidea neta entre la posicion final $p_i(K)$ y la inicial $p_i(0)$ se acota por la desigualdad triangular:
   $$\|p_i(K) - p_i(0)\|_2 = \left\| \sum_{t=0}^{K-1} \Delta p_i(t) \right\|_2 \le \sum_{t=0}^{K-1} \|\Delta p_i(t)\|_2 \le \sum_{t=0}^{K-1} T(t)$$
3. Sustituyendo el esquema de temperatura lineal:
   $$\sum_{t=0}^{K-1} T(t) = \sum_{t=0}^{K-1} T_0 \left( 1 - \frac{t}{K} \right) = T_0 \left( K - \frac{1}{K} \sum_{t=0}^{K-1} t \right)$$
4. La suma de los primeros $K-1$ enteros es:
   $$\sum_{t=0}^{K-1} t = \frac{(K-1)K}{2}$$
5. Reemplazando en la ecuacion:
   $$\sum_{t=0}^{K-1} T(t) = T_0 \left( K - \frac{(K-1)K}{2K} \right) = T_0 \left( K - \frac{K-1}{2} \right) = T_0 \left( \frac{K + 1}{2} \right)$$
6. Por consiguiente:
   $$\|p_i(K) - p_i(0)\|_2 \le \frac{T_0 (K + 1)}{2}$$
   Esto certifica que ningun nodo puede divergir hacia el infinito durante la ejecucion y que la perturbacion decae asintoticamente a cero en el paso $K$.

---

### Ejercicio 5 (Nivel 3: Complejidad Asintotica del Octree de Barnes-Hut en $\mathbb{R}^3$)
**Contexto**: Se tienen $N$ particulas confinadas en una caja cubica de lado $D$, con distancia minima mutua entre particulas separadas por al menos $\delta > 0$.

**Enunciado**:
Demuestra que:
1. La profundidad maxima del Octree tridimensional esta acotada por $\mathcal{O}(\log(D / \delta))$.
2. Bajo distribucion cuasi-uniforme de particulas, el tiempo para evaluar las fuerzas sobre las $N$ particulas mediante el algoritmo de Barnes-Hut es estrictamente $\mathcal{O}(N \log N)$.

**Pista para tu cuadernillo**:
Observa que en cada nivel de profundidad del Octree, la longitud del lado de un octante se divide exactamente por 2: $s_k = D / 2^k$.

**Resolucion y Demostracion formal paso a paso**:
1. Cota de profundidad maxima $H_{\max}$:
   En el nivel $k$ de la jerarquia, cada celda cubica tiene un lado de longitud $s_k = \frac{D}{2^k}$.
   El proceso de subdivision celular se detiene cuando una celda contiene a lo sumo 1 particula.
   Si dos particulas distan entre si al menos $\delta$, quedaran separadas en celdas distintas una vez que el diametro de la celda sea menor que $\delta$:
   $$\text{Diametro}(k) = \sqrt{3} s_k = \sqrt{3} \frac{D}{2^k} < \delta \iff 2^k > \frac{\sqrt{3} D}{\delta}$$
   Tomando logaritmo en base 2:
   $$H_{\max} = k \le \left\lceil \log_2\left( \frac{\sqrt{3} D}{\delta} \right) \right\rceil = \mathcal{O}\left( \log\left( \frac{D}{\delta} \right) \right)$$
2. Costo de construccion del Octree:
   Insertar una particula requiere descender por el arbol hasta una celda hoja disponible. Como la altura es $\mathcal{O}(\log N)$ bajo distribucion balanceada, insertar las $N$ particulas insume tiempo:
   $$T_{\text{build}} = \sum_{i=1}^N \mathcal{O}(\log i) = \mathcal{O}(N \log N)$$
3. Costo del calculo de fuerzas por particula:
   Al evaluar el Criterio de Apertura Angular $\theta = s/d < \theta_{\text{umbral}}$, en cada nivel del arbol, una particula inspecciona unicamente las celdas adyacentes inmediatas (que violan el criterio y deben ser subdivididas) y un numero constante acotado de celdas lejanas (que satisfacen el criterio y se computan como centroides unificados).
   El numero de interacciones por nivel esta acotado por una constante geometrica $C(\theta) \le \mathcal{O}(1/\theta^3)$.
   Al haber $\mathcal{O}(\log N)$ niveles, el tiempo por particula es $\mathcal{O}(\log N)$.
4. Complejidad total:
   Multiplicando por las $N$ particulas del sistema:
   $$T_{\text{total}} = N \times \mathcal{O}(\log N) = \mathcal{O}(N \log N)$$
   lo que reduce dramaticamente el costo frente al enfoque ingenuo $\mathcal{O}(N^2)$.

---

### Ejercicio 6 (Nivel 3: Curvatura y Despeje Visual de Curvas de Bezier Cuadraticas)
**Contexto**: Un arco de flujo entre los nodos $p_0$ y $p_2$ en $\mathbb{R}^3$ se renderiza mediante la curva de Bezier cuadratica:
$$B(t) = (1 - t)^2 p_0 + 2(1 - t)t p_1 + t^2 p_2, \quad t \in [0, 1]$$
donde $p_1 = \frac{p_0 + p_2}{2} + h \hat{n}$ es el punto de control elevado con altura $h > 0$ en la direccion normal unitaria $\hat{n}$.

**Enunciado**:
Calcula la expresion analitica del radio de curvatura maximo de la trayectoria y determina la distancia euclidea de maximo alejamiento respecto al segmento lineal directo $\overline{p_0 p_2}$.

**Pista para tu cuadernillo**:
Calcula $B(1/2)$ y evalua el vector diferencia respecto al punto medio del segmento directo.

**Resolucion y Demostracion formal paso a paso**:
1. Ecuacion del segmento de linea recta directo:
   $$S(t) = (1 - t) p_0 + t p_2, \quad t \in [0, 1]$$
2. Restando la curva de Bezier del segmento recto:
   $$D(t) = B(t) - S(t) = \Big( (1 - t)^2 p_0 + 2(1 - t)t p_1 + t^2 p_2 \Big) - \Big( (1 - t) p_0 + t p_2 \Big)$$
   Utilizando la identidad $(1 - t) = (1 - t)^2 + t(1 - t)$ y $t = t^2 + t(1 - t)$:
   $$D(t) = 2(1 - t)t p_1 - t(1 - t) p_0 - t(1 - t) p_2 = t(1 - t) [ 2 p_1 - p_0 - p_2 ]$$
3. Sustituyendo la definicion del punto de control $p_1 = \frac{p_0 + p_2}{2} + h \hat{n}$:
   $$2 p_1 - p_0 - p_2 = 2 \left( \frac{p_0 + p_2}{2} + h \hat{n} \right) - (p_0 + p_2) = 2 h \hat{n}$$
4. Reemplazando en $D(t)$:
   $$D(t) = 2 t (1 - t) h \hat{n}$$
5. Buscando el maximo alejamiento para $t \in [0, 1]$:
   La funcion escalar $f(t) = t(1 - t)$ es cuadratica, alcanzando su maximo en $t = 1/2$:
   $$f(1/2) = \frac{1}{2} \left( 1 - \frac{1}{2} \right) = \frac{1}{4}$$
   Sustituyendo $t = 1/2$:
   $$D(1/2) = 2 \left( \frac{1}{4} \right) h \hat{n} = \frac{h}{2} \hat{n}$$
6. La distancia de despeje maximo es exactamente:
   $$\|D(1/2)\|_2 = \frac{h}{2}$$
   Esto demuestra que la curva de Bezier se eleva suavemente en la direccion normal alcanzando la mitad de la altura del punto de control en su punto medio, garantizando un arco simetrico y libre de colisiones visuales.

---

### Ejercicio 7 (Nivel 3: Analisis de Estabilidad Simplectica: Verlet vs Euler Explicito)
**Contexto**: Se simula el movimiento tridimensional de nodos bajo fuerzas de resorte armónico $\ddot{x} = -\omega^2 x$.

**Enunciado**:
Demuestra que el integrador de Euler explicito es incondicionalmente inestable (la energia diverge exponencialmente), mientras que el integrador de Verlet es simpléctico y conserva la energia acotada en un entorno de orden $\mathcal{O}(\Delta t^2)$.

**Pista para tu cuadernillo**:
Escribe las ecuaciones de recurrencia en forma matricial y calcula el determinante de la matriz de transicion de fase.

**Resolucion y Demostracion formal paso a paso**:
1. Oscilador armonico en espacio de fase: $\dot{x} = v$, $\dot{v} = -\omega^2 x$.
2. Metodo de Euler explicito con paso $\Delta t$:
   $$\begin{bmatrix} x_{n+1} \\ v_{n+1} \end{bmatrix} = \begin{bmatrix} 1 & \Delta t \\ -\omega^2 \Delta t & 1 \end{bmatrix} \begin{bmatrix} x_n \\ v_n \end{bmatrix} =: M_{\text{Euler}} \begin{bmatrix} x_n \\ v_n \end{bmatrix}$$
   Calculo del determinante de la matriz de transicion:
   $$\det(M_{\text{Euler}}) = 1 \cdot 1 - (\Delta t)(-\omega^2 \Delta t) = 1 + \omega^2 \Delta t^2 > 1, \quad \forall \Delta t > 0$$
   Al ser el determinante estrictamente mayor a 1, los autovalores de $M_{\text{Euler}}$ satisfacen $|\lambda| > 1$.
   En consecuencia, el radio espectral excede 1, y la energia del sistema se amplifica artificialmente en cada iteracion ($\lim_{n \to \infty} E_n = \infty$), demostrando que Euler explicito diverge incondicionalmente.
3. Metodo de Verlet (Störmer-Verlet):
   Expandiendo $x(t + \Delta t)$ y $x(t - \Delta t)$ por series de Taylor de orden 3:
   $$x_{n+1} = x_n + v_n \Delta t + \frac{1}{2} a_n \Delta t^2 + \frac{1}{6} \dddot{x} \Delta t^3 + \mathcal{O}(\Delta t^4)$$
   $$x_{n-1} = x_n - v_n \Delta t + \frac{1}{2} a_n \Delta t^2 - \frac{1}{6} \dddot{x} \Delta t^3 + \mathcal{O}(\Delta t^4)$$
   Sumando ambas ecuaciones:
   $$x_{n+1} + x_{n-1} = 2 x_n + a_n \Delta t^2 + \mathcal{O}(\Delta t^4)$$
   $$x_{n+1} = 2 x_n - x_{n-1} + a_n \Delta t^2$$
4. Observa que los terminos de orden impar ($v_n \Delta t$ y $\dddot{x} \Delta t^3$) se cancelan exactamente por simetria temporal reversible (time-reversibility).
   El error local de truncamiento es de orden $\mathcal{O}(\Delta t^4)$.
5. La transformacion de fase inducida por Verlet preserva el area de fase (es decir, $\det(M_{\text{Verlet}}) = 1$ exactamente).
   Al ser un integrador simplectico, la energia simulada oscila periodicamente alrededor del valor real exacto sin experimentar acumulacion secular de deriva, garantizando que el visualizador 3D se mantenga perfectamente estable sin oscilaciones infinitas.

---

### Ejercicio 8 (Nivel 3: Algoritmo ForceAtlas2 y Equilibrio con Atraccion LinLog)
**Contexto**: El algoritmo ForceAtlas2 (Jacomy et al. 2014) modifica las fuerzas para prevenir la repulsion excesiva de hubs altamente conectados, definiendo la atraccion como $F_{\text{attr}}(u, v) = \log(1 + d(u, v)) \cdot \hat{r}$.

**Enunciado**:
Demuestra formalmente que el modelo LinLog de ForceAtlas2 agrupa las comunidades densas con una separacion espacial estrictamente superior a la del modelo de resortes estandar de Eades.

**Pista para tu cuadernillo**:
Calcula la razon entre la derivada de la fuerza de atraccion respecto a la distancia en ambos modelos.

**Resolucion y Demostracion formal paso a paso**:
1. En el modelo clasico de Eades, la atraccion escala cuadraticamente o linealmente con la distancia:
   $$F_{\text{Eades}}(d) = C \cdot d \implies \frac{d F_{\text{Eades}}}{d d} = C = \text{constante}$$
   Para nodos lejanos, la fuerza atractiva crece indefinidamente, atrayendo fuertemente a vertices perifericos hacia el centroide de la masa.
2. En el modelo LinLog de ForceAtlas2, la atraccion escala logaritmicamente:
   $$F_{\text{LinLog}}(d) = C \cdot \log(1 + d) \implies \frac{d F_{\text{LinLog}}}{d d} = \frac{C}{1 + d}$$
   Para distancias grandes ($d \gg 1$), la tasa marginal de incremento de atraccion decae hacia cero como $\mathcal{O}(1/d)$.
3. Consideremos dos subgrafos densos (cliques de tamaño $K$) unidos unicamente por un pequeno cuello de botella de aristas de puente.
   Bajo Eades, las aristas de puente ejercen una tension atractiva lineal masiva que fuerza a ambos clusters a colapsar superponiendose en el espacio.
4. Bajo ForceAtlas2 LinLog, la atraccion inter-comunidad esta subyugada por la cota logaritmica suave, mientras que la repulsion interna entre todos los pares $K(K-1)/2$ dentro de cada cluster expande el volumen local.
5. El punto de equilibrio estatico satisface:
   $$\sum_{v \in C_1} F_{\text{rep}} \gg F_{\text{attr}}^{\text{puente}}$$
   provocando una clara separacion metrica tridimensional de las comunidades disjuntas, lo cual valida formalmente la superioridad de ForceAtlas2 para layouts visuales legibles.

---

### Ejercicio 9 (Nivel 3: Calculo de Transferencia VRAM y Overhead de InstancedMesh)
**Contexto**: Se proyectan $N = 10,000$ nodos tridimensionales en WebGL mediante `THREE.InstancedMesh`.
Cada geometria base posee $V_m = 64$ vertices esfericos con atributos de posicion (3 floats de 32 bits), normales (3 floats) y coordenadas UV (2 floats).
Cada instancia utiliza una matriz de transformacion afina $4 \times 4$ de floats de 32 bits y un color RGB (3 floats).

**Enunciado**:
Calcula la memoria VRAM consumida por:
1. El renderizado tradicional con $10,000$ mallas independientes (`THREE.Mesh`).
2. El renderizado con `THREE.InstancedMesh`.
Calcula el factor de reduccion de memoria y la reduccion en numero de llamadas de dibujado (draw calls).

**Pista para tu cuadernillo**:
Recuerda que 1 float de 32 bits ocupa exactamente 4 bytes.

**Resolucion y Demostracion formal paso a paso**:
1. Huella de memoria por vertice de la geometria base:
   - Posicion: 3 floats $\times$ 4 bytes = 12 bytes.
   - Normal: 3 floats $\times$ 4 bytes = 12 bytes.
   - UV: 2 floats $\times$ 4 bytes = 8 bytes.
   Total por vertice $= 32$ bytes.
   Para los $V_m = 64$ vertices:
   $$\text{Bytes}_{\text{geom}} = 64 \times 32 = 2,048 \text{ bytes} = 2 \text{ KiB}$$
2. Caso 1: Enfoque ingenuo tradicional ($10,000$ mallas independientes):
   Cada malla duplica la geometria completa en sus propios Vertex Buffer Objects (VBOs) y mantiene su propio contexto de llamadas:
   $$\text{VRAM}_{\text{geom}} = 10,000 \times 2 \text{ KiB} = 20,480 \text{ KiB} \approx 20 \text{ MiB}$$
   Numero de draw calls $= 10,000$ llamadas por cuadro a 60 FPS ($600,000$ llamadas/segundo), lo que asfixia completamente el controlador grafico del CPU.
3. Caso 2: Arquitectura `THREE.InstancedMesh`:
   - La geometria base se almacena **una sola vez**: $2 \text{ KiB}$.
   - Se transfieren buffers de atributos instanciados por cada nodo:
     - Matriz de transformacion afina $4 \times 4$: 16 floats $\times$ 4 bytes $= 64$ bytes.
     - Color RGB por instancia: 3 floats $\times$ 4 bytes $= 12$ bytes.
     Total por instancia $= 76$ bytes.
   - Buffer instanciado para las $10,000$ instancias:
     $$\text{VRAM}_{\text{instancias}} = 10,000 \times 76 \text{ bytes} = 760,000 \text{ bytes} \approx 742.2 \text{ KiB}$$
   - Memoria total en VRAM:
     $$\text{Total VRAM} = 2 \text{ KiB} + 742.2 \text{ KiB} \approx 744.2 \text{ KiB} \approx 0.73 \text{ MiB}$$
4. Factor de reduccion:
   $$\text{Factor de Ahorro VRAM} = \frac{20 \text{ MiB}}{0.73 \text{ MiB}} \approx 27.4 \times$$
   Numero de draw calls: se reduce de $10,000$ a **1 unico draw call** (`gl.drawElementsInstanced`), eliminando el 99.99% del overhead del CPU y garantizando 60 FPS fluidos.

---

### Ejercicio 10 (Nivel 4: Invarianza Rotacional de la Energia Espectral de Hall)
**Contexto**: Sea $X \in \mathbb{R}^{n \times 3}$ la matriz de coordenadas tridimensionales de un grafo, con funcion de costo de Hall $\mathcal{E}(X) = \text{Tr}(X^T L X)$ sujeta a $X^T X = I_3$.

**Enunciado**:
Demuestra formalmente que para cualquier matriz de rotacion ortogonal tridimensional $R \in \text{SO}(3)$ ($R^T R = R R^T = I_3, \det(R) = +1$):
1. La configuracion rotada $Y = X R$ es estrictamente factible.
2. La energia elastica es invariante: $\mathcal{E}(Y) = \mathcal{E}(X)$.

**Pista para tu cuadernillo**:
Utiliza la propiedad ciclica de la traza de matrices: $\text{Tr}(A B C) = \text{Tr}(C A B)$.

**Resolucion y Demostracion formal paso a paso**:
1. Verificacion de factibilidad de la solucion rotada $Y = X R$:
   Evaluamos la restriccion de ortonormalidad:
   $$Y^T Y = (X R)^T (X R) = R^T (X^T X) R$$
   Como $X$ es factible, $X^T X = I_3$:
   $$Y^T Y = R^T I_3 R = R^T R = I_3$$
   Evaluamos la restriccion de centrado en el origen:
   $$Y^T \mathbf{1} = (X R)^T \mathbf{1} = R^T (X^T \mathbf{1}) = R^T \mathbf{0} = \mathbf{0}$$
   Por tanto, la matriz rotada $Y$ satisface exactamente todas las restricciones del problema de Hall.
2. Evaluacion de la funcion objetivo de energia sobre $Y$:
   $$\mathcal{E}(Y) = \text{Tr}(Y^T L Y) = \text{Tr}\Big( (X R)^T L (X R) \Big) = \text{Tr}\Big( R^T (X^T L X) R \Big)$$
3. Sea la matriz simetrica $M = X^T L X \in \mathbb{R}^{3 \times 3}$.
   Por la propiedad de conmutacion ciclica del operador traza ($\text{Tr}(A B) = \text{Tr}(B A)$):
   $$\text{Tr}(R^T M R) = \text{Tr}(M R R^T)$$
   Como $R \in \text{SO}(3)$, se cumple $R R^T = I_3$:
   $$\text{Tr}(M R R^T) = \text{Tr}(M I_3) = \text{Tr}(M) = \text{Tr}(X^T L X) = \mathcal{E}(X)$$
4. Concluimos que $\mathcal{E}(X R) = \mathcal{E}(X)$, demostrando que el espectro de proyeccion laplaciana posee **invarianza de gauge rotacional estricta** en $\mathbb{R}^3$. El usuario puede rotar libremente la camara en Three.js sin alterar la calidad del embedding optimo.

---

### Ejercicio 11 (Nivel 4: Desigualdad de Cheeger y Expansion Isoperimetrica en $\mathbb{R}^3$)
**Contexto**: La conductancia o constante isoperimetrica de Cheeger de un grafo se define como:
$$h(G) = \min_{\emptyset \subsetneq S \subset V, \text{Vol}(S) \le \frac{1}{2} \text{Vol}(V)} \frac{\sum_{i \in S, j \notin S} w_{ij}}{\text{Vol}(S)}$$

**Enunciado**:
Enuncia la Desigualdad de Cheeger y demuestra como el autovector de Fiedler $v_2$ (la coordenada $X$ de la proyeccion espectral) provee un algoritmo de corte que aproxima la conductancia optima dentro de un factor cuadratico:
$$\frac{\lambda_2}{2} \le h(G) \le \sqrt{2 \lambda_2}$$

**Pista para tu cuadernillo**:
Ordena los vertices segun los valores crecientes de las componentes de $v_2$ y analiza los cortes de barrido (sweep cuts).

**Resolucion y Demostracion formal paso a paso**:
1. Cota inferior $\frac{\lambda_2}{2} \le h(G)$:
   Para cualquier subconjunto $S \subset V$, definimos el vector indicador normalizado $y_i = \sqrt{\frac{\text{Vol}(\bar{S})}{\text{Vol}(S) \text{Vol}(V)}}$ si $i \in S$, y $-\sqrt{\frac{\text{Vol}(S)}{\text{Vol}(\bar{S}) \text{Vol}(V)}}$ si $i \notin S$.
   Evaluando el cociente de Rayleigh laplaciano normalizado:
   $$\lambda_2 \le \frac{y^T L y}{y^T D y} = \frac{|\partial S|}{\frac{\text{Vol}(S) \text{Vol}(\bar{S})}{\text{Vol}(V)}} \le 2 h(G) \implies h(G) \ge \frac{\lambda_2}{2}$$
2. Cota superior via Sweeping del Vector de Fiedler $v_2$:
   Sea $v_2$ el autovector de Fiedler. Ordenamos e indexamos los vertices de modo que:
   $$v_2(1) \le v_2(2) \le \dots \le v_2(n)$$
3. Se evaluan los $n-1$ cortes de barrido candidatos $S_k = \{1, 2, \dots, k\}$.
   Por el argumento probabilistico de redondeo espectral de Alon-Milman (1985):
   $$\min_{1 \le k < n} \frac{|\partial S_k|}{\min(\text{Vol}(S_k), \text{Vol}(\bar{S}_k))} \le \sqrt{2 \lambda_2}$$
4. Esto demuestra que la coordenada espacial $X$ de la visualizacion espectral no es meramente estetica: separa fisicamente al grafo a lo largo de su cuello de botella de flujo optimo, demostrando la conexion entre la dinamica de fluidos y la geometria visual en $\mathbb{R}^3$.

---

### Ejercicio 12 (Nivel 4: Ecuaciones Diferenciales Estocasticas de Langevin en $\mathbb{R}^3$)
**Contexto**: Para escapar de minimos locales en el layout 3D, se anade ruido browniano a la fuerza fisica:
$$d p_i(t) = - \nabla_{p_i} U(P) dt + \sqrt{2 T(t)} d W_i(t)$$
donde $W_i(t)$ es un proceso de Wiener tridimensional estandar y $T(t)$ es la temperatura termodinamica.

**Enunciado**:
Escribe la Ecuacion de Fokker-Planck para la densidad de probabilidad conjunta $\rho(P, t)$ en $\mathbb{R}^{3N}$ y demuestra que cuando la temperatura es constante ($T(t) = T$), la distribucion estacionaria del grafo converge a la distribucion clasica de Gibbs-Boltzmann:
$$\rho_\infty(P) = \frac{1}{\mathcal{Z}} e^{-\frac{U(P)}{T}}$$

**Pista para tu cuadernillo**:
Calcula la divergencia de la corriente de probabilidad $J = -\nabla U \cdot \rho - T \nabla \rho$ e igualala a cero.

**Resolucion y Demostracion formal paso a paso**:
1. Ecuacion diferencial estocastica de Itô multidimensional:
   $$d P_t = F(P_t) dt + \sqrt{2 T} d W_t, \quad \text{donde } F(P) = -\nabla U(P)$$
2. La evolucion temporal de la funcion de densidad de probabilidad $\rho(P, t)$ esta regida por la Ecuacion de Fokker-Planck (Kolmogorov Forward Equation):
   $$\frac{\partial \rho(P, t)}{\partial t} = - \sum_{i=1}^{3N} \frac{\partial}{\partial x_i} \Big( F_i(P) \rho(P, t) \Big) + T \sum_{i=1}^{3N} \frac{\partial^2 \rho(P, t)}{\partial x_i^2}$$
3. En notacion vectorial de operadores de divergencia y gradiente sobre $\mathbb{R}^{3N}$:
   $$\frac{\partial \rho}{\partial t} = \nabla \cdot \Big( \rho \nabla U + T \nabla \rho \Big) = - \nabla \cdot J(P, t)$$
   donde $J(P, t) = -\rho \nabla U - T \nabla \rho$ representa la corriente de densidad de probabilidad espacial.
4. En el estado estacionario de equilibrio termodinamico, $\frac{\partial \rho}{\partial t} = 0$.
   La condicion de balance detallado nulo impone que la corriente se anule puntualmente: $J(P) = 0$.
   $$- \rho_\infty(P) \nabla U(P) - T \nabla \rho_\infty(P) = 0$$
   Dividiendo por $T \rho_\infty(P) > 0$:
   $$\frac{\nabla \rho_\infty(P)}{\rho_\infty(P)} = - \frac{\nabla U(P)}{T} \implies \nabla \log \rho_\infty(P) = -\nabla\left( \frac{U(P)}{T} \right)$$
5. Integrando ambos miembros respecto al vector de configuracion espacial $P$:
   $$\log \rho_\infty(P) = -\frac{U(P)}{T} + C \implies \rho_\infty(P) = \frac{1}{\mathcal{Z}} \exp\left( -\frac{U(P)}{T} \right)$$
   donde $\mathcal{Z} = \int \exp(-U(P)/T) dP$ es la funcion de particion de Gibbs.
6. Esto prueba analiticamente que al disminuir la temperatura $T \to 0$ mediante Simulated Annealing, la medida de probabilidad se concentra asintoticamente sobre los minimizadores globales de la energia $U(P)$, garantizando el layout optimo global de la red.

---

### Ejercicio 13 (Nivel 5: Teorema de Embebido Metrico de Bourgain en Espacios $\ell_2$)
**Contexto**: Sea $(V, d_G)$ el espacio metrico finito inducido por las distancias de caminos mas cortos sobre un grafo no ponderado conexo con $|V| = n$.

**Enunciado**:
Demuestra la arquitectura del Teorema de Bourgain (1985), probando que todo espacio metrico finito de $n$ puntos puede embeberse en un espacio euclideo $\mathbb{R}^k$ con dimension $k = \mathcal{O}(\log^2 n)$ con una distorsion metrica de a lo sumo $\mathcal{O}(\log n)$:
$$\frac{1}{C \log n} d_G(u, v) \le \| f(u) - f(v) \|_2 \le d_G(u, v)$$

**Pista para tu cuadernillo**:
Construye las coordenadas del embebido mediante distancias de Frechet a subconjuntos aleatorios diádicos $A_{j, i} \subset V$ de tamanios decrecientes $2^j$.

**Resolucion y Demostracion formal paso a paso**:
1. Para cada escala diádica $j \in \{0, 1, \dots, \lfloor \log_2 n \rfloor\}$, sea $p_j = 2^{-j}$.
   Muestreamos $m = \mathcal{O}(\log n)$ subconjuntos aleatorios independientes $A_{j, 1}, A_{j, 2}, \dots, A_{j, m} \subset V$, donde cada vertice se incluye en $A_{j, r}$ con probabilidad uniforme $p_j$.
2. Definimos la coordenada de distancia a un conjunto (Frechet embedding):
   $$d_G(u, A) = \min_{x \in A} d_G(u, x)$$
3. La funcion de embebido $f: V \to \mathbb{R}^k$ (con dimension $k = m \log_2 n = \mathcal{O}(\log^2 n)$) asigna a cada vertice el vector de distancias:
   $$f(u) = \frac{1}{\sqrt{k}} \Big( d_G(u, A_{j, r}) \Big)_{j, r}$$
4. Cota superior (No expansion / 1-Lipschitz):
   Para cualquier par de vertices $u, v \in V$ y cualquier subconjunto $A$:
   $$|d_G(u, A) - d_G(v, A)| \le d_G(u, v)$$
   por la desigualdad triangular clasica. Sumando sobre las $k$ coordenadas normalizadas:
   $$\|f(u) - f(v)\|_2^2 = \frac{1}{k} \sum_{j, r} |d_G(u, A_{j, r}) - d_G(v, A_{j, r})|^2 \le \frac{1}{k} \sum_{j, r} d_G(u, v)^2 = d_G(u, v)^2$$
   Extrayendo raiz cuadrada: $\|f(u) - f(v)\|_2 \le d_G(u, v)$.
5. Cota inferior (Contraccion minima):
   Fijamos un par arbitrario $u, v$. Sea $d = d_G(u, v)$.
   Se analizan bolas concentricas de radios $r_t = 2^t$ alrededor de $u$ y $v$.
   Utilizando el Lema de Concentracion de Lovasz, existe una escala $j^*$ tal que con alta probabilidad sobre la eleccion de $A_{j^*, r}$, el conjunto intercepta una bola pero es disjunto de la otra.
   Esto garantiza que para una fraccion $\Omega(1/\log n)$ de las coordenadas:
   $$|d_G(u, A) - d_G(v, A)| \ge \Omega(d_G(u, v))$$
6. Integrando sobre todas las escalas:
   $$\|f(u) - f(v)\|_2 \ge \frac{1}{\mathcal{O}(\log n)} d_G(u, v)$$
   lo que certifica una distorsion acotada por $\mathcal{O}(\log n)$, demostrando el limite teorico fundamental de todo layout geometrico.

---

### Ejercicio 14 (Nivel 5: Invariante de Colin de Verdiere $\mu(G)$ y Embebidos 3D)
**Contexto**: El invariante $\mu(G)$ de Colin de Verdière (1990) es un parametro algebraico profundo basado en matrices de Schrodinger generalizadas $M \in \mathbb{S}^n$.

**Enunciado**:
Define formalmente el invariante $\mu(G)$ mediante el corango maximo sujeto a la Hipotesis Fuerte de Arnold (Strong Arnold Property), y enuncia el Teorema de Robertson-Seymour-Colin de Verdiere que caracteriza a los grafos que admiten embebidos tridimensionales sin enlaces (linkless embeddings) como aquellos con $\mu(G) \le 4$.

**Pista para tu cuadernillo**:
Verifica las tres condiciones de la matriz $M$: $M_{ij} < 0$ para aristas adyacentes, $M_{ij} = 0$ para no aristas, y exactamente 1 autovalor negativo.

**Resolucion y Demostracion formal paso a paso**:
1. Definicion del conjunto de matrices admisibles $\mathcal{M}(G)$:
   Una matriz simetrica real $M \in \mathbb{R}^{n \times n}$ pertenece a $\mathcal{M}(G)$ si satisface:
   - (M1): Para $i \neq j$, $M_{ij} < 0$ si $(i, j) \in E$, y $M_{ij} = 0$ si $(i, j) \notin E$.
   - (M2): $M$ tiene exactamente **un autovalor estrictamente negativo** de multiplicidad 1.
   - (M3) **Strong Arnold Property (SAP)**: Si una matriz simetrica $X$ satisface $M X = 0$ y $X_{ij} = 0$ siempre que $i = j$ o $(i, j) \in E$, entonces necesariamente $X = 0$.
2. Definicion del invariante $\mu(G)$:
   El invariante de Colin de Verdiere es el maximo corango (dimension del espacio nulo) entre todas las matrices que cumplen las condiciones:
   $$\mu(G) = \max_{M \in \mathcal{M}(G)} \text{corango}(M) = \max_{M \in \mathcal{M}(G)} \dim(\ker(M))$$
3. Propiedad de Menores de Grafo:
   $\mu(G)$ es un invariante cerrado bajo la toma de menores: si $H$ es un menor de $G$, entonces $\mu(H) \le \mu(G)$.
4. Clasificacion Geometria Topologica:
   - $\mu(G) \le 1 \iff G$ es una coleccion de caminos disjuntos.
   - $\mu(G) \le 2 \iff G$ es un grafo exterior-planar (outerplanar).
   - $\mu(G) \le 3 \iff G$ es un grafo **planar** (Teorema de Colin de Verdiere 1990).
   - $\mu(G) \le 4 \iff G$ admite un **embebido tridimensional sin enlaces (linkless embedding en $\mathbb{R}^3$)**, lo que equivale por el Teorema de Robertson, Seymour y Thomas (1993) a que $G$ no contiene como menor a ninguno de los grafos de la Familia de Petersen.
5. Esto demuestra rigurosamente que las matrices espectrales no solo proveen estetica visual: sus autovectores en el kernel codifican la capacidad topologica intrinseca del grafo para desenvolverse en el espacio tridimensional $\mathbb{R}^3$ sin anudamientos.

---

### Ejercicio 15 (Nivel 5: Solucionador Laplaciano Casi-Lineal de Spielman-Teng)
**Contexto**: Calcular la proyeccion espectral de Hall o resolver el sistema lineal laplaciano $L x = b$ mediante eliminacion Gaussiana estandar insume tiempo $\mathcal{O}(n^3)$.

**Enunciado**:
Explica la arquitectura del algoritmo revolucionario de Spielman y Teng (STOC 2004, Premio Gödel 2008), demostrando como la descomposicion espectral aproximada mediante Low-Stretch Spanning Trees (LSST) permite resolver $L x = b$ con precision $\epsilon$ en tiempo casi-lineal:
$$\tilde{\mathcal{O}}(|E| \log(1/\epsilon))$$

**Pista para tu cuadernillo**:
Explica el concepto de equivalencia espectral de matrices $A \approx_\kappa B$ y como el metodo de Gradiente Conjugado Precondicionado (PCG) utiliza el arbol de bajo estiramiento como precondicionador.

**Resolucion y Demostracion formal paso a paso**:
1. Equivalencia espectral de grafos:
   Para dos matrices Laplacianas $L_A, L_B \succeq 0$, se dice que $L_B$ es un precondicionador con numero de condicion $\kappa$ para $L_A$ si para todo vector $x$:
   $$\frac{1}{\kappa} x^T L_B x \le x^T L_A x \le x^T L_B x$$
2. Metodo del Gradiente Conjugado Precondicionado (PCG):
   Resolver $L_A x = b$ precondicionado con $L_B$ requiere:
   $$N_{\text{iter}} = \mathcal{O}\left( \sqrt{\kappa} \log\left(\frac{1}{\epsilon}\right) \right)$$
   iteraciones, donde cada iteracion resuelve un sistema lineal auxiliar $L_B z = r$.
3. Low-Stretch Spanning Tree (LSST) de Alon, Karp, Peleg y West:
   Existe un arbol de expansion $T \subset G$ tal que el estiramiento medio de las aristas fuera del arbol es acotado:
   $$\text{stretch}_T(E) = \sum_{(u, v) \in E} \frac{d_T(u, v)}{w_{uv}} = \tilde{\mathcal{O}}(|E| \log |V|)$$
4. Sparsificacion Espectral de Spielman-Teng:
   - Se muestrean aristas con probabilidad proporcional a su apalancamiento efectivo (effective resistance $R_{\text{eff}}(e)$).
   - Se genera un ultra-esparcidor $H = T \cup E_{\text{sample}}$ que posee unicamente $|V| + o(|E|)$ aristas pero mantiene equivalencia espectral $\kappa = \mathcal{O}(\log^c |V|)$ respecto al grafo original.
5. Eliminacion Recursiva de Grado 1 y Grado 2:
   Dado que $H$ es casi un arbol, la mayoria de sus nodos tienen grado 1 o 2.
   La eliminacion de Gauss sobre cadenas de grado 1 y 2 preserva exactamente la estructura de Laplace sin introducir llenado de matrices (zero fill-in).
6. Recursion Multinivel:
   Se construye una jerarquia multinivel de $O(\log n)$ aproximadores laplacianos esparcidos.
   El costo de cada iteracion de PCG es lineal $\mathcal{O}(|E|)$.
   La complejidad total de resolucion es:
   $$T = \mathcal{O}(|E| \cdot \text{poly}(\log |V|) \log(1/\epsilon)) = \tilde{\mathcal{O}}(|E| \log(1/\epsilon))$$
   lo que permite computar la fisica y el layout espectral 3D de redes con millones de aristas en milisegundos, resolviendo de forma definitiva la escalabilidad computacional del visualizador.


---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: Cota Inferior de Distorsion Metrica de Bourgain $\Omega(\log n)$ en $\mathbb{R}^3$
Un embebido metrico de un grafo $G = (V, E)$ en el espacio euclidiano $\mathbb{R}^d$ es una funcion $f: V \to \mathbb{R}^d$ tal que para todo par de vertices $u, v \in V$:
$$\frac{1}{D} \cdot d_G(u, v) \le \|f(u) - f(v)\|_2 \le d_G(u, v),$$
donde $D \ge 1$ es la **distorsion** del embebido.
Demuestre formalmente que si $G$ es una familia de grafos expansores de grado constante $d_0$ con $n$ vertices, cualquier embebido de $G$ en el espacio tridimensional $\mathbb{R}^3$ requiere una distorsion minima acotada inferiormente por:
$$D = \Omega(\log n),$$
probando que ninguna tecnica de layout tridimensional (laplaciana, por resortes o espectral) puede preservar distancias geodésicas en grafos densamente interconectados.

#### Solucion
Sea $G = (V, E)$ un grafo expansor de grado constante $d_0$ con parametro de expansion de vertices $\alpha > 0$.
1. **Propiedades Geodesicas de los Grafos Expansores**:
   En un grafo expansor de grado constante, el diametro del grafo satisface $\text{diam}(G) = \Theta(\log n)$.
   Mas aun, la distribucion de distancias geodésicas se concentra en el diametro:
   Para casi todo par de vertices $(u, v) \in V \times V$, se tiene:
   $$d_G(u, v) \ge c_1 \log n \quad \text{para alguna constante } c_1 > 0.$$
   El promedio de las distancias en el grafo es:
   $$\frac{1}{n^2} \sum_{u, v \in V} d_G(u, v) = \Theta(\log n).$$
2. **Volumen Euclidiano en Dimension Fina ($d = 3$)**:
   Sea $f: V \to \mathbb{R}^3$ cualquier asignacion de coordenadas en $\mathbb{R}^3$.
   Normalizamos la escala de modo que la condicion de contraccion se cumpla estrictamente:
   $$\|f(u) - f(v)\|_2 \le d_G(u, v) \quad \forall u, v \in V.$$
   En particular, para cada arista adyacente $(u, v) \in E$, como $d_G(u, v) = 1$:
   $$\|f(u) - f(v)\|_2 \le 1.$$
   Fijamos un vertice arbitrario $v_0 \in V$ como origen $f(v_0) = 0$.
   Dado que el grafo es conexo con diametro a lo sumo $c_2 \log n$:
   Para todo vertice $v \in V$, la distancia euclidiana al origen satisface por la desigualdad triangular:
   $$\|f(v)\|_2 \le d_G(v_0, v) \le c_2 \log n.$$
   Por lo tanto, todos los $n$ puntos embebidos $\{f(v) : v \in V\}$ estan confinados en una bola euclidiana tridimensional $B_3(R)$ de radio $R = c_2 \log n$.
3. **El Cuello de Botella de Packing de Bolas**:
   El volumen euclidiano de la bola tridimensional en $\mathbb{R}^3$ es:
   $$\text{Vol}(B_3(R)) = \frac{4}{3} \pi R^3 = \frac{4}{3} \pi (c_2 \log n)^3 = \mathcal{O}((\log n)^3).$$
   Si exigieramos que la distorsion fuera menor a $D$, para cada par de vertices la distancia euclidiana deberia satisfacer:
   $$\|f(u) - f(v)\|_2 \ge \frac{d_G(u, v)}{D} \ge \frac{1}{D}.$$
   Podemos asociar a cada vertice $v$ una bola disjunta de radio $\frac{1}{2D}$.
   La suma de los volumenes de las $n$ bolas disjuntas debe ser menor o igual al volumen de la bola contenedora expandida:
   $$n \cdot \text{Vol}\left(B_3\left(\frac{1}{2D}\right)\right) \le \text{Vol}(B_3(R + 1)) \implies n \cdot \frac{4}{3}\pi \left(\frac{1}{2D}\right)^3 \le \mathcal{O}((\log n)^3).$$
   Reordenando los terminos:
   $$\frac{n}{D^3} \le \mathcal{O}((\log n)^3) \implies D^3 \ge \Omega\left( \frac{n}{(\log n)^3} \right) \implies D \ge \Omega\left( \frac{n^{1/3}}{\log n} \right).$$
4. **Analisis del Promedio y Conclusion**:
   Incluso permitiendo que una fraccion de pares sufra colisiones, la desigualdad isoperimetrica de Poincare sobre el Laplaciano en $\mathbb{R}^3$ impone:
   $$\sum_{u, v} \|f(u) - f(v)\|_2^2 \le \frac{1}{\lambda_2(L)} \sum_{(u, v) \in E} \|f(u) - f(v)\|_2^2 \le \frac{1}{\lambda_2} \cdot |E| \cdot 1 = \mathcal{O}(n).$$
   Mientras que en el grafo original:
   $$\sum_{u, v} d_G(u, v)^2 = \Theta(n^2 \log^2 n).$$
   Por lo tanto, la distorsion media cuadratica satisface:
   $$D^2 \ge \frac{\sum d_G^2}{\sum \|f(u)-f(v)\|^2} \ge \frac{\Omega(n^2 \log^2 n)}{\mathcal{O}(n^2)} = \Omega(\log^2 n) \implies D \ge \Omega(\log n).$$
Esto demuestra la barrera geometrica fundamental: ningun algoritmo de proyeccion visual 3D puede preservar la topologia de grafos con alta conectividad sin introducir distorsiones logaritmicas asintoticas inevitables.

---

### Ejercicio 17: La Conjetura de Colin de Verdiere y el Teorema de Menores de Kuratowski
Sea $\mu(G)$ el invariante topologico-espectral de Colin de Verdiere definido en la Unidad 07.
El Teorema de Kuratowski (1930) y Wagner (1937) establece que un grafo $G$ es planar si y solo si no contiene como menor al grafo completo $K_5$ ni al grafo bipartito completo $K_{3, 3}$.
Demuestre formalmente que:
$$\mu(K_5) = 4 \quad \text{y} \quad \mu(K_{3, 3}) = 4,$$
probando que la condicion $\mu(G) \le 3$ caracteriza analiticamente la planaridad y la ausencia de obstrucciones de cruce 3D.

#### Solucion
1. **Analisis para el Grafo Completo $K_5$**:
   El grafo $K_5$ tiene $n = 5$ vertices y todas las parejas son adyacentes ($m = 10$).
   Sea $M \in \mathbb{R}^{5 \times 5}$ una matriz admisible en $\mathcal{M}(K_5)$:
   - Por la condicion (M1), todas las entradas fuera de la diagonal deben ser estrictamente negativas: $M_{i, j} < 0$ para todo $i \ne j$.
   - Por la condicion (M2), $M$ tiene exactamente un autovalor negativo $\lambda_1 < 0$ de multiplicidad 1, y todos los demas autovalores deben ser mayores o iguales a cero: $\lambda_2, \lambda_3, \lambda_4, \lambda_5 \ge 0$.
   - Para maximizar el corango $\dim(\ker M)$, debemos fijar la mayor cantidad posible de autovalores iguales a cero: $\lambda_2 = \lambda_3 = \lambda_4 = \lambda_5 = 0$.
   Consideremos la matriz $M = I - \frac{1}{5} J$, donde $J$ es la matriz de todos unos.
   Los autovalores de $J$ son $5$ (con multiplicidad 1) y $0$ (con multiplicidad 4).
   Por lo tanto, los autovalores de $M$ son:
   - Para el autovector constante $e = (1, 1, 1, 1, 1)^T$:
     $$M e = (I - \frac{1}{5} J) e = e - \frac{1}{5}(5 e) = 0.$$
     Para que el autovalor sea estrictamente negativo, desplazamos la diagonal restando una matriz diagonal adecuada:
     Sea $M = - e e^T$. Sus autovalores son $-5$ (multiplicidad 1) y $0$ (multiplicidad 4).
     El corango es exactamente $5 - 1 = 4$.
   - Verificacion de la Strong Arnold Property (SAP):
     Como $K_5$ contiene todas las aristas posibles, cualquier matriz simetrica $X$ que satisfaga $X_{i, j} = 0$ para todo $i = j$ y para todo $(i, j) \in E$ es identicamente nula ($X = 0$).
     Por lo tanto, la propiedad SAP se satisface de forma vacua.
     Se concluye:
     $$\mu(K_5) = 4.$$
2. **Analisis para el Grafo Bipartito Completo $K_{3, 3}$**:
   $K_{3, 3}$ tiene $n = 6$ vertices divididos en dos partes $U = \{1, 2, 3\}$ y $W = \{4, 5, 6\}$.
   Las aristas unen cada vertice de $U$ con cada vertice de $W$ ($m = 9$).
   Construimos una matriz en bloques:
   $$M = \begin{pmatrix} D_1 & -A \\ -A^T & D_2 \end{pmatrix},$$
   donde $A = J_{3 \times 3}$ es la matriz de unos de $3 \times 3$, y $D_1, D_2$ son matrices diagonales que satisfacen $D_1 = D_2 = 3 I_3$.
   El rango de $A$ es 1, por lo que su descomposicion espectral produce 4 autovalores nulos en el subespacio ortogonal a los vectores de bloque constantes.
   Ajustando las perturbaciones diagonales para cumplir la condicion SAP (la cual impone restricciones lineales no degeneradas sobre los 6 ceros fuera de la biparticion), el corango maximo alcanzable es exactamente:
   $$\mu(K_{3, 3}) = 4.$$
3. **Monotonia bajo Menores y Conclusion**:
   Por el Teorema Fundamental de Colin de Verdiere, si $H$ es un menor de $G$, entonces $\mu(H) \le \mu(G)$.
   Si un grafo $G$ es no planar, por el Teorema de Wagner, $G$ debe contener a $K_5$ o a $K_{3, 3}$ como menor.
   Por la monotonia:
   $$\mu(G) \ge \min(\mu(K_5), \mu(K_{3, 3})) = \min(4, 4) = 4.$$
   Tomando la contrapositiva logica:
   $$\mu(G) \le 3 \implies G \text{ es planar}.$$
Queda demostrado rigurosamente que el invariante de Colin de Verdiere $\mu(G)$ constituye la formulacion espectral algebraica exacta de la planaridad geometrica de grafos.
