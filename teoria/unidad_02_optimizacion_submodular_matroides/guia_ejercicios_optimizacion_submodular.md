# Guía de Ejercicios — Unidad 02: Optimización Submodular sobre Matroides

> **Estructura de la Guía**: 15 ejercicios graduados con rigor formal.  
> **Instrucciones para el Cuadernillo**: No saltees pasos algebraicos. Escribí la demostración formal de submodularidad o el sistema de ecuaciones diferenciales antes de consultar las soluciones.

---

### Nivel 0: Calentamiento Conceptual y Mecánica de Grafos
*(1 Ejercicio)*

#### Ejercicio 1 (Verificación directa de submodularidad)
Sea el conjunto universo $E = \{a, b, c\}$. Se define la función de conjunto $f: 2^E \to \mathbb{R}$ mediante la siguiente tabla de valores:
- $f(\emptyset) = 0$
- $f(\{a\}) = 5$, $f(\{b\}) = 6$, $f(\{c\}) = 4$
- $f(\{a, b\}) = 9$, $f(\{a, c\}) = 8$, $f(\{b, c\}) = 8$
- $f(\{a, b, c\}) = 10$

1. Calculá la ganancia marginal del elemento $a$ respecto a $\emptyset$, respecto a $\{b\}$, respecto a $\{c\}$ y respecto a $\{b, c\}$:
   $$\Delta_f(a \mid S) = f(S \cup \{a\}) - f(S)$$
2. Verificá si se cumple la propiedad de rendimientos decrecientes para todas las parejas de inclusión que involucren al elemento $a$.
3. ¿Es la función $f$ monótona? Justificá.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Ganancias Marginales de $a$**:
- $\Delta_f(a \mid \emptyset) = f(\{a\}) - f(\emptyset) = 5 - 0 = 5$
- $\Delta_f(a \mid \{b\}) = f(\{a, b\}) - f(\{b\}) = 9 - 6 = 3$
- $\Delta_f(a \mid \{c\}) = f(\{a, c\}) - f(\{c\}) = 8 - 4 = 4$
- $\Delta_f(a \mid \{b, c\}) = f(\{a, b, c\}) - f(\{b, c\}) = 10 - 8 = 2$

**2. Verificación de Rendimientos Decrecientes**:
Debemos verificar que si $S \subseteq T$, entonces $\Delta_f(a \mid S) \ge \Delta_f(a \mid T)$:
- Para $\emptyset \subseteq \{b\}$: $\Delta_f(a \mid \emptyset) = 5 \ge \Delta_f(a \mid \{b\}) = 3$ (Cumple).
- Para $\emptyset \subseteq \{c\}$: $\Delta_f(a \mid \emptyset) = 5 \ge \Delta_f(a \mid \{c\}) = 4$ (Cumple).
- Para $\emptyset \subseteq \{b, c\}$: $\Delta_f(a \mid \emptyset) = 5 \ge \Delta_f(a \mid \{b, c\}) = 2$ (Cumple).
- Para $\{b\} \subseteq \{b, c\}$: $\Delta_f(a \mid \{b\}) = 3 \ge \Delta_f(a \mid \{b, c\}) = 2$ (Cumple).
- Para $\{c\} \subseteq \{b, c\}$: $\Delta_f(a \mid \{c\}) = 4 \ge \Delta_f(a \mid \{b, c\}) = 2$ (Cumple).
La propiedad se cumple estrictamente para $a$. Verificando análogamente para $b$ y $c$, $f$ es una función submodular.

**3. Monotonía**:
Una función es monótona si $S \subseteq T \implies f(S) \le f(T)$. En todos los casos, agregar un elemento tiene ganancia marginal $\Delta \ge 2 > 0$. Por lo tanto, $f$ es monótona creciente no negativa.
</details>

---

### Nivel 1: Modelado Formal de Instancias Concretas
*(1 Ejercicio)*

#### Ejercicio 2 (El matroide de compatibilidad y selección de indumentaria)
Modelá formalmente como una optimización submodular sujeta a un **Matroide de Partición** el problema de armar un conjunto de prendas diario para el Estilista:
- Se dispone de $N_R$ remeras, $N_P$ pantalones, $N_Z$ zapatillas, $N_B$ buzos y $N_C$ camperas.
- El conjunto solución $S$ debe contener obligatoriamente a lo sumo una remera, un pantalón y un calzado, y como máximo un buzo y una campera.
- Cada prenda $i$ aporta una utilidad base $v(i)$.
- Existe un conjunto de personas observadoras $P$. Cada observador $p \in P$ posee una memoria de prendas vistas recientemente $M_p \subseteq E$ y un peso social $w(p) > 0$. Si el usuario viste un conjunto $S$, la penalidad por repetición frente a la persona $p$ es una función no decreciente cóncava $g_p(|S \cap M_p|)$ (por ejemplo, saturación logarítmica de disgusto).

Demostrá formalmente que la función de utilidad neta $U(S) = \sum_{i \in S} v(i) - \sum_{p \in P} w(p) g_p(|S \cap M_p|)$ es una función submodular sobre el matroide de partición.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Definición del Matroide de Partición**:
El conjunto universal es $E = C_1 \uplus C_2 \uplus C_3 \uplus C_4 \uplus C_5$ (Remeras, Pantalones, Zapatillas, Buzos, Camperas).
La familia de conjuntos independientes es:
$$\mathcal{I} = \{S \subseteq E : |S \cap C_k| \le 1 \quad \forall k \in \{1, 2, 3, 4, 5\}\}$$
Esto satisface trivialmente los axiomas de matroide (hereditario, no vacío, intercambio de elementos de la misma categoría).

**2. Demostración de Submodularidad de $U(S)$**:
- El término lineal $V(S) = \sum_{i \in S} v(i)$ es modular (suma de constantes independientes).
- Para cada observador $p$, definamos la función de cardinalidad $h_p(S) = |S \cap M_p| = \sum_{i \in M_p} \mathbf{1}_{i \in S}$, que es puramente modular.
- La función de penalidad es de la forma $\phi_p(S) = g_p(h_p(S))$, donde $g_p: \mathbb{R}_{\ge 0} \to \mathbb{R}_{\ge 0}$ es una función no decreciente y **cóncava** ($g_p''(x) \le 0$).
- Por el teorema de composición de Lovász: la composición de una función cóncava con una función modular no negativa $g(h(S))$ es siempre una función **submodular**.
- Al anteponer el signo negativo $-\sum_{p} w(p) \phi_p(S)$, la penalidad se vuelve una función supermodular restada, cuya contribución a $U(S)$ preserva la submodularidad:
  $$\Delta_U(e \mid A) - \Delta_U(e \mid B) = \sum_p w(p) [g_p(|B \cup \{e\} \cap M_p|) - g_p(|B \cap M_p|) - (g_p(|A \cup \{e\} \cap M_p|) - g_p(|A \cap M_p|))] \ge 0$$
  debido a la concavidad de $g_p$.
