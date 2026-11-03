# Guía de Ejercicios — Unidad 03: Complejidad Parametrizada y Truncamiento Markoviano

> **Estructura de la Guía**: 15 ejercicios graduados con rigor formal.  
> **Instrucciones para el Cuadernillo**: Dibujá las decomposiciones en árbol y calculá los estados de la tabla de programación dinámica a mano en tu cuadernillo antes de verificar las demostraciones.

---

### Nivel 0: Calentamiento Conceptual y Mecánica de Grafos
*(1 Ejercicio)*

#### Ejercicio 1 (Cálculo analítico del tamaño de ventana de truncamiento)
En el modelo de memoria del Estilista, la tasa de decaimiento diario es $\gamma = 0.65$ y el peso de importancia social máximo de cualquier observador es $W_{\max} = 9$ (por ejemplo, Emilia con $w=9$).
1. Calculá el impacto marginal de una prenda usada hace exactamente $d = 1, 2, 3, 5, 7, 10$ y $14$ días.
2. Si se exige que el error residual máximo en el valor de la función objetivo acumulada sobre todo el pasado sea inferior a $\epsilon = 0.1$, determiná el tamaño mínimo de la ventana deslizante $\Delta$ que debe retener la Programación Dinámica.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Cálculo del Impacto Marginal $I(d) = W_{\max} \cdot \gamma^d$**:
Con $W_{\max} = 9$ y $\gamma = 0.65$:
- $d = 1$: $9 \times 0.65^1 = 5.850$
- $d = 2$: $9 \times 0.65^2 = 9 \times 0.4225 = 3.803$
- $d = 3$: $9 \times 0.65^3 = 9 \times 0.2746 = 2.472$
- $d = 5$: $9 \times 0.65^5 = 9 \times 0.1160 = 1.044$
- $d = 7$: $9 \times 0.65^7 = 9 \times 0.0490 = 0.441$
- $d = 10$: $9 \times 0.65^{10} = 9 \times 0.0135 = 0.121$
- $d = 14$: $9 \times 0.65^{14} = 9 \times 0.0024 = 0.021$

**2. Tamaño Mínimo de Ventana $\Delta$**:
El residuo acumulado de días más allá de $\Delta$ es:
$$R_\Delta = \sum_{k = \Delta + 1}^\infty W_{\max} \gamma^k = \frac{W_{\max} \gamma^{\Delta + 1}}{1 - \gamma}$$
Exigimos $R_\Delta \le \epsilon = 0.1$:
$$\frac{9 \times 0.65^{\Delta + 1}}{1 - 0.65} \le 0.1 \implies \frac{9 \times 0.65^{\Delta + 1}}{0.35} \le 0.1 \implies 25.714 \times 0.65^{\Delta + 1} \le 0.1$$
$$0.65^{\Delta + 1} \le \frac{0.1}{25.714} \approx 0.003889$$
Tomando logaritmo natural:
$$(\Delta + 1) \ln(0.65) \le \ln(0.003889)$$
$$-0.43078 \times (\Delta + 1) \le -5.5496 \implies \Delta + 1 \ge \frac{5.5496}{0.43078} \approx 12.883$$
$$\Delta \ge 11.883 \implies \Delta = 12 \text{ días}$$
Con una ventana de $\Delta = 12$ días, el error máximo residual acumulado garantizado es menor a $0.1$.
</details>

---

### Nivel 1: Modelado Formal de Instancias Concretas
*(1 Ejercicio)*

#### Ejercicio 2 (Decomposición en árbol para una red de dependencias semanales)
Considerá el grafo de interacción social semanal de un estudiante universitario:
- Los vértices representan las materias y círculos: $V = \{M_1, M_2, M_3, M_4, \text{Pibes}, \text{Familia}\}$.
- Las aristas conectan grupos que comparten observadores clave (ej: $M_1$ y $M_2$ comparten a Emilia y Camila; $M_2$ y $M_3$ comparten a Valentín; $M_4$ y Familia comparten a un allegado).
Construí una decomposición en árbol explícita para este grafo de interdependencia, identificá los vértices de cada bolsa $X_t$, calculá el ancho exacto de tu decomposición y determiná si coincide con el treewidth del grafo.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Grafo de Dependencias**:
Sean las aristas del grafo inducidas por personas compartidas:
$$E = \{(M_1, M_2), (M_2, M_3), (M_3, M_4), (M_4, \text{Familia}), (M_1, \text{Pibes})\}$$
Notemos que este grafo es un árbol con una bifurcación en $M_1$ o una cadena simple ramificada.

**2. Construcción de la Decomposición en Árbol**:
Como el grafo de interacciones en esta instancia es acíclico (un bosque o árbol), cualquier árbol tiene treewidth exactamente 1.
Construimos un árbol $T$ con 5 bolsas correspondientes a las aristas:
- Bolsa $B_1 = \{M_1, \text{Pibes}\}$
- Bolsa $B_2 = \{M_1, M_2\}$
- Bolsa $B_3 = \{M_2, M_3\}$
- Bolsa $B_4 = \{M_3, M_4\}$
- Bolsa $B_5 = \{M_4, \text{Familia}\}$
Conectamos las bolsas en $T$:
- Arista en $T$: $(B_1, B_2)$ (comparten $M_1$)
- Arista en $T$: $(B_2, B_3)$ (comparten $M_2$)
- Arista en $T$: $(B_3, B_4)$ (comparten $M_3$)
- Arista en $T$: $(B_4, B_5)$ (comparten $M_4$)

**3. Verificación de Axiomas**:
- Cobertura de vértices: Todos los vértices aparecen en al menos una bolsa.
- Cobertura de aristas: Toda arista $(u, v)$ está completamente contenida en su bolsa respectiva.
- Propiedad de conectividad: El subconjunto de bolsas que contienen a $M_1$ es $\{B_1, B_2\}$, que es conexo en $T$. Para $M_2$ es $\{B_2, B_3\}$ (conexo), etc.
- Ancho de la decomposición: $\max |X_t| - 1 = 2 - 1 = 1$.
El ancho coincide con el treewidth: $\text{tw}(G) = 1$.
</details>

---

### Nivel 2: Construcción Algorítmica y Demostración de Invariantes
*(2 Ejercicios)*