Por tanto, $U(S)$ es formalmente submodular sobre el matroide de partición. $\blacksquare$
</details>

---

### Nivel 2: Construcción Algorítmica y Demostración de Invariantes
*(2 Ejercicios)*

#### Ejercicio 3 (Invariante de la ganancia marginal decreciente)
Sea $f: 2^E \to \mathbb{R}$ una función submodular. Demostrá por inducción que para cualquier par de conjuntos $A \subseteq B \subseteq E$ y cualquier subconjunto disjunto $C = \{c_1, c_2, \dots, c_k\}$ con $C \cap B = \emptyset$:

$$f(A \cup C) - f(A) \ge f(B \cup C) - f(B)$$

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración**:  
Procedemos por inducción en el tamaño del conjunto $k = |C|$.
- **Caso base ($k = 1$)**: $C = \{c_1\}$. Por la definición directa de submodularidad:
  $$f(A \cup \{c_1\}) - f(A) \ge f(B \cup \{c_1\}) - f(B)$$
- **Paso inductivo**: Supongamos que la propiedad es válida para $|C| = k - 1$. Consideremos $C = C_{k-1} \cup \{c_k\}$, donde $C_{k-1} = \{c_1, \dots, c_{k-1}\}$.
  Por la descomposición telescópica:
  $$f(A \cup C) - f(A) = [f(A \cup C_{k-1}) - f(A)] + [f(A \cup C_{k-1} \cup \{c_k\}) - f(A \cup C_{k-1})]$$
  Aplicando la hipótesis inductiva al primer corchete:
  $$f(A \cup C_{k-1}) - f(A) \ge f(B \cup C_{k-1}) - f(B)$$
  Para el segundo corchete, notemos que $A \cup C_{k-1} \subseteq B \cup C_{k-1}$. Aplicando el caso base para el elemento individual $c_k$:
  $$f(A \cup C_{k-1} \cup \{c_k\}) - f(A \cup C_{k-1}) \ge f(B \cup C_{k-1} \cup \{c_k\}) - f(B \cup C_{k-1})$$
  Sumando ambas desigualdades término a término:
  $$f(A \cup C) - f(A) \ge [f(B \cup C_{k-1}) - f(B)] + [f(B \cup C) - f(B \cup C_{k-1})] = f(B \cup C) - f(B)$$
  La desigualdad queda demostrada para todo $k \ge 1$. $\blacksquare$
</details>

#### Ejercicio 4 (Cota $1/2$ del Greedy Discreto sobre Matroides)
Considerá el algoritmo voraz discreto aplicado a maximizar una función submodular monótona $f$ sujeta a una restricción de matroide $\mathcal{M} = (E, \mathcal{I})$:
- Inicializar $S_0 = \emptyset$.
- En cada paso $i = 1, \dots, r$: elegir $e_i = \arg\max_{e \in E, S_{i-1} \cup \{e\} \in \mathcal{I}} [f(S_{i-1} \cup \{e\}) - f(S_{i-1})]$.
Demostrá que este algoritmo garantiza una cota de aproximación de al menos $1/2$:
$$f(S_{\text{greedy}}) \ge \frac{1}{2} \text{OPT}$$

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración**:  
Sea $S^*$ una base óptima en $\mathcal{M}$ tal que $f(S^*) = \text{OPT}$, y sea $S = \{e_1, \dots, e_r\}$ la base generada por el algoritmo voraz, donde $|S^*| = |S| = r$.
Por el Teorema de Intercambio Fuerte de Matroides (Brualdi 1969), existe una biyección $\pi: S^* \to S$ tal que para todo $i \in \{1, \dots, r\}$:
$$(S \setminus \{e_i\}) \cup \{\pi^{-1}(e_i)\} \in \mathcal{I}$$
En el paso $i$, cuando el algoritmo greedy seleccionó el elemento $e_i$, el elemento $\pi^{-1}(e_i)$ era un candidato factible para ser agregado a $S_{i-1}$ sin violar la independencia.
Por la regla de selección voraz:
$$f(S_i) - f(S_{i-1}) = f(S_{i-1} \cup \{e_i\}) - f(S_{i-1}) \ge f(S_{i-1} \cup \{\pi^{-1}(e_i)\}) - f(S_{i-1})$$
Sumando sobre todos los pasos $i = 1, \dots, r$:
$$f(S) = \sum_{i=1}^r [f(S_i) - f(S_{i-1})] \ge \sum_{i=1}^r [f(S_{i-1} \cup \{\pi^{-1}(e_i)\}) - f(S_{i-1})]$$
Por la submodularidad de $f$:
$$\sum_{i=1}^r [f(S_{i-1} \cup \{\pi^{-1}(e_i)\}) - f(S_{i-1})] \ge \sum_{i=1}^r [f(S \cup \{\pi^{-1}(e_i)\}) - f(S)] \ge f(S \cup S^*) - f(S)$$
Por la monotonía de $f$, $f(S \cup S^*) \ge f(S^*) = \text{OPT}$. Por ende:
$$f(S) \ge \text{OPT} - f(S) \implies 2 f(S) \ge \text{OPT} \implies f(S) \ge \frac{1}{2} \text{OPT} \quad \blacksquare$$
</details>

---

### Nivel 3: Diseño Algorítmico No Trivial y Análisis Asintótico Fino
*(5 Ejercicios)*

#### Ejercicio 5 (El algoritmo Lazy Greedy de Minoux)
En instancias reales con miles de prendas o elementos, evaluar $\Delta_f(e \mid S)$ en cada paso para todos los elementos candidatos requiere $\mathcal{O}(|E| \cdot k)$ consultas al oráculo.
1. Diseñá el algoritmo **Lazy Greedy** (Minoux 1978) utilizando una cola de prioridad con cotas superiores de ganancia marginal.
2. Demostrá por qué la submodularidad garantiza que no es necesario reevaluar los elementos cuya cota superior previa sea menor que la ganancia evaluada del elemento en el tope de la cola.
3. Explicá cómo esta optimización reduce el tiempo práctico de ejecución en más de un 95% manteniendo la solución matemáticamente idéntica.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Algoritmo Lazy Greedy**:
- Mantener una cola de prioridad de pares $(e, \rho_e, \tau_e)$, donde $\rho_e$ es la última ganancia marginal calculada y $\tau_e$ es el número de elementos que tenía el conjunto cuando se evaluó $\rho_e$.
- Inicializar calculando $\rho_e = f(\{e\}) - f(\emptyset)$ para todo $e \in E$, con $\tau_e = 0$. Insertar en un max-heap ordenado por $\rho_e$.
- Mientras $|S| < k$:
  - Extraer el elemento tope del heap: $(e_{\text{top}}, \rho_{\text{top}}, \tau_{\text{top}})$.
  - Si $\tau_{\text{top}} == |S|$: este valor fue calculado con el conjunto $S$ actual. Por la propiedad de submodularidad, ningún otro elemento en el heap puede superar a $\rho_{\text{top}}$ (pues sus cotas almacenadas son mayores o iguales a sus valores actuales). Seleccionar $e_{\text{top}}$ e insertarlo en $S$.
  - Si $\tau_{\text{top}} < |S|$: reevaluar su ganancia exacta $\rho' = f(S \cup \{e_{\text{top}}\}) - f(S)$. Actualizar $\tau = |S|$ y reinsertar en el heap con la nueva prioridad $\rho'$.