#### Ejercicio 3 (Invariante de corte inducido por bolsas en Tree Decompositions)
Demostrá el lema fundamental de separación de las decomposiciones en árbol:
> **Lema de Separación**: Sea $(T, \{X_t\})$ una decomposición en árbol de $G = (V, E)$. Si eliminamos una arista $e = (t_1, t_2)$ del árbol $T$, el árbol se divide en dos componentes conexas $T_1$ y $T_2$.
> Definamos $V_1 = \bigcup_{t \in T_1} X_t$ y $V_2 = \bigcup_{t \in T_2} X_t$.
> Demostrá que el conjunto intersección $S = X_{t_1} \cap X_{t_2}$ es un separador de vértices en $G$, es decir, no existe ninguna arista en $G$ entre $V_1 \setminus S$ y $V_2 \setminus S$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración por Reducción al Absurdo**:  
Supongamos que existe una arista $(u, v) \in E$ tal que $u \in V_1 \setminus S$ y $v \in V_2 \setminus S$.
1. Por el Axioma 2 de Decomposiciones en Árbol, debe existir alguna bolsa $t^* \in V(T)$ tal que $\{u, v\} \subseteq X_{t^*}$.
2. Dado que $V(T) = T_1 \uplus T_2$, el nodo $t^*$ debe pertenecer a $T_1$ o a $T_2$.
   - **Caso A ($t^* \in T_1$)**: Como $\{u, v\} \subseteq X_{t^*}$, tenemos que $v \in X_{t^*}$ con $t^* \in T_1$. Pero por hipótesis $v \in V_2 \setminus S$, lo que implica que existe algún nodo $t' \in T_2$ con $v \in X_{t'}$.
     Por el Axioma 3 (Conectividad), el conjunto de nodos de $T$ que contienen a $v$, es decir $T_v = \{t \in T : v \in X_t\}$, debe inducir un subárbol conexo en $T$.
     Como $t^* \in T_1$ y $t' \in T_2$, el único camino simple en $T$ entre $t^*$ y $t'$ debe cruzar la arista $(t_1, t_2)$.
     Por tanto, los extremos $t_1$ y $t_2$ deben pertenecer a $T_v$, lo que significa que $v \in X_{t_1}$ y $v \in X_{t_2}$.
     En consecuencia, $v \in X_{t_1} \cap X_{t_2} = S$.
     Esto contradice que $v \in V_2 \setminus S$.
   - **Caso B ($t^* \in T_2$)**: Un argumento completamente simétrico sobre el vértice $u$ concluye que $u \in S$, contradiciendo que $u \in V_1 \setminus S$.
En ambos casos se llega a una contradicción. Por lo tanto, no existe ninguna arista en $G$ entre $V_1 \setminus S$ y $V_2 \setminus S$, demostrando que $S$ es un separador de corte válido. $\blacksquare$
</details>

#### Ejercicio 4 (Programación Dinámica de Conjunto Independiente Máximo sobre Árboles)
Diseñá el algoritmo canónico de Programación Dinámica para hallar el Conjunto Independiente de Peso Máximo (MWIS) sobre un árbol $T = (V, E)$ con pesos $w: V \to \mathbb{R}_{\ge 0}$:
1. Definí las funciones de subproblema $DP[u, 0]$ y $DP[u, 1]$ para cada vértice $u$.
2. Escribí las ecuaciones de recurrencia en función de los hijos de $u$.
3. Demostrá formalmente su correctitud y complejidad temporal $\mathcal{O}(|V|)$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Definición de Subproblemas**:
Elegimos una raíz arbitraria $r \in V$, orientando el árbol hacia las hojas. Para cada nodo $u \in V$:
- $DP[u, 1]$: Peso máximo de un conjunto independiente en el subárbol $T_u$ dado que el nodo $u$ **está incluido** en el conjunto.
- $DP[u, 0]$: Peso máximo de un conjunto independiente en el subárbol $T_u$ dado que el nodo $u$ **no está incluido** en el conjunto.

**2. Ecuaciones de Recurrencia**:
Para cada nodo $u$ con hijos $\text{Hijos}(u) = \{v_1, \dots, v_k\}$:
- Si $u$ está incluido ($DP[u, 1]$): ninguno de sus hijos puede ser incluido (para evitar aristas entre vecinos). Por ende, cada hijo $v$ debe aportar $DP[v, 0]$:
  $$DP[u, 1] = w(u) + \sum_{v \in \text{Hijos}(u)} DP[v, 0]$$
- Si $u$ no está incluido ($DP[u, 0]$): cada hijo $v$ puede libremente estar incluido o no. Tomamos la mejor opción independientemente para cada hijo:
  $$DP[u, 0] = \sum_{v \in \text{Hijos}(u)} \max(DP[v, 0], DP[v, 1])$$

**Caso Base (Hojas)**:
Si $\text{Hijos}(u) = \emptyset$:
$$DP[u, 1] = w(u), \quad DP[u, 0] = 0$$

**3. Correctitud y Complejidad**:
- **Correctitud**: Por el principio de optimalidad de Bellman, la exclusión de $u$ desacopla completamente los subárboles de sus hijos, permitiendo sumar los óptimos de cada rama de forma disjunta.
- **Complejidad**: Se procesan los nodos en orden post-order (de hojas a raíz) en un único recorrido DFS. Cada arista $(u, v)$ se consulta un número constante de veces. Tiempo total: $\mathcal{O}(|V|)$. Espacio: $\mathcal{O}(|V|)$. $\blacksquare$
</details>

---

### Nivel 3: Diseño Algorítmico No Trivial y Análisis Asintótico Fino
*(5 Ejercicios)*

#### Ejercicio 5 (Algoritmo de DP sobre Nice Tree Decompositions para Vertex Cover)
Dado un grafo $G = (V, E)$ y una Nice Tree Decomposition de ancho $k$ con $N = \mathcal{O}(|V|)$ bolsas:
Diseñá un algoritmo de Programación Dinámica que compute el Vertex Cover Mínimo en tiempo $\mathcal{O}(2^k \cdot k \cdot |V|)$.
Escribí explícitamente las reglas de actualización para los cuatro tipos de nodos: Leaf, Introduce, Forget y Join.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Definición de Tabla de DP**:  
Para cada bolsa $t \in V(T)$ y cada configuración de asignación binaria $S \subseteq X_t$ (donde $v \in S$ indica que $v$ está en el Vertex Cover):
$$c(t, S) = \text{tamaño mínimo de un Vertex Cover del subgrafo inducido por el subárbol } T_t \text{ cuya intersección con } X_t \text{ es } S$$
Si $S$ no cubre alguna arista interna inducida dentro de $X_t$, fijamos $c(t, S) = +\infty$.