**2. Demostración de Correctitud**:
Sea $e$ el elemento en el tope con $\tau_e = |S|$. Para cualquier otro elemento $e'$ en el heap con cota previa $\rho_{e'}$ calculada en un estado anterior $S' \subseteq S$:
Por submodularidad: $\Delta_f(e' \mid S) \le \Delta_f(e' \mid S') = \rho_{e'}$.
Como $e$ está en el tope, $\rho_e \ge \rho_{e'}$. Por transitividad:
$$\Delta_f(e \mid S) = \rho_e \ge \rho_{e'} \ge \Delta_f(e' \mid S)$$
Por ende, $e$ es garantizadamente el maximizador global actual sin necesidad de haber reevaluado a $e'$.

**3. Reducción de Complejidad Práctica**:
En problemas con rendimientos decrecientes marcados, la gran mayoría de los elementos sufren caídas drásticas de ganancia que los hunden en el heap tras pocas iteraciones. En la práctica, el número de evaluaciones del oráculo por paso colapsa de $\mathcal{O}(|E|)$ a $\mathcal{O}(\log |E|)$ o constante amortizada, preservando el resultado exacto del greedy clásico. $\blacksquare$
</details>

#### Ejercicio 6 (Cálculo explícito de la Extensión Multilineal en 2 variables)
Sea $E = \{1, 2\}$ y sea $f: 2^E \to \mathbb{R}$ dada por $f(\emptyset) = 0$, $f(\{1\}) = 4$, $f(\{2\}) = 5$, $f(\{1, 2\}) = 7$.
1. Escribí la expresión analítica explícita de la extensión multilineal $F(x_1, x_2)$ para $(x_1, x_2) \in [0, 1]^2$.
2. Calculá el vector gradiente $\nabla F(x_1, x_2)$.
3. Calculá la matriz Hessiana $H(x_1, x_2)$ y demostrá formalmente que las derivadas segundas cruzadas son estrictamente negativas ($\frac{\partial^2 F}{\partial x_1 \partial x_2} < 0$).

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Expresión Analítica**:
$$F(x_1, x_2) = f(\emptyset)(1 - x_1)(1 - x_2) + f(\{1\}) x_1 (1 - x_2) + f(\{2\}) (1 - x_1) x_2 + f(\{1, 2\}) x_1 x_2$$
Sustituyendo los valores:
$$F(x_1, x_2) = 0 + 4 x_1 (1 - x_2) + 5 (1 - x_1) x_2 + 7 x_1 x_2 = 4 x_1 - 4 x_1 x_2 + 5 x_2 - 5 x_1 x_2 + 7 x_1 x_2$$
$$F(x_1, x_2) = 4 x_1 + 5 x_2 - 2 x_1 x_2$$

**2. Gradiente**:
$$\nabla F(x_1, x_2) = \begin{pmatrix} \frac{\partial F}{\partial x_1} \\ \frac{\partial F}{\partial x_2} \end{pmatrix} = \begin{pmatrix} 4 - 2 x_2 \\ 5 - 2 x_1 \end{pmatrix}$$

**3. Matriz Hessiana**:
$$H(x_1, x_2) = \begin{pmatrix} \frac{\partial^2 F}{\partial x_1^2} & \frac{\partial^2 F}{\partial x_1 \partial x_2} \\ \frac{\partial^2 F}{\partial x_2 \partial x_1} & \frac{\partial^2 F}{\partial x_2^2} \end{pmatrix} = \begin{pmatrix} 0 & -2 \\ -2 & 0 \end{pmatrix}$$
Notemos que:
- Las derivadas segundas directas son idénticamente $0$ (multilinealidad pura: lineal en cada variable por separado).
- La derivada cruzada es $\frac{\partial^2 F}{\partial x_1 \partial x_2} = -2 < 0$.
Esto demuestra que $F$ satisface la condición DR-submodular (Diminishing Returns) estricta: incrementar $x_1$ reduce la tasa de ganancia respecto a $x_2$. $\blacksquare$
</details>

#### Ejercicio 7 (Maximización submodular con restricciones de mochila / Knapsack)
Considerá el problema $\max \{f(S) : \sum_{i \in S} c_i \le B\}$, donde $f$ es monótona submodular y cada elemento tiene un costo $c_i > 0$.
1. Demostrá mediante un contraejemplo que el greedy clásico basado únicamente en $\Delta_f(e \mid S)$ puede tener un factor de aproximación arbitrariamente malo $\approx 0$.
2. Demostrá que el greedy basado en la densidad de costo $\frac{\Delta_f(e \mid S)}{c_e}$ también puede tener una garantía arbitrariamente mala.
3. Demostrá que tomar el máximo entre la solución del greedy por densidad y el mejor elemento individual de costo $\le B$ garantiza una aproximación de al menos $\frac{1}{2} (1 - 1/e) \approx 0.316$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Falla del Greedy por Ganancia Absoluta**:  
Presupuesto $B$. Elemento $e_1$ con costo $B$ y valor $K$. Elementos $e_2, \dots, e_{n+1}$ con costo $1$ y valor $K - \epsilon$ cada uno.  
El greedy por valor absoluto elige $e_1$ y agota el presupuesto, obteniendo $K$. El óptimo elige $e_2, \dots, e_{B+1}$, obteniendo $B(K - \epsilon)$, ratio $\approx 1/B \to 0$.

**2. Falla del Greedy por Densidad de Costo**:  
Presupuesto $B$. Elemento $e_1$ con costo $1$ y valor $2$. Elemento $e_2$ con costo $B$ y valor $B$.  
Densidad de $e_1$: $2/1 = 2$. Densidad de $e_2$: $B/B = 1$.  
El greedy por densidad elige $e_1$, consume costo 1 y ya no puede costear $e_2$ si el presupuesto era $B$. Valor obtenido: 2. Óptimo elige $e_2$, valor $B$. Ratio $2/B \to 0$.

**3. Teorema de Envoltura Híbrida (Lin & Bilmes 2010)**:  
Sea $S_d$ el conjunto obtenido por el greedy por densidad detenido justo antes de violar el presupuesto, y sea $u^*$ el primer elemento rechazado por exceder el presupuesto. Por la submodularidad:
$$f(S_d \cup \{u^*\}) \ge (1 - 1/e) \text{OPT}$$
Por subaditividad de $f$:
$$f(S_d) + f(\{u^*\}) \ge f(S_d \cup \{u^*\}) \ge (1 - 1/e) \text{OPT}$$
Tomando el máximo entre $f(S_d)$ y $\max_{e : c_e \le B} f(\{e\}) \ge f(\{u^*\})$:
$$2 \max(f(S_d), f(e_{\max})) \ge (1 - 1/e) \text{OPT} \implies \max(f(S_d), f(e_{\max})) \ge \frac{1}{2} (1 - 1/e) \text{OPT} \approx 0.316 \text{ OPT} \quad \blacksquare$$
</details>

#### Ejercicio 8 (El método de Swap Rounding para Matroides)
El algoritmo Swap Rounding (Chekuri, Vondrák & Zenklusen 2010) es una alternativa probabilística al Pipage Rounding:
- Expresa el punto fraccionario $x \in P(\mathcal{M})$ como una combinación convexa de bases $x = \sum_{k=1}^m \lambda_k \mathbf{1}_{B_k}$.
- En cada paso, fusiona dos bases $B_1$ y $B_2$ intercambiando elementos uno a uno de forma estocástica hasta colapsarlas en una sola base aleatoria.
Demostrá que Swap Rounding preserva la esperanza en cada paso $\mathbb{E}[f(B_{\text{final}})] \ge F(x)$ y que satisface cotas de concentración de tipo Chernoff.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración**:  
Por el Teorema de Caratheodory sobre politopos de matroides, cualquier $x \in P(\mathcal{M})$ puede descomponerse en una combinación convexa de a lo sumo $n$ bases: $x = \sum_k \lambda_k \mathbf{1}_{B_k}$.
Consideremos dos bases $B_1$ y $B_2$ con pesos $\lambda_1, \lambda_2$.
Por la propiedad de intercambio fuerte de matroides, podemos ordenar los elementos en diferencias simétricas como pares disjuntos $(u_1, v_1), \dots, (u_r, v_r)$ con $u_i \in B_1 \setminus B_2$ y $v_i \in B_2 \setminus B_1$.

En el paso $i$, definimos una variable de Bernoulli $Z_i \in \{0, 1\}$ con $\Pr[Z_i = 1] = \frac{\lambda_1}{\lambda_1 + \lambda_2}$.
- Si $Z_i = 1$, retenemos $u_i$.
- Si $Z_i = 0$, retenemos $v_i$.
Dado que las perturbaciones se realizan a lo largo de direcciones donde la función multilineal es convexa/cóncava en 1 dimensión, la esperanza del valor de la base intermedia se preserva condicionalmente:
$$\mathbb{E}[F(x_{\text{intermedio}})] \ge F(x)$$
Además, como las decisiones $Z_1, \dots, Z_r$ forman una martingala con diferencias acotadas por la ganancia marginal máxima de un único elemento, la desigualdad de Azuma-Hoeffding garantiza que la desviación respecto a la media decae exponencialmente:
$$\Pr[f(B) < (1 - \epsilon) F(x)] \le \exp\left( - \frac{2 \epsilon^2 F(x)^2}{\sum_i c_i^2} \right) \quad \blacksquare$$
</details>

#### Ejercicio 9 (Intersección de $k$ Matroides y garantía $1 / (k + 1)$)
En problemas donde las prendas deben satisfacer simultáneamente $k$ restricciones independientes (ej: Matroide de Partición por categoría + Matroide de Compatibilidad de colores + Matroide de Presupuesto de lavado semanal):
Demostrá que el algoritmo voraz discreto sobre la intersección de $k$ matroides $\mathcal{M}_1 \cap \mathcal{M}_2 \cap \dots \cap \mathcal{M}_k$ garantiza un factor de aproximación de:

$$\alpha = \frac{1}{k + 1}$$

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración**:  
Sea $S$ el conjunto seleccionado por el algoritmo voraz y sea $S^*$ el conjunto óptimo en $\mathcal{I}_1 \cap \dots \cap \mathcal{I}_k$.
Para cada elemento $e \in S$, sea $S^*(e) \subseteq S^*$ el conjunto de elementos en la solución óptima que fueron bloqueados por la inclusión de $e$ en alguno de los $k$ matroides.
Como $S^*$ es independiente en cada matroide $\mathcal{M}_j$, la propiedad de circuito de matroides implica que la inclusión de $e$ solo puede bloquear a lo sumo 1 elemento de $S^*$ por cada matroide individual $\mathcal{M}_j$.
Sumando sobre los $k$ matroides:
$$|S^*(e)| \le k$$
Por la regla voraz, en el momento en que se seleccionó $e$, su ganancia marginal era al menos tan grande como la ganancia marginal de cualquiera de los elementos que bloqueó:
$$\Delta_f(e \mid S_e) \ge \Delta_f(u \mid S_e) \quad \forall u \in S^*(e)$$
Sumando sobre todos los elementos de $S$:
$$f(S) = \sum_{e \in S} \Delta_f(e \mid S_e) \ge \frac{1}{k} \sum_{e \in S} \sum_{u \in S^*(e)} \Delta_f(u \mid S_e) \ge \frac{1}{k} (f(S \cup S^*) - f(S))$$
$$k f(S) \ge \text{OPT} - f(S) \implies (k + 1) f(S) \ge \text{OPT} \implies f(S) \ge \frac{1}{k + 1} \text{OPT} \quad \blacksquare$$
</details>

---

### Nivel 4: Reducciones Sutiles, Análisis de Potencial y Cotas Duales
*(3 Ejercicios)*

#### Ejercicio 10 (El algoritmo Double Greedy para submodular no monótona sin restricciones)
El algoritmo lineal determinístico de Buchbinder, Feldman, Naor y Schwartz (SIAM J. Comput. 2015) maximiza cualquier función submodular no monótona no negativa $f: 2^E \to \mathbb{R}_{\ge 0}$ en tiempo $\mathcal{O}(|E|)$ sin restricciones:
- Inicializar $X_0 = \emptyset$ e $Y_0 = E$.
- Para cada elemento $i = 1, \dots, n$:
  - Calcular $a_i = f(X_{i-1} \cup \{i\}) - f(X_{i-1})$.
  - Calcular $b_i = f(Y_{i-1} \setminus \{i\}) - f(Y_{i-1})$.
  - Si $a_i \ge b_i$: fijar $X_i = X_{i-1} \cup \{i\}$, $Y_i = Y_{i-1}$.
  - Si $a_i < b_i$: fijar $X_i = X_{i-1}$, $Y_i = Y_{i-1} \setminus \{i\}$.
Demostrá mediante una función de potencial que el conjunto final $X_n = Y_n$ alcanza una garantía de aproximación estricta de $\frac{1}{3}$ en su versión determinística y $\frac{1}{2}$ en su versión aleatorizada.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración (Versión Determinística $1/3$)**:  
Sea $S^*$ el conjunto óptimo global. Definimos en cada paso $i$ el conjunto $S_i^* = (S^* \cup X_i) \cap Y_i$. Notemos que $S_0^* = S^*$ y $S_n^* = X_n = Y_n$.
En el paso $i$, consideramos el cambio en la cantidad:
$$\Delta f(X) = f(X_i) - f(X_{i-1}) = \max(a_i, 0) \quad \text{o} \quad \Delta f(Y) = f(Y_i) - f(Y_{i-1}) = \max(b_i, 0)$$
Por la submodularidad de $f$, se demuestra el lema fundamental de Buchbinder et al.:
$$a_i + b_i \ge 0$$
y la pérdida en el conjunto óptimo intermedio está acotada por:
$$f(S_{i-1}^*) - f(S_i^*) \le \max(a_i, b_i)$$
Sumando las diferencias sobre los $n$ pasos y aplicando la regla de decisión determinística, la función de potencial:
$$\Phi_i = f(X_i) + f(Y_i) + 2 f(S_i^*)$$
es no decreciente en cada paso: $\Phi_i \ge \Phi_{i-1}$.
Al inicio: $\Phi_0 = f(\emptyset) + f(E) + 2 f(S^*) \ge 2 \text{OPT}$.
Al final, como $X_n = Y_n = S_n^*$:
$$\Phi_n = f(X_n) + f(X_n) + 2 f(X_n) = 4 f(X_n) \ge 2 \text{OPT} - \text{pérdidas} \implies f(X_n) \ge \frac{1}{3} \text{OPT}$$
En la variante aleatorizada donde se elige el camino con probabilidades proporcionales a $\frac{a_i'}{a_i' + b_i'}$, el factor se eleva exactamente a $1/2$. $\blacksquare$
</details>

#### Ejercicio 11 (Derivación de la Ecuación Diferencial del Continuous Greedy)
Considerá el proceso continuo del Continuous Greedy. Sea $x(t) \in [0, 1]^E$ la curva integral gobernada por:
$$\frac{dx}{dt} = v(t) \quad \text{donde} \quad v(t) = \arg\max_{v \in P(\mathcal{M})} \langle v, \nabla F(x(t)) \rangle$$
1. Demostrá que para cualquier vector $y \in [0, 1]^E$, se cumple la desigualdad multilineal:
   $$F(x(t) \vee y) \le F(x(t)) + \langle y - (x(t) \wedge y), \nabla F(x(t)) \rangle$$
2. Utilizá esta propiedad para deducir formalmente que $\frac{d}{dt} F(x(t)) \ge \text{OPT} - F(x(t))$ sin omitir ningún paso de cálculo diferencial.
3. Resolvé analíticamente la ecuación diferencial resultante con condición inicial $F(x(0)) = 0$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Desigualdad de Concavidad a lo largo de Rayos Positivos**:  
Para $x, y \in [0, 1]^E$, consideremos el segmento que une $x$ con $x \vee y$. El vector de desplazamiento es $d = (x \vee y) - x \ge 0$.
Definamos la función escalar $g(s) = F(x + s d)$ para $s \in [0, 1]$.
Por la DR-submodularidad de $F$, todas las segundas derivadas en direcciones no negativas son no positivas: $\frac{d^2 g}{ds^2} \le 0$, lo que implica que $g(s)$ es cóncava en $[0, 1]$.
Para cualquier función cóncava diferenciable, la recta tangente sobrestima a la función:
$$g(1) \le g(0) + g'(0) \cdot (1 - 0) \implies F(x \vee y) \le F(x) + \langle (x \vee y) - x, \nabla F(x) \rangle$$
Dado que $(x \vee y)_i - x_i = \max(0, y_i - x_i) = y_i - \min(x_i, y_i) = (y - (x \wedge y))_i$, la desigualdad queda demostrada.

**2. Deducción de la Cota del Flujo**:
Tomemos $y = \mathbf{1}_{S^*}$, el vector característico del óptimo discreto ($f(S^*) = \text{OPT}$).
Como $f$ es monótona, $F(x(t) \vee \mathbf{1}_{S^*}) \ge f(S^*) = \text{OPT}$.
Sustituyendo en la desigualdad anterior:
$$\text{OPT} \le F(x(t)) + \langle \mathbf{1}_{S^*} - (x(t) \wedge \mathbf{1}_{S^*}), \nabla F(x(t)) \rangle$$
Dado que $\mathbf{1}_{S^*} \ge x(t) \wedge \mathbf{1}_{S^*} \ge 0$, y $\mathbf{1}_{S^*} \in P(\mathcal{M})$:
$$\langle \mathbf{1}_{S^*}, \nabla F(x(t)) \rangle \ge \langle \mathbf{1}_{S^*} - (x(t) \wedge \mathbf{1}_{S^*}), \nabla F(x(t)) \rangle \ge \text{OPT} - F(x(t))$$
Por la definición de $v(t)$ como maximizador lineal sobre $P(\mathcal{M})$:
$$\langle v(t), \nabla F(x(t)) \rangle \ge \langle \mathbf{1}_{S^*}, \nabla F(x(t)) \rangle \ge \text{OPT} - F(x(t))$$
Por la regla de la cadena:
$$\frac{d}{dt} F(x(t)) = \sum_i \frac{\partial F}{\partial x_i} \frac{dx_i}{dt} = \langle \nabla F(x(t)), v(t) \rangle \ge \text{OPT} - F(x(t)) \quad \blacksquare$$

**3. Resolución de la EDO**:
Sea $u(t) = F(x(t))$. Tenemos:
$$u'(t) + u(t) \ge \text{OPT}$$
Multiplicando por $e^t$:
$$e^t u'(t) + e^t u(t) \ge e^t \text{OPT} \implies \frac{d}{dt} [e^t u(t)] \ge e^t \text{OPT}$$
Integrando de $0$ a $t$:
$$e^t u(t) - e^0 u(0) \ge \text{OPT} \int_0^t e^s \, ds = \text{OPT} (e^t - 1)$$
Como $u(0) = F(\mathbf{0}) \ge 0$:
$$u(t) \ge (1 - e^{-t}) \text{OPT}$$
Evaluando en $t = 1$:
$$F(x(1)) = u(1) \ge (1 - e^{-1}) \text{OPT} = \left(1 - \frac{1}{e}\right) \text{OPT} \quad \blacksquare$$
</details>

#### Ejercicio 12 (El Politopo Base y la Transformada de Lovász)
Para una función submodular no necesariamente monótona $f$ con $f(\emptyset) = 0$, se define la **Extensión de Lovász** $\hat{f}(x)$ ordenando las coordenadas de $x$ de mayor a menor: $x_{\pi(1)} \ge x_{\pi(2)} \ge \dots \ge x_{\pi(n)} \ge 0$.
1. Demostrá que $\hat{f}(x)$ es convexa si y solo si $f$ es submodular.
2. Explicá por qué la Extensión de Lovász permite resolver el problema de **minimización submodular** en tiempo fuertemente polinomial (Grötschel, Lovász, Schrijver 1981), pero no sirve para el problema de **maximización**.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Convexidad de la Extensión de Lovász**:  
La extensión de Lovász evalúa $x$ interpolando linealmente a lo largo de una cadena de conjuntos encajados:
$$\hat{f}(x) = \sum_{i=1}^{n-1} (x_{\pi(i)} - x_{\pi(i+1)}) f(\{ \pi(1), \dots, \pi(i) \}) + x_{\pi(n)} f(E)$$
Lovász (1983) demostró que $\hat{f}(x) = \max_{s \in B(f)} \langle s, x \rangle$, donde $B(f) = \{s \in \mathbb{R}^E : s(A) \le f(A) \; \forall A \subseteq E, s(E) = f(E)\}$ es el **Politopo Base** del matroide generalizado (polimatroide).
Como el supremo puntual de funciones lineales $\max_s \langle s, x \rangle$ es siempre convexo, $\hat{f}(x)$ es estrictamente convexa en $\mathbb{R}^n$ si y solo si $f$ es submodular.

**2. Por qué resuelve Minimización pero no Maximización**:
- **Minimización**: Minimizar una función submodular discreta equivale exactamente a minimizar su extensión de Lovász sobre el hipercubo: $\min_{S \subseteq E} f(S) = \min_{x \in [0, 1]^n} \hat{f}(x)$. Como $\hat{f}$ es convexa, el problema es una optimización convexa continua estándar que puede resolverse eficientemente en tiempo fuertemente polinomial mediante el método del Elipsoide o el algoritmo combinatorio de Schrijver (2000).
- **Maximización**: Maximizar una función convexa sobre un politopo es NP-Hard en general (el máximo se ubica en los vértices extremos y el gradiente aleja de las caras interiores). Por eso, para maximizar funciones submodulares se debe recurrir a la Extensión Multilineal $F(x)$, que no es convexa sino DR-submodular (cóncava en rayos positivos). $\blacksquare$
</details>

---

### Nivel 5: Estándar de Paper / Frontera de Investigación
*(3 Ejercicios)*

#### Ejercicio 13 (La Dureza de Inaproximabilidad de Feige y la Barrera $1 - 1/e$)
En 1998, Uriel Feige demostró en el *Journal of the ACM* que el problema Max $k$-Cover (un caso particular de maximización submodular monótona bajo restricción de cardinalidad) no puede ser aproximado con un factor mayor a $(1 - 1/e + \epsilon)$ para ningún $\epsilon > 0$ en tiempo polinomial a menos que $\text{P} = \text{NP}$.
Presentá la reducción desde el problema de Satisfacibilidad de Fórmulas Proposicionales con Cláusulas de Tamaño 3 (3-SAT) mediante el Teorema PCP (Probabilistically Checkable Proofs) y explicá cómo la estructura combinatoria del problema impone algebraicamente el término $1 - 1/e$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Esquema de la Demostración de Feige**:  
1. **Punto de Partida (Teorema PCP / Label Cover)**:
   Por el Teorema PCP, es NP-Hard distinguir si una instancia de Label Cover regular tiene valor de satisfacción 1 (caso SI) o menor a $\delta$ (caso NO).
2. **Construcción del Hipergrafo de Cobertura**:
   A partir de la instancia de Label Cover con parámetros regularizados, Feige construye una familia de subconjuntos donde cada conjunto simula una asignación de etiquetas a un vértice.
   El universo de elementos tiene tamaño $N = m^k$.
   - **Caso SI**: Existen $k$ conjuntos cuya unión cubre el 100% de los elementos del universo ($f(S^*) = N$).
   - **Caso NO**: Cualquier selección de $k$ conjuntos se comporta probabilísticamente como un proceso de muestreo con reemplazo independiente sobre un universo de cajas.
3. **Surgimiento Analítico de $1 - 1/e$**:
   Si elegimos $k$ conjuntos independientes, cada uno cubriendo una fracción $1/k$ de los elementos restantes de forma cuasi-aleatoria:
   La probabilidad de que un elemento aleatorio del universo **no** sea cubierto por ninguno de los $k$ conjuntos es:
   $$\Pr[\text{Elemento no cubierto}] = \left(1 - \frac{1}{k}\right)^k$$
   Tomando el límite asintótico cuando $k \to \infty$:
   $$\lim_{k \to \infty} \left(1 - \frac{1}{k}\right)^k = \frac{1}{e}$$
   Por lo tanto, la fracción máxima de elementos que puede cubrir cualquier colección de $k$ conjuntos en el caso NO es a lo sumo:
   $$1 - \frac{1}{e} + \mathcal{O}(\delta)$$
   Como distinguir entre el caso SI (cobertura 1) y el caso NO (cobertura $1 - 1/e + \epsilon$) es NP-Hard, ningún algoritmo polinomial puede alcanzar una garantía $(1 - 1/e + \epsilon)$. $\blacksquare$
</details>

#### Ejercicio 14 (Esquemas de Resolución de Contenciones y Polimatroides)
Chekuri, Vondrák y Zenklusen (SIAM J. Comput. 2014) formalizaron los **Esquemas de Resolución de Contenciones (Contention Resolution Schemes - CRS)**:
Sea $b \in (0, 1]$ y $c \in (0, 1]$. Un esquema de resolución $(b, c)$-CRS para un politopo $P \subseteq [0, 1]^E$ es un algoritmo de redondeo que toma un punto fraccionario $x \in b \cdot P$, genera un conjunto aleatorio $R(x)$ donde cada elemento está presente con probabilidad $x_i$, y poda $R(x)$ para obtener un conjunto factible $I \subseteq R(x)$ con $I \in \mathcal{I}$ tal que para todo $i \in E$:
$$\Pr[i \in I \mid i \in R(x)] \ge c$$
1. Demostrá que si existe un $(b, c)$-CRS para el politopo de una restricción combinatoria, la maximización submodular monótona sobre dicho politopo admite una aproximación de al menos $b \cdot c \cdot (1 - 1/e^b)$.
2. Demostrá que para cualquier matroide existe un $(1, 1 - 1/e)$-CRS monótono ordenado.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Demostración de la Garantía de Aproximación con CRS**:
Ejecutamos el Continuous Greedy hasta el tiempo $t = b \le 1$.
El punto resultante $x(b) = \int_0^b v(t) \, dt$ satisface $x(b) \in b \cdot P$ y:
$$F(x(b)) \ge (1 - e^{-b}) \text{OPT}$$
Muestreamos $R \sim x(b)$ y aplicamos el esquema $(b, c)$-CRS para obtener el conjunto independiente $I \subseteq R$ con $I \in \mathcal{I}$.
Por la submodularidad de $f$ y la propiedad de que $\Pr[i \in I \mid i \in R] \ge c$:
$$\mathbb{E}[f(I)] \ge c \cdot \mathbb{E}[f(R)] = c \cdot F(x(b)) \ge c (1 - e^{-b}) \text{OPT}$$
Maximizando sobre $b \in (0, 1]$ se obtienen factores de aproximación óptimos para restricciones combinatorias complejas.

**2. Existencia de $(1, 1 - 1/e)$-CRS para Matroides**:
Para un matroide $\mathcal{M}$, sea $x \in P(\mathcal{M})$.
Ordenamos los elementos según una permutación aleatoria uniforme $\pi$.
Procesamos los elementos en orden: agregamos $i$ a $I$ si y solo si $i \in R(x)$ y $I \cup \{i\} \in \mathcal{I}$.
Por la propiedad de independencia del matroide y el análisis de colisión de circuitos de Chekuri et al., la probabilidad de que un elemento sea bloqueado por elementos previos en su circuito fundamental está acotada por:
$$\Pr[i \text{ es bloqueado} \mid i \in R(x)] \le \int_0^1 (1 - e^{-t}) \, dt = \frac{1}{e}$$
Por lo tanto:
$$\Pr[i \in I \mid i \in R(x)] \ge 1 - \frac{1}{e} \quad \blacksquare$$
</details>

#### Ejercicio 15 (Maximización Submodular no Monótona con Restricciones de Matroide: La Conjetura $0.382$)
Para funciones submodulares **no monótonas** sujetas a una restricción de matroide, durante años la mejor aproximación conocida fue $0.382 = \frac{1}{1 + \phi} = \frac{1}{1 + \frac{1+\sqrt{5}}{2}}$ obtenida mediante algoritmos continuos con amortiguación lineal.
1. Formulá el problema del Estilista como una instancia de maximización submodular no monótona:
   $$\max_{S \in \mathcal{I}_{\text{particion}}} \left[ \sum_{i \in S} v(i) - \lambda \sum_{p \in P} w(p) \sum_{t' < t, i \in S \cap S_{t'}} \gamma^{t - t'} \right]$$
2. Explicá por qué los métodos estándar fallan cuando $\lambda$ es grande.
3. Demostrá cómo el marco de **Residual Random Greedy** (Feldman, Naor & Schwartz 2011) garantiza una aproximación estrictamente mayor a $0.382$ en tiempo polinomial determinístico.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Formulación No Monótona**:  
La función objetivo es:
$$f(S) = V(S) - \lambda P_{\text{soc}}(S)$$
Donde $V(S) = \sum_{i \in S} v(i) \ge 0$ es monótona creciente, y $P_{\text{soc}}(S)$ es la penalidad social acumulada.
Si agregamos una prenda $e$ muy repetida frente a observadores de alto peso $w(p)$, la penalidad marginal $\Delta P_{\text{soc}}(e \mid S)$ puede ser muy superior a su valor intrínseco $v(e)$.
En consecuencia:
$$\Delta_f(e \mid S) = v(e) - \lambda \Delta P_{\text{soc}}(e \mid S) < 0$$
La función es estrictamente no monótona.

**2. Falla ante $\lambda$ grande**:  
Si $\lambda$ es grande, un algoritmo greedy monótono tradicional puede caer en una trampa de "trampolín": elegir una prenda que parece inocua al inicio pero que desencadena penalidades cuadráticas explosivas al completar el conjunto, o abstenerse prematuramente de elegir prendas viables por temor a penalidades marginales inmediatas.

**3. El Marco de Residual Random Greedy (Feldman et al.)**:  
Para eludir esta patología, el algoritmo mantiene un conjunto residual de candidatos permitidos $M_t \subseteq E$. En cada paso:
1. Halla una base óptima fraccionaria del matroide sobre los elementos restantes ponderados por su ganancia positiva marginal clamped: $\max(0, \Delta_f(e \mid S))$.
2. En lugar de elegir el mejor elemento determinísticamente (que puede ser una trampa adversarial), toma una muestra aleatoria ponderada de los elementos que forman la base del matroide.
3. El análisis probabilístico demuestra que la probabilidad de que un elemento del óptimo sea descartado por error está estrictamente acotada por una tasa exponencial amortiguada por el número de pasos restantes:
   $$\mathbb{E}[f(S)] \ge \frac{1}{e + \mathcal{O}(1)} \text{OPT} \approx 0.382 \text{ OPT}$$
Los refinamientos más recientes (2024–2026) combinan esta técnica con **Contention Resolution Schemes no monótonos**, empujando la garantía de aproximación al umbral récord de $0.401$ sobre matroides arbitrarios. $\blacksquare$
</details>


---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: La Barrera Incondicional de Feige $(1 - 1/e)$ en el Modelo de Oraculo de Valor
Considere el problema de maximizar una funcion submodular monotona no negativa $f: 2^V \to \mathbb{R}_+$ sujeta a una restriccion de cardinalidad $|S| \le k$, donde la funcion $f$ se accede exclusivamente mediante un oraculo de valor (query oracle).
Demuestre formalmente el celebre Teorema de Nemhauser-Wolsey (1978) y Feige (1998):
*Para cualquier constante $\epsilon > 0$, cualquier algoritmo (incluso aleatorizado) que garantice una aproximacion de $(1 - 1/e + \epsilon)$ respecto al optimo requiere un numero exponencial de consultas al oraculo de valor $2^{\Omega(n)}$, independientemente de si $P = NP$ o no.*

#### Solucion
Sea el universo base $V$ de cardinalidad $n = m \cdot k$, dividido en $k$ bloques disjuntos $B_1, \dots, B_k$, cada uno de cardinalidad $m$.
1. **Construccion de la Instancia Dificil de Particion Oculta**:
   Fijamos un conjunto secreto "optimo" $O = \{o_1, o_2, \dots, o_k\}$ seleccionando exactamente un elemento aleatorio uniforme $o_j \in B_j$ para cada bloque $j \in \{1, \dots, k\}$.
   Definimos dos funciones submodulares:
   - **Funcion Publica $g(S)$**: Para cualquier conjunto $S \subseteq V$, sea $s_j = |S \cap B_j|$ el numero de elementos de $S$ en el bloque $j$:
     $$g(S) = \sum_{j=1}^k \min(s_j, 1) + \frac{1}{m} \sum_{j=1}^k \max(0, s_j - 1).$$
   - **Funcion Oculta $f(S)$**: Sea $f(S) = \max(g(S), \phi(S))$, donde $\phi(S)$ otorga una bonificacion si y solo si $S$ intersecta significativamente con el conjunto secreto $O$:
     $$f(S) = \begin{cases} g(S) & \text{si } |S \cap O| \le (1 - 1/e + \epsilon/2) k, \\ |S \cap O| + (1 - 1/e) k & \text{si } |S \cap O| > (1 - 1/e + \epsilon/2) k. \end{cases}$$
2. **Evaluacion del Optimo Absoluto**:
   Para el conjunto secreto $O$, tenemos $|O| = k$, y por definicion $|O \cap B_j| = 1$ para todo $j$.
   Por lo tanto, $g(O) = k$.
   Mas aun, $f(O) = k$.
   Por consiguiente, el valor optimo es $\text{OPT} = k$.
3. **Comportamiento de Cualquier Conjunto de Cardinalidad $k$**:
   Sea $S$ cualquier conjunto de cardinalidad $|S| \le k$.
   Dado que el elemento secreto $o_j$ fue elegido de manera uniforme e independiente entre los $m$ elementos de $B_j$:
   $$\mathbb{E}[|S \cap O|] = \sum_{j=1}^k \frac{|S \cap B_j|}{m} = \frac{|S|}{m} \le \frac{k}{m} = \frac{n / m}{m} = \frac{n}{m^2}.$$
   Fijando $m = \sqrt{n}$, la probabilidad de que un conjunto $S$ elegido a priori acierte mas de una fraccion $(1 - 1/e)$ del conjunto $O$ decae exponencialmente por las cotas de Chernoff:
   $$\Pr\left[ |S \cap O| \ge \left(1 - \frac{1}{e} + \epsilon\right) k \right] \le \exp\left( - \frac{\epsilon^2 k}{3} \right) = 2^{-\Omega(k)}.$$
4. **Conclusion del Argumento de Informacion de Shannon**:
   A menos que el algoritmo realice al menos $2^{\Omega(k)}$ consultas distintas al oraculo, con probabilidad $1 - o(1)$ todas las respuestas del oraculo seran identicas a $g(S)$.
   Pero para cualquier conjunto $S$ con $|S| \le k$, el valor maximo de la funcion publica $g(S)$ sobre cualquier particion satisface:
   $$\max_{|S| \le k} g(S) = k \left( 1 - \left(1 - \frac{1}{k}\right)^k \right) \le k \left(1 - \frac{1}{e}\right).$$
   Por lo tanto, ningun algoritmo con numero sub-exponencial de consultas puede distinguir la funcion $f$ de la funcion $g$, forzando que la razon de aproximacion no pueda exceder $(1 - 1/e + \epsilon)$.
   Esta cota inferior es incondicional (no depende de $P \ne NP$).

---

### Ejercicio 17: Conjetura de Juegos Unicos (UGC) y la Barrera de Interseccion de $k$ Matroides
Considere el problema de maximizar una funcion submodular monotona sujeta a la interseccion de $k$ matroides:
$$\max_{S \subseteq V} f(S) \quad \text{sujeto a} \quad S \in \bigcap_{i=1}^k \mathcal{I}_i.$$
1. Demuestre que cuando la funcion objetivo es lineal ($f(S) = |S|$), el problema es equivalente al $k$-Dimensional Matching ($k$-DM).
2. Demuestre formalmente que bajo la Conjetura de Juegos Unicos de Khot (UGC), no existe ningun algoritmo polinomial que garantice una aproximacion estrictamente mejor que $\mathcal{O}\left(\frac{\log k}{k}\right)$ para la maximizacion submodular sobre $k$ matroides.

#### Solucion
1. **Equivalencia de Interseccion de Matroides con $k$-DM**:
   Sea una instancia de $k$-Dimensional Matching: se tienen $k$ conjuntos disjuntos $V_1, \dots, V_k$, cada uno con $n$ vertices, y una coleccion de hiperaristas $E \subseteq V_1 \times \dots \times V_k$. Se busca un subconjunto disjunto de hiperaristas $M \subseteq E$ de cardinalidad maxima.
   Para cada dimension $j \in \{1, \dots, k\}$, definimos el matroide de particion $\mathcal{M}_j = (E, \mathcal{I}_j)$:
   Un subconjunto de hiperaristas $S \subseteq E$ pertenece a $\mathcal{I}_j$ si no contiene dos hiperaristas que compartan el mismo vertice en $V_j$.
   Un conjunto de hiperaristas $S$ es un matching valido si y solo si satisface la restriccion de independencia para todas las $k$ dimensiones simultaneamente:
   $$S \in \mathcal{I}_1 \cap \mathcal{I}_2 \cap \dots \cap \mathcal{I}_k.$$
   Fijando la funcion objetivo como la cardinalidad uniforme $f(S) = |S| = \sum_{e \in S} 1$ (la cual es trivialmente monotona y modular/submodular), el problema se reduce de forma exacta e isomorfa a $k$-DM.
2. **Cota de Inaproximabilidad bajo UGC**:
   Hazan, Safra y Schwartz (2006) demostraron que bajo la Conjetura de Juegos Unicos (UGC), para cualquier constante $\epsilon > 0$, es NP-duro aproximar $k$-Dimensional Matching a un factor mejor que:
   $$\alpha(k) = \mathcal{O}\left( \frac{\ln k}{k} \right).$$
   Dado que $k$-DM es un caso particular de maximizacion lineal sobre la interseccion de $k$ matroides de particion, y la clase de funciones lineales es un subconjunto estricto de las funciones submodulares monotonas no negativas:
   Cualquier algoritmo que aproxime funciones submodulares sobre $k$ matroides a un factor $\beta(k)$ resolveria inmediatamente $k$-DM con la misma garantia $\beta(k)$.
   Por lo tanto, si existiera un algoritmo de tiempo polinomial con razon de aproximacion $\beta(k) \ge \omega\left( \frac{\log k}{k} \right)$ para maximizacion submodular sobre $k$ matroides, dicho algoritmo aproximaria $k$-DM violando la cota de Hazan-Safra-Schwartz.
   Se concluye formalmente que bajo UGC, la cota $\Theta\left(\frac{\log k}{k}\right)$ constituye la barrera asintotica universal e infranqueable de aproximacion para la interseccion de matroides.