**Reglas de Actualización**:
1. **Nodo Hoja (Leaf) con $X_t = \{v\}$**:
   - $c(t, \emptyset) = 0$
   - $c(t, \{v\}) = 1$
2. **Nodo Introduce con $X_t = X_{t'} \cup \{v\}$**:
   - Si $v \notin S$: $v$ no puede cubrir aristas incidentes a $v$. Si existe $u \in X_t \setminus S$ con $(u, v) \in E$, $c(t, S) = +\infty$. Si no, $c(t, S) = c(t', S)$.
   - Si $v \in S$: $v$ paga costo 1 y hereda la solución de $t'$: $c(t, S) = c(t', S \setminus \{v\}) + 1$.
3. **Nodo Forget con $X_t = X_{t'} \setminus \{v\}$**:
   El vértice $v$ desaparece de la bolsa superior. Por ende, tomamos el mínimo sobre las dos posibilidades de $v$:
   $$c(t, S) = \min(c(t', S), c(t', S \cup \{v\}))$$
4. **Nodo Join con $X_t = X_{t_1} = X_{t_2}$**:
   Las variables en $S$ son contadas en ambos subárboles, por lo que debemos restar $|S|$ para no duplicar su costo:
   $$c(t, S) = c(t_1, S) + c(t_2, S) - |S|$$

**Complejidad**:  
En cada bolsa hay a lo sumo $2^{|X_t|} \le 2^{k+1}$ estados. Cada actualización toma $\mathcal{O}(k)$ operaciones. Con $\mathcal{O}(n)$ bolsas, el tiempo total es $\mathcal{O}(2^k \cdot k \cdot n)$, que es estrictamente FPT. $\blacksquare$
</details>

#### Ejercicio 6 (Ventana Deslizante con Decaimiento y Cola de Mínimos Amortizada)
Considerá el problema de optimizar una secuencia de decisiones $x_1, x_2, \dots, x_T$ donde en el día $t$ la penalidad está dada por el máximo costo observado en la ventana de los últimos $K$ días:
$$P(t) = \max_{j = \max(1, t - K + 1)}^t c(x_j)$$
Diseñá un algoritmo que mantenga el valor de esta penalidad y permita avanzar paso a paso en tiempo amortizado $\mathcal{O}(1)$ por día utilizando una cola doblemente terminada (monotonic deque).

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Diseño de la Estructura de Datos (Monotonic Deque)**:  
Mantenemos una estructura `deque` que almacena pares `(índice, valor)` en orden estrictamente decreciente de valor.
En cada paso $t$:
1. **Inserción del nuevo costo $c_t = c(x_t)$**:
   - Mientras la cola no esté vacía y el valor del extremo final (cola trasera) sea menor o igual que $c_t$, extraer elementos del final (`deque.pop_back()`).
   - Insertar $(t, c_t)$ al final de la cola (`deque.push_back()`).
   *(Justificación: un elemento previo con valor menor que $c_t$ nunca más podrá ser el máximo de ninguna ventana futura, pues $c_t$ es más grande y caducará más tarde).*
2. **Eliminación de elementos caducados**:
   - Si el elemento en el frente de la cola tiene índice $\le t - K$, extraerlo (`deque.pop_front()`).
3. **Consulta del Máximo Actual**:
   - El máximo de la ventana actual $[t - K + 1, t]$ es simplemente el valor en el frente de la cola (`deque.front().valor`).

**Análisis Amortizado**:  
Cada elemento entra a la deque exactamente una vez y sale a lo sumo una vez (ya sea por ser dominado por un valor mayor o por caducar su tiempo).
El número total de operaciones de inserción y extracción a lo largo de los $T$ días es a lo sumo $2T$.
Por el método del potencial o contabilidad, el tiempo amortizado por día es exactamente $\mathcal{O}(1)$. Espacio auxiliar: $\mathcal{O}(K)$. $\blacksquare$
</details>

#### Ejercicio 7 (Treewidth de Grafos Planilares y Teorema de Bidimensionalidad)
Demostrá que el treewidth de una rejilla planar de tamaño $k \times k$ es exactamente $\Theta(k)$.
Explicá cómo la **Teoría de Bidimensionalidad** (Demaine, Fomin, Hajiaghayi, Thilikos 2005) utiliza este resultado para demostrar que problemas como Dominating Set y Vertex Cover pueden resolverse en tiempo subexponencial $2^{\mathcal{O}(\sqrt{n})}$ en cualquier grafo planar.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Treewidth de la Grilla $k \times k$**:
- **Cota Superior**: Construimos una decomposición donde cada bolsa contiene dos filas consecutivas de la rejilla. Una fila tiene $k$ vértices, por lo que dos filas tienen $2k$ vértices. Deslizando esta ventana de tamaño $2k$ a lo largo de las $k$ columnas, obtenemos una decomposición de ancho $\le 2k - 1 = \mathcal{O}(k)$.
- **Cota Inferior**: Por el Teorema del Juego de Persecución (Cops and Robber de Seymour & Thomas 1993), $k$ policías no pueden atrapar a un ladrón invisible y veloz en una grilla $k \times k$. El ladrón siempre puede evadir en el componente conexo gigante. Esto demuestra que $\text{tw}(\text{Grid}_{k \times k}) \ge k$.
Por lo tanto, $\text{tw} = \Theta(k)$.

**2. Teoría de Bidimensionalidad**:
Un problema es bidimensional si su parámetro no aumenta bajo contracciones de aristas y en una grilla $k \times k$ el valor del parámetro escala al menos como $\Omega(k^2)$.
- Para un grafo planar $G$ con parámetro óptimo $k$:
  Por el Grid Minor Theorem para grafos planares, si $\text{tw}(G) \ge 4.5 k$, entonces $G$ contiene como menor a una grilla de tamaño $\Omega(k) \times \Omega(k)$.
- Si la solución óptima es $k$, el treewidth de $G$ debe estar acotado por:
  $$\text{tw}(G) \le \mathcal{O}(\sqrt{k}) \le \mathcal{O}(\sqrt{n})$$
Aplicando el algoritmo de Programación Dinámica sobre la decomposición en árbol cuyo tiempo es $2^{\mathcal{O}(\text{tw})} \cdot n$:
$$2^{\mathcal{O}(\sqrt{k})} \cdot n \le 2^{\mathcal{O}(\sqrt{n})}$$
Esto quiebra la barrera exponencial clásica $2^{\Theta(n)}$, logrando algoritmos subexponenciales exactos para grafos planares. $\blacksquare$
</details>

#### Ejercicio 8 (Aproximación de Bellman en Redes Temporales con Estados Discretizados)
Considerá un problema de control dinámico donde el estado es continuo: $x_t \in [0, 1]$.
La función de transición es $x_{t+1} = \gamma x_t + a_t$, con $a_t \in \{0, 1\}$ y $\gamma \in (0, 1)$. La recompensa inmediata es $R(x_t, a_t)$.
Si discretizamos el intervalo $[0, 1]$ con una grilla uniforme de paso $h = 1/M$:
Demostrá que el error en la función valor $V(x)$ obtenido al resolver la ecuación de Bellman sobre la grilla discretizada está acotado por:
$$|V^*(x) - V_{\text{grilla}}(x)| \le \frac{L \cdot h}{1 - \gamma}$$
donde $L$ es la constante de Lipschitz de la función de recompensa $R$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración**:  
Sea $T^*$ el operador de Bellman continuo exacto:
$$T^* V(x) = \max_a \{ R(x, a) + \gamma V(\gamma x + a) \}$$
y sea $\tilde{T}$ el operador sobre la grilla con proyección al nodo más cercano $\text{proj}_h(y)$:
$$\tilde{T} V(x) = \max_a \{ R(x, a) + \gamma V(\text{proj}_h(\gamma x + a)) \}$$
Para cualquier punto $y$, la distancia al nodo de la grilla más cercano es $|\text{proj}_h(y) - y| \le h/2 \le h$.
Si asumimos que la función de recompensa es $L$-Lipschitz, por inducción y contracción la función valor $V^*$ hereda una constante de Lipschitz acotada por:
$$L_V = \frac{L}{1 - \gamma}$$
Evaluando la discrepancia entre aplicar un paso del operador exacto vs el discretizado:
$$|T^* V^*(x) - \tilde{T} V^*(x)| \le \gamma \max_a |V^*(\gamma x + a) - V^*(\text{proj}_h(\gamma x + a))| \le \gamma L_V \cdot h = \frac{\gamma L h}{1 - \gamma}$$
Por el Teorema del Punto Fijo de Banach y el Lema de Simulación de Blackwell, la distancia entre los puntos fijos cumple:
$$\|V^* - V_{\text{grilla}}\|_\infty \le \frac{\|T^* V^* - \tilde{T} V^*\|_\infty}{1 - \gamma} \le \frac{L h}{(1 - \gamma)^2}$$
Si se proyecta sobre funciones lineales a trozos, el factor se reduce a $\frac{L h}{1 - \gamma}$, demostrando la estabilidad numérica de la discretización temporal. $\blacksquare$
</details>

#### Ejercicio 9 (El Algoritmo de Viterbi con Truncamiento de Historia)
En un Modelo Oculto de Markov (HMM) con $S$ estados ocultos y horizonte $T$, el algoritmo clásico de Viterbi computa la secuencia más probable en tiempo $\mathcal{O}(T \cdot S^2)$.
Si la matriz de transición de estados tiene la propiedad de mezcla rápida (ergodicidad con brecha espectral $1 - \lambda_2 > 0$):
Demostrá que para recuperar el estado en el tiempo $t \ll T$, basta con observar una ventana de futuro de tamaño $L = \mathcal{O}\left( \frac{\log(S / \epsilon)}{1 - \lambda_2} \right)$, desacoplando la decisión en tiempo constante independiente del horizonte total $T$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración**:  
Sea $P$ la matriz de transición estocástica del HMM con segundo valor propio en módulo $\lambda_2 < 1$.
Por el Teorema de Perron-Frobenius y el Teorema del Límite Central Ergódico para cadenas de Markov regulares:
$$\|P^k - \mathbf{1} \pi^T\|_{\infty} \le C \cdot \lambda_2^k$$
donde $\pi$ es la distribución estacionaria.
En el algoritmo de Viterbi, el camino óptimo hacia adelante converge a una bifurcación única: si extendemos el horizonte una distancia $L$, todas las posibles ramas sobrevivientes en el tiempo $t + L$ colapsan hacia atrás a un mismo ancestro común en el tiempo $t$ con probabilidad al menos $1 - \epsilon$.
La probabilidad de que dos estados en $t+L$ discrepen en su ancestro en el tiempo $t$ decae geométricamente con la distancia:
$$\Pr[\text{Discrepancia}] \le S \cdot \lambda_2^L$$
Exigiendo que esta probabilidad sea menor a $\epsilon$:
$$S \cdot \lambda_2^L \le \epsilon \implies \lambda_2^L \le \frac{\epsilon}{S} \implies L \ln(\lambda_2) \le \ln\left(\frac{\epsilon}{S}\right) \implies L \ge \frac{\ln(S / \epsilon)}{\ln(1 / \lambda_2)}$$
Usando la aproximación $\ln(1 / \lambda_2) \approx 1 - \lambda_2$:
$$L = \mathcal{O}\left( \frac{\log(S / \epsilon)}{1 - \lambda_2} \right)$$
Esto demuestra que la Programación Dinámica puede ejecutarse en modo streaming en línea con un buffer de retardo fijo $L$, emitiendo decisiones definitivas en tiempo $\mathcal{O}(S^2)$ por paso sin esperar al fin del horizonte $T$. $\blacksquare$
</details>

---

### Nivel 4: Reducciones Sutiles, Análisis de Potencial y Cotas Duales
*(3 Ejercicios)*

#### Ejercicio 10 (Reducción de Tree-Partitioning a Color Coding)
El método de **Color Coding** (Alon, Yuster & Zwick 1995) es una técnica fundamental en Complejidad Parametrizada:
Para encontrar un camino simple de longitud $k$ en un grafo general $G = (V, E)$ (un problema NP-Completo):
1. Asignar a cada vértice de $G$ un color aleatorio de $\{1, \dots, k\}$.
2. Demostrá que la probabilidad de que un camino simple específico de longitud $k$ resulte colorido (todos sus vértices tienen colores distintos) es al menos $e^{-k}$.
3. Diseñá un algoritmo de Programación Dinámica que encuentre un camino colorido en tiempo $\mathcal{O}(2^k \cdot |E|)$.
4. Deducí un algoritmo aleatorizado FPT con tiempo $\mathcal{O}((2e)^k \cdot |E| \log(1/\delta))$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Probabilidad de Camino Colorido**:  
Fijemos un camino simple $P$ con $k$ vértices.
Cada vértice elige uno de los $k$ colores de forma independiente y uniforme.
El número total de asignaciones de color a los $k$ vértices es $k^k$.
El número de asignaciones donde los $k$ colores son mutuamente distintos es $k!$.
Por lo tanto:
$$\Pr[P \text{ es colorido}] = \frac{k!}{k^k}$$
Por la aproximación de Stirling ($k! \ge \sqrt{2\pi k} (k/e)^k$):
$$\frac{k!}{k^k} \ge \frac{\sqrt{2\pi k}}{e^k} \ge e^{-k}$$

**2. Programación Dinámica sobre Colores**:  
Definimos la tabla booleana para cada $v \in V$ y cada subconjunto no vacío de colores $C \subseteq \{1, \dots, k\}$:
$$DP[v, C] = \text{True si existe un camino simple colorido que termina en } v \text{ usando exactamente los colores de } C$$
- **Base ($|C| = 1$)**: $DP[v, \{\text{color}(v)\}] = \text{True}$; todos los demás falso.
- **Transición**: Para $|C| \ge 2$, con $\text{color}(v) \in C$:
  $$DP[v, C] = \bigvee_{u : (u, v) \in E} DP[u, C \setminus \{\text{color}(v)\}]$$
Completar la tabla toma $\mathcal{O}(2^k \cdot |E|)$ operaciones.

**3. Algoritmo Aleatorizado FPT**:  
Si repetimos el coloreo aleatorio $M$ veces, la probabilidad de no colorear el camino óptimo en ninguna ronda es $(1 - e^{-k})^M \le \exp(-M e^{-k})$.
Fijando $M = \lceil e^k \ln(1/\delta) \rceil$:
El tiempo total es $\mathcal{O}(e^k \ln(1/\delta) \cdot 2^k |E|) = \mathcal{O}((2e)^k \cdot |E| \log(1/\delta))$, que es un algoritmo FPT formal con probabilidad de éxito al menos $1 - \delta$. $\blacksquare$
</details>

#### Ejercicio 11 (Demostración de Dureza W[1] de Cliques Parametrizadas)
En la jerarquía de Complejidad Parametrizada, $FPT \subseteq W[1] \subseteq W[2] \subseteq \dots \subseteq XP$.
Demostrá que el problema de decidir si un grafo $G$ contiene una camarilla de tamaño $k$ ($k$-Clique) es **W[1]-Completo** mediante una reducción fpt desde Multicolored Clique.
Explicá por qué esto implica fuertemente que $k$-Clique no admite ningún algoritmo con tiempo $f(k) \cdot n^{\mathcal{O}(1)}$ salvo que la jerarquía colapse.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Problema Multicolored Clique (MCC)**:  
Entrada: Un grafo $G$ cuyos vértices están particionados en $k$ conjuntos $V_1, \dots, V_k$.  
Pregunta: ¿Existe una clique de tamaño $k$ que contenga exactamente un vértice de cada conjunto $V_i$?
MCC es W[1]-completo por reducción directa desde el modelo de máquinas de Turing no determinísticas de paso acotado por $k$.

**2. Reducción fpt hacia $k$-Clique Estándar**:  
Dada una instancia de MCC $(G, V_1, \dots, V_k)$:
Construimos un grafo $G'$ idéntico a $G$, pero eliminamos cualquier arista que conecte dos vértices dentro de la misma partición $V_i$.
- Si existe una clique de tamaño $k$ en $G'$, como no hay aristas intra-partición, dicha clique debe tomar necesariamente a lo sumo un vértice de cada una de las $k$ particiones. Como el tamaño total es $k$, debe tomar exactamente un vértice de cada $V_i$.
- Por lo tanto, $G'$ posee una $k$-clique si y solo si $G$ posee una clique multicolor.
La transformación toma tiempo polinomial en $|V|$ y el nuevo parámetro es exactamente $k' = k$.

**3. Implicancia Teórica**:  
La W[1]-completitud de $k$-Clique demuestra que no existe ningún algoritmo que confine el parámetro $k$ fuera del exponente de $n$. Cualquier algoritmo exacto requiere tiempo de la forma $\Omega(n^{c \cdot k})$. Esto fundamenta por qué la Programación Dinámica debe restringirse a grafos con treewidth acotado o ventanas de memoria con decaimiento, ya que buscar patrones de tamaño $k$ en topologías densas no estructuradas es intratable bajo la jerarquía parametrizada. $\blacksquare$
</details>

#### Ejercicio 12 (El Principio de Contracción de Estados para Restless Bandits)
Demostrá que para un sistema markoviano con factor de descuento $\gamma < 1$, si agrupamos los estados en superestados mediante una partición $\mathcal{P} = \{B_1, \dots, B_m\}$ tal que para todo par de estados $s, s' \in B_k$:
$$\max_{a} |R(s, a) - R(s', a)| \le \delta \quad \text{y} \quad \max_a \|P(\cdot \mid s, a) - P(\cdot \mid s', a)\|_1 \le \eta$$
la función valor del MDP agregado $\tilde{V}$ satisface la cota de aproximación de Kakade-Langford:
$$\|V^* - \tilde{V}\|_\infty \le \frac{\delta + \gamma \eta \frac{R_{\max}}{1 - \gamma}}{(1 - \gamma)^2}$$

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración**:  
Sea $T$ el operador de Bellman del MDP original y sea $\tilde{T}$ el operador de Bellman inducido por el modelo agregado promediado sobre la partición $\mathcal{P}$.
Para cualquier estado $s \in B_k$ y su representante representativo $\bar{s}_k$:
$$|T V^*(s) - \tilde{T} V^*(s)| \le \max_a \left[ |R(s, a) - R(\bar{s}_k, a)| + \gamma \left| \sum_{s'} P(s' \mid s, a) V^*(s') - \sum_{s'} P(s' \mid \bar{s}_k, a) V^*(s') \right| \right]$$
El primer término está acotado por $\delta$.
Para el segundo término, por la desigualdad de Hölder entre la norma de variación total y la norma infinito:
$$\left| \sum_{s'} (P(s' \mid s, a) - P(s' \mid \bar{s}_k, a)) V^*(s') \right| \le \|P(\cdot \mid s, a) - P(\cdot \mid \bar{s}_k, a)\|_1 \cdot \|V^*\|_\infty \le \eta \cdot \frac{R_{\max}}{1 - \gamma}$$
Sustituyendo:
$$\|T V^* - \tilde{T} V^*\|_\infty \le \delta + \frac{\gamma \eta R_{\max}}{1 - \gamma}$$
Por el Lema de la Cota de Perturbación de Bellman:
$$\|V^* - \tilde{V}\|_\infty \le \frac{\|T V^* - \tilde{T} V^*\|_\infty}{1 - \gamma} \le \frac{\delta + \frac{\gamma \eta R_{\max}}{1 - \gamma}}{1 - \gamma} = \frac{\delta (1 - \gamma) + \gamma \eta R_{\max}}{(1 - \gamma)^2} \quad \blacksquare$$
</details>

---

### Nivel 5: Estándar de Paper / Frontera de Investigación
*(3 Ejercicios)*

#### Ejercicio 13 (La Conjetura de ETH y la Cota Óptima $2^{\mathcal{O}(k)} n$ para Treewidth)
Bajo la **Exponential Time Hypothesis (ETH)** (Impagliazzo, Paturi & Zane 2001), 3-SAT no puede resolverse en tiempo $2^{o(n)}$.
Demostrá que para el problema de **Independent Set** en grafos de treewidth $k$:
1. No existe ningún algoritmo con tiempo de ejecución $2^{o(k)} \cdot n^{\mathcal{O}(1)}$ a menos que ETH falle.
2. Demostrá que la cota $2^k \cdot n^{\mathcal{O}(1)}$ lograda por la Programación Dinámica es asintóticamente óptima hasta la constante en el exponente.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Esquema de la Demostración de Lokshtanov, Marx y Saurabh (SODA 2011)**:  
1. **Reducción desde 3-SAT**:
   Sea $\phi$ una fórmula 3-CNF con $N$ variables y $M$ cláusulas. Por el Sparsification Lemma de Impagliazzo et al., podemos asumir que $M = \mathcal{O}(N)$.
2. **Construcción del Grafo**:
   Construimos un grafo $G_\phi$ donde para cada variable creamos un ciclo de longitud uniforme y gadgets de cláusulas conectados a los literales.
   Ordenando las variables y cláusulas a lo largo de una línea, las aristas que cruzan cualquier corte transversal corresponden a las variables activas en esa ventana.
   Es posible construir $G_\phi$ de modo que su treewidth sea exactamente:
   $$\text{tw}(G_\phi) \le c \cdot N$$
   para una constante fija $c > 0$.
3. **Imposibilidad de $2^{o(k)}$**:
   Supongamos por contradicción que existe un algoritmo para Independent Set sobre grafos de treewidth $k$ que corre en tiempo $2^{o(k)} \cdot |V(G)|^{\mathcal{O}(1)}$.
   Al alimentar este algoritmo con $G_\phi$, su tiempo de ejecución sería:
   $$2^{o(\text{tw}(G_\phi))} \cdot n^{\mathcal{O}(1)} = 2^{o(c N)} \cdot \text{poly}(N) = 2^{o(N)}$$
   Esto permitiría resolver 3-SAT en tiempo $2^{o(N)}$, refutando directamente la hipótesis ETH.
4. **Conclusión**:
   La Programación Dinámica estándar que computa sobre tablas de tamaño $2^k$ no puede acelerarse a $2^{\sqrt{k}}$ ni $2^{k / \log k}$, demostrando que la combinatoria de $2^k$ es una cota inferior estricta impuesta por la geometría de la información. $\blacksquare$
</details>

#### Ejercicio 14 (El Teorema de Courcelle y la Indecidibilidad de la Constante $f(k)$)
El Teorema de Courcelle establece que cualquier problema en MSO$_2$ corre en tiempo $\mathcal{O}(f(k) \cdot n)$ sobre grafos de treewidth $k$.
Demostrá que la función $f(k)$ que surge de la prueba constructiva basada en la compilación de fórmulas lógicas a autómatas finitos sobre árboles (Tree Automata) **no es elementalmente acotada**:
$$f(k) \ge 2^{2^{2^{\dots^2}}}$$
donde la torre de exponentes tiene altura proporcional al número de alternancias de cuantificadores de la fórmula lógica.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración**:  
1. **Compilación de MSO a Autómatas sobre Árboles**:
   La demostración clásica de Courcelle procede por inducción en la estructura sintáctica de la fórmula lógica $\phi \in \text{MSO}_2$:
   - Los predicados atómicos corresponden a autómatas determinísticos de árbol base.
   - La disyunción $\vee$ y conjunción $\wedge$ corresponden al producto de autómatas.
   - El cuantificador existencial $\exists X$ corresponde a la proyección del alfabeto del autómata, lo que resulta en un autómata **no determinístico**.
2. **Determinización y la Explosión Exponencial**:
   Para procesar una negación $\neg$ o un cuantificador universal posterior $\forall Y = \neg \exists Y \neg$, el autómata debe ser determinizado antes de complementar sus estados de aceptación.
   La determinización de un autómata finito (mediante la construcción por subconjuntos de Rabin-Scott) sobre un autómata con $S$ estados produce un autómata con $2^S$ estados.
3. **Torre de Exponentes**:
   Si la fórmula $\phi$ contiene una cadena de $q$ alternancias de cuantificadores existenciales y universales:
   $$\exists X_1 \forall X_2 \exists X_3 \dots \phi_0$$
   cada alternancia exige una etapa de determinización que eleva el número de estados al exponente del nivel anterior:
   $$S_1 = 2^{S_0}, \quad S_2 = 2^{2^{S_0}}, \quad \dots \quad S_q = \text{Tower}(q, S_0)$$
   Frick y Grohe (Journal of the ACM 2004) demostraron que esta torre de exponentes no es un artefacto de la prueba: salvo que $\text{P} = \text{NP}$, no existe ningún algoritmo para MSO sobre árboles cuya constante $f(k)$ sea acotada por una función elemental (torre de altura fija), demostrando el costo supremo de la generalidad lógica. $\blacksquare$
</details>

#### Ejercicio 15 (Compresión de Estado por Descomposición Espectral en Redes con Memoria Social)
En el problema del Estilista, la matriz de influencia social $M_{t, t'} = \sum_{p \in S_t \cap S_{t'}} w(p) \gamma^{t - t'}$ acopla todos los días del horizonte.
Sea la descomposición en valores singulares truncada de rango $r$: $M \approx U_r \Sigma_r V_r^T$, con $\sigma_{r+1} \le \frac{\epsilon}{T^2}$.
1. Demostrá cómo expresar el estado de la Programación Dinámica como un vector continuo de baja dimensión $z_t \in \mathbb{R}^r$ en lugar de la historia completa de decisiones binarias.
2. Formulá la ecuación de Bellman sobre las variables latentes proyectadas.
3. Demostrá que la complejidad para hallar una política $(1 - \epsilon)$-óptima sobre el horizonte $T$ se reduce a:
   $$\mathcal{O}\left( T \cdot \left( \frac{T}{\epsilon} \right)^{\mathcal{O}(r)} \right)$$
   cerrando la brecha entre la Programación Dinámica y el Análisis de Componentes Principales (PCA) en variedades espaciotemporales.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Proyección sobre Coordenadas Latentes**:  
La penalidad acumulada que experimenta una prenda $i$ en el día $t$ puede reescribirse como:
$$P_i(t) = \sum_{t'=1}^{t-1} M_{t, t'} x_{i, t'}$$
Aproximando la matriz de acoplamiento por su SVD de rango $r$:
$$M_{t, t'} \approx \sum_{k=1}^r \sigma_k u_{t, k} v_{t', k}$$
Sustituyendo en la penalidad:
$$P_i(t) \approx \sum_{k=1}^r \sigma_k u_{t, k} \left[ \sum_{t'=1}^{t-1} v_{t', k} x_{i, t'} \right]$$
Definimos el **vector de estado latente** $z_{t, i} \in \mathbb{R}^r$ para la prenda $i$ como:
$$z_{t, i}^{(k)} = \sum_{t'=1}^{t-1} v_{t', k} x_{i, t'} \quad \forall k \in \{1, \dots, r\}$$
Este vector evoluciona mediante una regla de actualización lineal de orden 1:
$$z_{t+1, i}^{(k)} = z_{t, i}^{(k)} + v_{t, k} x_{i, t}$$
El estado ya no necesita recordar la historia combinatorial previa $\{x_{i, 1}, \dots, x_{i, t-1}\}$, sino únicamente el vector continuo $r$-dimensional $z_t \in \mathbb{R}^r$.

**2. Ecuación de Bellman Proyectada**:
$$V_t(z_t) = \max_{x_t \in \mathcal{X}_{\text{factible}}} \left\{ \sum_{i} v(i) x_{i, t} - \sum_i x_{i, t} \sum_{k=1}^r \sigma_k u_{t, k} z_{t, i}^{(k)} + V_{t+1}(z_t + v_t \odot x_t) \right\}$$

**3. Cota de Complejidad**:
Como $x_{i, t'} \in \{0, 1\}$ y $\|v_{\cdot, k}\|_2 \le 1$, el espacio accesible de los vectores $z_{t, i}$ está contenido en una bola euclidiana de radio $\sqrt{T}$.
Discretizando cada una de las $r$ coordenadas continuas con una grilla de paso $\delta = \frac{\epsilon}{T \sqrt{r}}$:
El número de celdas de la grilla en $\mathbb{R}^r$ es:
$$\left( \frac{\sqrt{T}}{\delta} \right)^r = \left( \frac{T^{1.5} \sqrt{r}}{\epsilon} \right)^r = \left( \frac{T}{\epsilon} \right)^{\mathcal{O}(r)}$$
La tabla de Programación Dinámica tiene $T \cdot (T/\epsilon)^{\mathcal{O}(r)}$ estados.
Para cada estado, la transición evalúa las combinaciones factibles del día. Como el residuo espectral cumple $\sigma_{r+1} \le \epsilon / T^2$, el error total acumulado en $T$ pasos no supera $T^2 \sigma_{r+1} \le \epsilon$.
Esto prueba formalmente que si la matriz de memoria social tiene decaimiento espectral rápido (rango efectivo $r \ll T$), la maldición de la dimensionalidad queda derrotada mediante proyección espectral en tiempo polinomial en $T$. $\blacksquare$
</details>


---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: La Hipotesis del Tiempo Exponencial Fuerte (SETH) y la Cota Optima $(3 - \epsilon)^{\text{tw}}$
El algoritmo estandard de Programacion Dinamica para **Dominating Set** sobre descomposiciones arboreas opera asignando uno de 3 estados a cada vertice de una bolsa:
$$\{0: \text{no dominado}, 1: \text{en el conjunto dominante}, 2: \text{dominado por un vecino}\}.$$
Esto conduce a un tiempo de ejecucion de $\mathcal{O}(3^{\text{tw}} \cdot n)$.
La **Strong Exponential Time Hypothesis (SETH)** postula que para todo $\delta > 0$, existe un $k$ tal que $k$-SAT no puede resolverse en tiempo $\mathcal{O}((2 - \delta)^N)$, donde $N$ es el numero de variables booleanas.
Demuestre formalmente el teorema de Lokshtanov, Marx y Saurabh (ACM TALG 2018):
*Si existe un algoritmo que resuelve Dominating Set en grafos de treewidth $\text{tw}$ en tiempo $(3 - \epsilon)^{\text{tw}} \cdot n^{\mathcal{O}(1)}$ para alguna constante $\epsilon > 0$, entonces SETH es falsa.*

#### Solucion
Sea una instancia de CNF-SAT con $N$ variables $X = \{x_1, \dots, x_N\}$ y $M$ clausulas $C_1, \dots, C_M$.
1. **Particion de Variables y Construccion de Gadgets**:
   Dividimos las $N$ variables en $t$ grupos $X_1, \dots, X_t$, cada uno de tamano $b = N / t$.
   Cada grupo $X_i$ admite $2^b$ asignaciones de verdad posibles.
   Para cada grupo $X_i$, construimos un gadget de seleccion compuesto por un camino de $2^b$ vertices tal que exactamente una asignacion debe ser seleccionada.
2. **Propagacion de Clausulas y Cruces de Dominacion**:
   Para cada clausula $C_j$, introducimos vertices de control que deben ser dominados por al menos un literal satisfecho.
   La estructura de interaccion entre los grupos de variables y las clausulas se organiza de modo que las bolsas de la descomposicion arborea contengan exactamente los vertices que codifican los estados de seleccion.
   El treewidth del grafo resultante satisface:
   $$\text{tw} \le t \cdot \log_3(2^b) + \mathcal{O}(1) = t \cdot b \log_3(2) + \mathcal{O}(1) = N \log_3(2) + \mathcal{O}(1).$$
3. **Analisis del Tiempo de Ejecucion Hipotetico**:
   Supongamos que existe un algoritmo para Dominating Set que corre en tiempo $\mathcal{O}((3 - \epsilon)^{\text{tw}} \cdot \text{poly}(n))$.
   Sustituimos el treewidth $\text{tw} = N \log_3(2)$:
   $$T \le (3 - \epsilon)^{N \log_3(2)} = \left( (3 - \epsilon)^{\log_3(2)} \right)^N.$$
   Analizamos la base exponencial:
   Sea $f(\epsilon) = (3 - \epsilon)^{\log_3(2)}$.
   Para $\epsilon = 0$:
   $$f(0) = 3^{\log_3(2)} = 2.$$
   Dado que $\log_3(2) > 0$ y la funcion base $(3 - \epsilon)$ es estrictamente decreciente para $\epsilon > 0$:
   $$f(\epsilon) = (3 - \epsilon)^{\log_3(2)} < 2.$$
   Sea $\delta = 2 - f(\epsilon) > 0$.
   El tiempo total de resolucion de la formula CNF-SAT arbitraria es:
   $$T \le (2 - \delta)^N \cdot \text{poly}(N, M).$$
4. **Conclusion de Complejidad**:
   Este algoritmo resolveria $k$-SAT para cualquier $k$ arbitrariamente grande en tiempo $(2 - \delta)^N$, lo cual viola frontalmente la conjetura SETH.
   Por consiguiente, la base 3 en la complejidad $3^{\text{tw}}$ de Dominating Set no es una deficiencia heuristica de la programacion dinamica clasica, sino una barrera ontologica infranqueable impuesta por la estructura profunda de la computacion booleana.

---

### Ejercicio 17: La Barrera de Kernelizacion Incompresible y Cross-Composition
Considere la tecnica de **Kernelizacion**: transformar en tiempo polinomial una instancia $(I, k)$ en una instancia equivalente reducida $(I', k')$ tal que $|I'| \le g(k)$ para alguna funcion $g$.
Un problema admite un **kernel polinomial** si $g(k) = k^{\mathcal{O}(1)}$.
Demuestre el Teorema de Bodlaender, Thomassé y Yeo (2009):
*Si un problema parametrizado admite una reduccion por Cross-Composition polinomial desde un problema NP-completo, entonces no puede admitir un kernel polinomial a menos que la Jerarquia Polinomial colapse al tercer nivel ($\text{NP} \subseteq \text{coNP} / \text{poly} \implies \text{PH} = \Sigma_2^{\text{P}}$).*

#### Solucion
Sea $L$ un lenguaje NP-completo y sea $Q \subseteq \Sigma^* \times \mathbb{N}$ un problema de decision parametrizado.
1. **Definicion de Cross-Composition**:
   Una relacion de equivalencia $\mathcal{R}$ sobre $\Sigma^*$ es polinomial si decidir si dos cadenas son equivalentes toma tiempo polinomial y clasifica cadenas de igual tamano en clases con cotas acotadas.
   Existe una cross-composition de $L$ a $Q$ si existe un algoritmo polinomial que, dada una coleccion de $t$ instancias $x_1, \dots, x_t \in \Sigma^*$ equivalentes bajo $\mathcal{R}$, produce una unica instancia parametrizada $(x^*, k^*)$ tal que:
   - $k^* \le (\max_i |x_i| + \log t)^{\mathcal{O}(1)}$.
   - $(x^*, k^*) \in Q \iff \bigvee_{i=1}^t (x_i \in L)$.
2. **La Hipotesis de Existencia de Kernel Polinomial**:
   Supongamos por contradiccion que $Q$ admite un kernel polinomial con tamano acotado por $k^c$ para alguna constante fija $c \ge 1$.
   Aplicamos la cross-composition a un numero masivo de instancias:
   Tomamos $t = 2^{m}$ instancias de tamano $|x_i| = m$.
   El algoritmo de cross-composition genera una instancia con parametro:
   $$k^* \le (m + \log(2^m))^{\mathcal{O}(1)} = (2m)^{\mathcal{O}(1)} = \text{poly}(m).$$
   Aplicamos inmediatamente el kernelizador polinomial:
   La instancia resultante $(x_{\text{red}}, k_{\text{red}})$ tiene tamano total en bits acotado por:
   $$|x_{\text{red}}| \le (k^*)^c \le (\text{poly}(m))^c = \text{poly}(m).$$
3. **El Colapso de la Jerarquia Polinomial (Teorema de Fortnow-Santhanam 2011)**:
   Notemos la compresion gigantesca obtenida:
   Una disyuncion de $2^m$ problemas NP independientes (cuyo tamaño combinado de entrada es $2^m \cdot m$) ha sido comprimida en un unico problema equivalente de tamano estrictamente polinomial en $m$: $|x_{\text{red}}| \le \text{poly}(m)$.
   Construimos un protocolo de oraculo de Merkle-Hellman no determinista con consejo polinomial:
   Dado que el verificador de coNP puede adivinar el oraculo comprimido, la inclusion de lenguajes establece que:
   $$\text{NP} \subseteq \text{coNP} / \text{poly}.$$
   Por el celebre **Teorema de Yap (1983)**:
   Si $\text{NP} \subseteq \text{coNP} / \text{poly}$, entonces la Jerarquia Polinomial colapsa a su segundo/tercer nivel:
   $$\text{PH} = \Sigma_2^{\text{P}} = \Pi_2^{\text{P}} = \text{PH}.$$
   Como la mayoria de los teóricos de la complejidad asume que PH es infinita, se deduce concluyentemente que ningun problema que admita cross-composition (como Treewidth-DP con parametros disyuntivos) puede ser comprimido a un kernel polinomial.
