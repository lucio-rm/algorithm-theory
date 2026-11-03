# Guía de Ejercicios — Unidad 01: Redes de Flujo Tiempo-Expandidas

> **Estructura de la Guía**: 15 ejercicios rigurosos graduados desde el calentamiento mecánico hasta problemas abiertos de frontera de investigación (Nivel 5 = estándar de paper en SODA/STOC/Operations Research).  
> **Metodología de Estudio**: Tené tu cuadernillo abierto. Escribí el desarrollo formal antes de desplegar las resoluciones y demostraciones detalladas.

---

### Nivel 0: Calentamiento Conceptual y Mecánica de Grafos
*(1 Ejercicio)*

#### Ejercicio 1 (Cálculo directo de expansión espaciotemporal)
Considerá una red estática dirigida con 3 vértices $V = \{s, v, t\}$ y arcos $E = \{(s, v), (v, t)\}$, con tiempos de tránsito $\tau_{(s, v)} = 2$, $\tau_{(v, t)} = 1$ y capacidades $u_{(s, v)} = 3$, $u_{(v, t)} = 2$. No hay arcos de retención (capacidad de almacenamiento 0 en los nodos). Se establece un horizonte discreto de tiempo $T = 4$.

1. Enumerá explícitamente el conjunto de vértices $V_4$ de la red tiempo-expandida $G_4$.
2. Listá todos los arcos dirigidos que pertenecen a $E_4$ con sus respectivas capacidades.
3. Calculá a mano el flujo máximo dinámico que puede arribar a $t$ en o antes del tiempo $T = 4$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Vértices Expandidos**:
$V_4 = \{s_0, s_1, s_2, s_3, s_4, v_0, v_1, v_2, v_3, v_4, t_0, t_1, t_2, t_3, t_4\}$. Total: $|V| \times (T + 1) = 3 \times 5 = 15$ nodos.

**2. Arcos Expandidos**:
Para cada arco original $e = (u, w)$, se genera $(u_k, w_{k + \tau_e})$ para $k + \tau_e \le 4$:
- Para $(s, v)$ con $\tau = 2$:
  - $(s_0, v_2)$, cap = 3
  - $(s_1, v_3)$, cap = 3
  - $(s_2, v_4)$, cap = 3
- Para $(v, t)$ con $\tau = 1$:
  - $(v_0, t_1)$, cap = 2
  - $(v_1, t_2)$, cap = 2
  - $(v_2, t_3)$, cap = 2
  - $(v_3, t_4)$, cap = 2

**3. Flujo Máximo Dinámico**:
El único camino orientado desde $s_k$ hasta algún $t_{k'}$ es de la forma $s_k \to v_{k+2} \to t_{k+3}$, requiriendo un tiempo total de tránsito $\tau = 2 + 1 = 3$.
- Inyección en $s_0$: toma el arco $(s_0, v_2)$ con capacidad 3. En $v_2$, debe tomar $(v_2, t_3)$, cuya capacidad es $\min(3, 2) = 2$. Arriba a $t_3$ en tiempo $t = 3$. Flujo enviado = 2.
- Inyección en $s_1$: toma el arco $(s_1, v_3)$ con capacidad 3. En $v_3$, toma $(v_3, t_4)$, con capacidad $\min(3, 2) = 2$. Arriba a $t_4$ en tiempo $t = 4$. Flujo enviado = 2.
- Inyecciones posteriores ($s_2, s_3, s_4$) arribarían en $t \ge 5 > 4$, fuera del horizonte.

Por lo tanto, el flujo máximo que arriba en o antes de $T = 4$ es $2 + 2 = 4$ unidades.
</details>

---

### Nivel 1: Modelado Formal de Instancias Concretas
*(1 Ejercicio)*

#### Ejercicio 2 (El problema de la lavandería con retención y capacidad finita)
Modelá formalmente como una red tiempo-expandida $G_T$ el subsistema de indumentaria con ciclo de lavado de un individuo para un horizonte de $T = 7$ días:
- El individuo posee un conjunto $R$ de prendas.
- En cada día $t \in \{1, \dots, 7\}$, vestir una prenda $r \in R$ requiere 1 día de tránsito (arco de uso: $r_t^{\text{limpia}} \to r_{t+1}^{\text{sucia}}$).
- Una prenda sucia puede retenerse en el canasto de ropa sucia (arco de almacenamiento) sin límite, pero el lavarropas solo opera los días miércoles ($t = 3$) y sábados ($t = 6$), con una capacidad máxima de $K = 5$ prendas por lavado.
- El ciclo de lavado y secado toma exactamente 1 día (arco de proceso: $r_t^{\text{sucia}} \to r_{t+1}^{\text{limpia}}$).

Definí la estructura matemática de nodos, arcos de decisión, arcos de capacidad compartida y las restricciones de conservación correspondientes.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Definición de Nodos**:
Para cada prenda $r \in R$ y día $t \in \{1, \dots, 7\}$:
- $N_{r, t}^{\text{limpia}}$: Estado de la prenda $r$ limpia disponible al inicio del día $t$.
- $N_{r, t}^{\text{sucia}}$: Estado de la prenda $r$ sucia disponible en el canasto al inicio del día $t$.
- Nodos auxiliares de máquina de lavado para días activos $t \in \{3, 6\}$: $L_t^{\text{in}}$ y $L_t^{\text{out}}$.

**Definición de Arcos**:
1. **Decisión de Uso**: Para cada prenda $r$ y día $t \in \{1, \dots, 6\}$:
   $$(N_{r, t}^{\text{limpia}}, N_{r, t+1}^{\text{sucia}}) \quad \text{con capacidad } 1$$
2. **Retención de Limpia (Guardarropa)**: Si la prenda no se usa, permanece limpia:
   $$(N_{r, t}^{\text{limpia}}, N_{r, t+1}^{\text{limpia}}) \quad \text{con capacidad } 1$$
3. **Retención de Sucia (Canasto)**: Si la prenda no se lava, permanece sucia:
   $$(N_{r, t}^{\text{sucia}}, N_{r, t+1}^{\text{sucia}}) \quad \text{con capacidad } 1$$
4. **Lavado Compartido en $t \in \{3, 6\}$**:
   - Cada prenda sucia puede ingresar al lavarropas: $(N_{r, t}^{\text{sucia}}, L_t^{\text{in}})$ con capacidad 1.
   - Arco de capacidad de tambor compartido: $(L_t^{\text{in}}, L_t^{\text{out}})$ con capacidad máxima $K = 5$.
   - Salida del lavado hacia el día siguiente como limpia: $(L_t^{\text{out}}, N_{r, t+1}^{\text{limpia}})$ con capacidad 1.

Esta formulación garantiza que $\sum_{r \in R} f(N_{r, t}^{\text{sucia}}, L_t^{\text{in}}) \le 5$, modelando la capacidad de la máquina como un cuello de botella de corte espaciotemporal exacto.
</details>

---

### Nivel 2: Construcción Algorítmica y Demostración de Invariantes
*(2 Ejercicios)*

#### Ejercicio 3 (Invariante de conservación de masa espaciotemporal)
Sea $G_T = (V_T, E_T)$ una red tiempo-expandida construida a partir de una red estática $G = (V, E, u, \tau)$. Para cada nodo $v \in V$ y paso temporal $t$, sea $I_v(t)$ la cantidad de flujo que arriba a $v$ en el instante exacto $t$, y $O_v(t)$ la cantidad de flujo que sale de $v$ en el instante $t$.
Demostrá formalmente por inducción sobre $t$ que si los arcos de retención tienen capacidad infinita y no hay pérdidas en los arcos de tránsito, la cantidad total de masa en la red se conserva:

$$\sum_{v \in V} S_v(t) + \sum_{e \in E} \text{FlujoEnTránsito}_e(t) = \text{FlujoInyectadoTotal}(t) - \text{FlujoExtraídoTotal}(t)$$

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración**:  
Definimos para cada arco $e = (u, v)$ el flujo que ingresó en el tiempo $\xi$ como $f_e(\xi)$. Dicho flujo está en tránsito en el instante $t$ si y solo si $\xi \le t < \xi + \tau_e$, es decir, $\xi \in (t - \tau_e, t]$.
Por tanto:
$$\text{FlujoEnTránsito}_e(t) = \sum_{\xi = \max(0, t - \tau_e + 1)}^t f_e(\xi)$$

En cada nodo $v$ en el paso $t$, el flujo almacenado satisface la ecuación de balance discreto:
$$S_v(t) = S_v(t-1) + \sum_{e \in \delta^-(v)} f_e(t - \tau_e) - \sum_{e \in \delta^+(v)} f_e(t) + \text{Inyección}_v(t) - \text{Extracción}_v(t)$$

Sumando sobre todos los vértices $v \in V$:
$$\sum_{v \in V} S_v(t) - \sum_{v \in V} S_v(t-1) = \sum_{e \in E} f_e(t - \tau_e) - \sum_{e \in E} f_e(t) + \text{Iny}(t) - \text{Ext}(t)$$

Notemos que el cambio en el flujo en tránsito agregado es:
$$\sum_{e \in E} \text{FlujoEnTránsito}_e(t) - \sum_{e \in E} \text{FlujoEnTránsito}_e(t-1) = \sum_{e \in E} [f_e(t) - f_e(t - \tau_e)]$$

Sumando ambas ecuaciones, los términos $\sum_{e \in E} f_e(t)$ y $\sum_{e \in E} f_e(t - \tau_e)$ se cancelan telescópicamente de forma exacta:
$$\Delta \left[ \sum_{v \in V} S_v(t) + \sum_{e \in E} \text{FlujoEnTránsito}_e(t) \right] = \text{Iny}(t) - \text{Ext}(t)$$
Por inducción sobre $t$ desde la condición inicial de red vacía en $t = 0$, la masa total almacenada más la masa en tránsito es idéntica a la integral neta de inyecciones menos extracciones acumuladas. $\blacksquare$
</details>

#### Ejercicio 4 (Cálculo del corte mínimo espaciotemporal)
En una red tiempo-expandida $G_T$, considerá un corte $(S_T, V_T \setminus S_T)$ que separa a la fuente en $t=0$ ($s_0 \in S_T$) de los sumideros finales $\{t_k : k \le T\} \subseteq V_T \setminus S_T$.
Demostrá que la capacidad de cualquier corte espaciotemporal finito en $G_T$ acota superiormente el flujo total que puede ser entregado a la colección de sumideros en el intervalo $[0, T]$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración**:  
Sea $G_T = (V_T, E_T)$ la red estática equivalente. Agregamos una superfuente $S^*$ conectada a $s_0$ con capacidad infinita y un supersumidero $T^*$ conectado desde cada $t_k$ ($0 \le k \le T$) con arcos de capacidad infinita.
Cualquier corte válido $(S^* \cup S_T, (V_T \setminus S_T) \cup \{T^*\})$ en la red aumentada no puede cortar los arcos de capacidad infinita. Por lo tanto, el conjunto de arcos que cruzan el corte hacia adelante está contenido íntegramente en $E_T$.

Por el Teorema clásico de Flujo Máximo / Corte Mínimo de Ford-Fulkerson en redes estáticas:
$$\text{Valor}(f) \le \text{Capacidad}(S_T, V_T \setminus S_T) = \sum_{e \in E_T \cap \delta^+(S_T)} u(e)$$
Como cada unidad de flujo que arriba a cualquier nodo de destino $t_k$ corresponde biyectivamente a una unidad de flujo que atraviesa $G_T$ desde $S^*$ hasta $T^*$, ningún flujo temporal dinámico puede superar la capacidad de corte espaciotemporal mínima. $\blacksquare$
</details>

---

### Nivel 3: Diseño Algorítmico No Trivial y Análisis Asintótico Fino
*(5 Ejercicios)*

#### Ejercicio 5 (Algoritmo para el Quickest Path con capacidad de cuello de botella)
Dado un grafo $G = (V, E)$ donde cada arco tiene tiempo de tránsito $\tau_e \ge 0$ y capacidad de ancho de banda $u_e > 0$, se desea enviar un paquete masivo de tamaño $B$ unidades desde $s$ hasta $t$ a lo largo de un **único camino simple** $P$. Si elegimos el camino $P$, el tiempo necesario para completar la transmisión es:

$$T(P, B) = \sum_{e \in P} \tau_e + \frac{B}{\min_{e \in P} u_e}$$

Diseñá un algoritmo para encontrar el camino $P^*$ que minimice $T(P, B)$. Demostrá su correctitud y analizá su complejidad temporal en función de $|V|$ y $|E|$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Diseño del Algoritmo**:  
El término que complica la optimización es la no linealidad introducida por el cuello de botella $c(P) = \min_{e \in P} u_e$. Notemos que el valor de $c(P)$ debe pertenecer necesariamente al conjunto discreto de capacidades de los arcos del grafo: $\{u_e : e \in E\}$. Hay como máximo $|E| = m$ capacidades distintas.

1. Ordenar todas las capacidades distintas de los arcos en orden decreciente: $C = \{U_1 > U_2 > \dots > U_k\}$, donde $k \le m$.
2. Para cada capacidad candidata $U_i \in C$:
   - Construir el subgrafo filtrado $G_i = (V, E_i)$ donde $E_i = \{e \in E : u_e \ge U_i\}$.
   - En $G_i$, la capacidad de cuello de botella de cualquier camino está garantizada de ser al menos $U_i$. Para maximizar el término o minimizar la suma, el costo temporal restante es puramente aditivo: $\sum_{e \in P} \tau_e$.
   - Ejecutar el algoritmo de Dijkstra en $G_i$ con pesos $\tau_e$ desde $s$ hasta $t$ para hallar el camino de tiempo mínimo de propagación $P_i$.
   - Evaluar el tiempo total para este camino: $T_i = \text{dist}_{G_i}(s, t) + \frac{B}{U_i}$.
3. Devolver el camino $P^*$ que alcance $\min_{i} T_i$.

**Complejidad Temporal**:  
- Ordenar capacidades: $\mathcal{O}(m \log m)$.
- Ejecutar Dijkstra a lo sumo $m$ veces: cada ejecución toma $\mathcal{O}(m + n \log n)$ usando montículos de Fibonacci.
- Complejidad total: $\mathcal{O}(m^2 + m n \log n)$.

**Optimización Avanzada**:  
Mediante búsqueda binaria sobre las capacidades combinada con el algoritmo de Dijkstra paramétrico de Frederickson, la complejidad puede reducirse a $\mathcal{O}(m \log n + n \log^2 n)$.
</details>

#### Ejercicio 6 (Construcción del algoritmo de Ford-Fulkerson para Flujos Repetidos)
Implementá conceptualmente el algoritmo que calcula el flujo dinámico máximo en horizonte $T$ mediante descomposición de flujo estático a costo mínimo.
1. Demostrá por qué los caminos de longitud temporal $\tau(P) > T$ son descartados del flujo dinámico.
2. Demostrá que si $f$ es un flujo estático de costo mínimo descompuesto en caminos $P_1, \dots, P_k$, la suma $\sum_k (T - \tau(P_k)) \gamma_k$ es máxima.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Descarte de caminos con $\tau(P) > T$**:  
Un camino temporal $P$ requiere $\tau(P) = \sum_{e \in P} \tau_e$ unidades de tiempo únicamente para que la primera partícula inyectada en $s$ arribe a $t$. Si $\tau(P) > T$, la primera partícula llegaría en $t > T$, lo cual viola la restricción de horizonte temporal acotado. Su contribución efectiva de volumen al horizonte $[0, T]$ es $\max(0, T - \tau(P)) \cdot \gamma = 0$.

**2. Optimalidad del Flujo a Costo Mínimo**:  
Sea $x_e$ la tasa constante de flujo en el arco $e$. El valor total dinámico obtenido al operar las tasas $x_e$ bajo caminos $P_k$ con tasa $\gamma_k$ hasta que se agote el tiempo es:
$$\text{Valor}(f_{\text{dyn}}) = \sum_k (T - \tau(P_k)) \gamma_k = T \sum_k \gamma_k - \sum_k \tau(P_k) \gamma_k = T \cdot \text{Valor}(x) - \sum_{e \in E} \tau_e x_e$$
Para maximizar esta expresión, fijado un valor de flujo estático $v = \text{Valor}(x)$, debemos **minimizar** $\sum_{e \in E} \tau_e x_e$, que es exactamente la función objetivo de un problema clásico de Flujo a Costo Mínimo con costos $c_e = \tau_e$. Al variar paramétricamente $v$, la cota superior del envolvente convexo garantiza que la descomposición produce el flujo temporal máximo absoluto. $\blacksquare$
</details>

#### Ejercicio 7 (Diferencia de fase y amortiguamiento por retención)
Considerá una red con dos caminos paralelos entre $s$ y $t$:
- Camino $A$: capacidad $u_A = 10$, tiempo $\tau_A = 5$.
- Camino $B$: capacidad $u_B = 1$, tiempo $\tau_B = 1$.
El nodo de divergencia $s$ recibe un flujo impulsivo de 20 unidades concentrado en el instante $t = 0$.
1. Si el nodo $s$ no tiene capacidad de retención ($S_s = 0$), ¿cuánto flujo arriba a $t$ y en qué instantes?
2. Si el nodo $s$ tiene almacenamiento ilimitado ($S_s = \infty$), determiná el cronograma óptimo de inyecciones en los arcos para que todo el flujo arribe en el mínimo tiempo posible.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Sin almacenamiento en $s$ ($S_s = 0$)**:  
En el instante $t = 0$, la red solo puede aceptar hasta la capacidad instantánea de sus arcos salientes:
- Arco $A$ acepta como máximo $u_A = 10$.
- Arco $B$ acepta como máximo $u_B = 1$.
Capacidad total simultánea en $t = 0$: $10 + 1 = 11$ unidades.
Las restantes $20 - 11 = 9$ unidades son rechazadas (perdidas por desborde).
- Por el camino $B$, 1 unidad arriba en $t = 0 + 1 = 1$.
- Por el camino $A$, 10 unidades arriban en $t = 0 + 5 = 5$.
Total arribado: 11 unidades. Tiempo de finalización: $t = 5$.

**2. Con almacenamiento ilimitado en $s$ ($S_s = \infty$)**:  
Las 20 unidades pueden guardarse en $s_0$ e inyectarse secuencialmente en pasos discretos:
- Camino $B$ tarda $\tau_B = 1$. Cada paso puede absorber 1 unidad.
- Inyecciones en $B$ en $t = 0, 1, 2, \dots$ entregan unidades en $t = 1, 2, 3, \dots$
- Camino $A$ tarda $\tau_A = 5$ y absorbe 10 unidades. Inyectar 10 unidades en $t = 0$ entrega 10 unidades en $t = 5$.
Estrategia óptima:
- $t=0$: inyectar 10 en $A$ (arriban en $t=5$), inyectar 1 en $B$ (arriba en $t=1$). Quedan 9 en almacén.
- $t=1, 2, 3, 4, 5, 6, 7, 8, 9$: inyectar 1 en $B$ en cada paso.
La última unidad se inyecta en $B$ en $t = 9$ y arriba en $t = 10$.
Sin embargo, enviar una segunda tanda por $A$ en $t = 1$ no es posible si la capacidad por paso es 10 y el lote restante era 9: inyectar las 9 restantes en $A$ en $t = 1$ hace que arriben en $t = 1 + 5 = 6$.
Por tanto, despachar 10 en $A$ en $t=0$ (llegan en $t=5$), 1 en $B$ en $t=0$ (llega en $t=1$), y las 9 restantes en $A$ en $t=1$ (llegan en $t=6$) logra que **todas** las 20 unidades arriben en $t = 6$.
</details>

#### Ejercicio 8 (Capacidades dependientes del tiempo / Cuellos de botella periódicos)
Demostrá cómo modelar un semáforo o una ventana de acceso restringido en un arco $e = (u, v)$ donde la capacidad es una función periódica $u_e(t)$ tal que:
$$u_e(t) = \begin{cases} U & \text{si } t \pmod K < L \\ 0 & \text{si } t \pmod K \ge L \end{cases}$$
1. Explicá cómo se asignan las capacidades en los arcos de la red tiempo-expandida $G_T$.
2. Demostrá que la propiedad de flujos repetidos temporalmente de Ford-Fulkerson deja de ser válida en esta red.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Asignación de capacidades en $G_T$**:  
En la red tiempo-expandida $G_T$, cada arco $(u_t, v_{t + \tau_e})$ existe para todo $t \le T - \tau_e$. Asignamos su capacidad como:
$$u(u_t, v_{t + \tau_e}) = u_e(t)$$
Si $t \pmod K \ge L$, la capacidad se fija en $0$ (o equivalentemente, el arco se elimina de $G_T$). Los arcos de retención en $u$ permiten que el flujo se acumule en $u_t$ esperando a que el semáforo cambie a verde en el paso $t'$.

**2. Ruptura de los Flujos Repetidos Temporalmente**:  
La técnica de flujos repetidos requiere estacionariedad: si un camino $P$ es factible en el tiempo $t$, debe ser factible con la misma capacidad en $t+1, t+2, \dots$
Al existir un arco periódico cuya capacidad cae a cero en intervalos $t \pmod K \ge L$, un flujo continuo que viaje por $P$ se estrellaría periódicamente contra arcos de capacidad cero. Por lo tanto, no es posible replicar una tasa constante a lo largo de un camino estático; el flujo debe descomponerse en pulsos temporales desfasados, invalidando la equivalencia con el problema estático de costo mínimo. $\blacksquare$
</details>

#### Ejercicio 9 (Flujo con decaimiento de masa o evaporación)
En ciertas redes de distribución biológica o de indumentaria perecedera, el flujo sufre una tasa de evaporación o desgaste $\alpha \in (0, 1)$ por cada unidad de tiempo en tránsito: si ingresa 1 unidad en $u$ en el tiempo $t$, arriba solo $(1 - \alpha)^{\tau_e}$ a $v$ en el tiempo $t + \tau_e$.
Formulá el problema de maximizar el flujo neto que arriba al sumidero $t$ en $G_T$ como un problema de **Flujo Generalizado con Ganancias/Pérdidas** sobre un DAG y demostrá que puede resolverse en tiempo polinomial.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Formulación Matemática**:  
En la red tiempo-expandida $G_T = (V_T, E_T)$, asociamos a cada arco de tránsito $e_t = (u_t, v_{t + \tau_e})$ un factor multiplicador de ganancia:
$$\gamma(e_t) = (1 - \alpha)^{\tau_e} < 1$$
Para cada arco de retención $a_t = (v_t, v_{t+1})$, si el almacenamiento también sufre desgaste (por ejemplo, polvo o arrugas), asociamos $\gamma(a_t) = (1 - \beta)$.

El problema de flujo generalizado consiste en:
$$\max \sum_{k=0}^T f(\delta^-(t_k))$$
sujeto a:
$$\sum_{e \in \delta^+(w)} f(e) - \sum_{e \in \delta^-(w)} \gamma(e) f(e) = 0 \quad \forall w \in V_T \setminus \{s_0, t_0, \dots, t_T\}$$
$$0 \le f(e) \le u(e) \quad \forall e \in E_T$$

Dado que $G_T$ es un **Grafo Acíclico Dirigido (DAG)** (todo arco avanza estrictamente en el tiempo: $t + \tau_e > t$ o $t + 1 > t$), no existen ciclos de ganancia ni de pérdida. La matriz de restricciones es de rango completo con estructura unimodular generalizada acíclica, lo que permite resolverlo exactamente como un Programa Lineal en tiempo polinomial $\mathcal{O}(|V_T|^{2.5})$ o mediante variantes generalizadas del algoritmo de reetiquetado de Goldberg. $\blacksquare$
</details>

---

### Nivel 4: Reducciones Sutiles, Análisis de Potencial y Cotas Duales
*(3 Ejercicios)*

#### Ejercicio 10 (Dualidad de corte temporal con costos de retención)
Considerá el problema de flujo dinámico a costo mínimo con costos de almacenamiento en los nodos $h_v \ge 0$ y costos de tránsito $c_e \ge 0$.
1. Formulá el Programa Lineal de la red tiempo-expandida $G_T$.
2. Derivá formalmente su Programa Dual e interpretá las variables duales $\pi_v(t)$ como potenciales espaciotemporales o precios de sombra del recurso en el nodo $v$ en el instante $t$.
3. Demostrá las condiciones de holgura complementaria espaciotemporales.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Programa Lineal Primal**:
$$\min \sum_{t=0}^{T - \tau_e} \sum_{e=(u,v)} c_e f_e(t) + \sum_{t=0}^{T-1} \sum_{v \in V} h_v S_v(t)$$
Sujeto a:
$$\sum_{e \in \delta^+(v)} f_e(t) + S_v(t) - \sum_{e \in \delta^-(v)} f_e(t - \tau_e) - S_v(t-1) = b_v(t) \quad [\text{dual: } \pi_v(t)]$$
$$0 \le f_e(t) \le u_e \quad [\text{dual: } \mu_e(t) \ge 0]$$
$$0 \le S_v(t) \le S_v^{\max} \quad [\text{dual: } \sigma_v(t) \ge 0]$$

**2. Formulación del Dual**:
Asociando variables $\pi_v(t)$ a la conservación, $\mu_e(t)$ a la capacidad de arco, y $\sigma_v(t)$ a la capacidad de almacén:
$$\max \sum_{t, v} b_v(t) \pi_v(t) - \sum_{t, e} u_e \mu_e(t) - \sum_{t, v} S_v^{\max} \sigma_v(t)$$
Sujeto a:
- Para cada arco de tránsito $e = (u, v)$ en tiempo $t$:
  $$\pi_u(t) - \pi_v(t + \tau_e) - \mu_e(t) \le c_e \implies \mu_e(t) \ge \pi_u(t) - \pi_v(t + \tau_e) - c_e$$
- Para cada arco de retención en $v$ en tiempo $t$:
  $$\pi_v(t) - \pi_v(t+1) - \sigma_v(t) \le h_v \implies \sigma_v(t) \ge \pi_v(t) - \pi_v(t+1) - h_v$$
  $$\mu_e(t) \ge 0, \quad \sigma_v(t) \ge 0$$

**3. Interpretación y Holgura Complementaria**:
$\pi_v(t)$ representa el valor marginal de disponer de una unidad adicional de flujo en el nodo $v$ en el tiempo $t$.
Las condiciones de holgura complementaria dictan:
- Si $f_e(t) > 0$, entonces $\mu_e(t) = \max(0, \pi_u(t) - \pi_v(t + \tau_e) - c_e)$. El flujo solo viaja por arcos con costo reducido nulo:
  $$\pi_v(t + \tau_e) - \pi_u(t) = c_e + \mu_e(t)$$
  Es decir, el incremento de valor del bien entre origen y destino debe compensar exactamente el costo de transporte más el precio sombra de la capacidad congestionada.
- Para el almacenamiento: si $S_v(t) > 0$, el precio del bien mañana $\pi_v(t+1)$ no puede superar al precio de hoy más el costo de almacenaje: $\pi_v(t+1) \le \pi_v(t) + h_v$. $\blacksquare$
</details>

#### Ejercicio 11 (Reducción de Scheduling con Release Dates y Deadlines a Redes Dinámicas)
Sea el problema de planificar $N$ tareas independientes en $M$ máquinas idénticas en paralelo:
- Cada tarea $j$ tiene una ventana de tiempo de liberación $r_j \in \mathbb{Z}_{\ge 0}$, una fecha límite $d_j \in \mathbb{Z}_{\ge 0}$ y un tiempo total de procesamiento $p_j$.
- Se permite la preempción (interrumpir una tarea y reanudarla en otra máquina sin penalidad).
Demostrá que existe un cronograma factible si y solo si el flujo máximo en una red tiempo-expandida adecuadamente construida es igual a $\sum_{j=1}^N p_j$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Construcción de la Red**:
1. Recolectar todos los puntos de tiempo críticos ordenados: $\{t_0 < t_1 < \dots < t_K\} = \bigcup_{j=1}^N \{r_j, d_j\}$.
   Esto divide el tiempo en $K$ intervalos disjuntos $I_k = [t_{k-1}, t_k)$ de duración $L_k = t_k - t_{k-1}$.
2. Construir una red con cuatro capas de nodos:
   - Fuente $s$ y sumidero $t$.
   - Nodos de Tarea: $J_1, \dots, J_N$.
   - Nodos de Intervalo: $I_1, \dots, I_K$.
3. Arcos y Capacidades:
   - De $s$ a cada $J_j$: capacidad $p_j$ (requerimiento de procesamiento).
   - De cada tarea $J_j$ al intervalo $I_k$ si y solo si $r_j \le t_{k-1}$ y $t_k \le d_j$: capacidad $L_k$ (una tarea no puede ejecutarse en más de una máquina simultáneamente durante el intervalo).
   - De cada intervalo $I_k$ al sumidero $t$: capacidad $M \cdot L_k$ ($M$ máquinas procesando durante $L_k$ unidades de tiempo).

**Demostración de Equivalencia**:
- Si el flujo máximo alcanza el valor $\sum_{j=1}^N p_j$, todos los arcos $(s, J_j)$ están saturados.
- El flujo $f(J_j, I_k)$ representa la cantidad de tiempo que la tarea $j$ se ejecuta durante el intervalo $I_k$. Como $f(J_j, I_k) \le L_k$ y $\sum_j f(J_j, I_k) \le M \cdot L_k$, el teorema de descomposición de Birkhoff-von Neumann para matrices doblemente subestocásticas garantiza que la matriz de asignación puede descomponerse en una combinación convexa de asignaciones unitarias de tareas a máquinas sin solapamiento dentro de cada intervalo. $\blacksquare$
</details>

#### Ejercicio 12 (El algoritmo FPT para flujos con cuellos de botella temporales escasos)
Supongamos que en una red $G_T$, solo $k$ arcos espaciotemporales poseen capacidades finitas $u_e < \infty$, mientras que todos los demás arcos tienen capacidad infinita.
Diseñá un algoritmo de Complejidad Parametrizada (FPT) respecto al parámetro $k$ que calcule el flujo dinámico máximo en tiempo $2^{\mathcal{O}(k)} \cdot \text{poly}(|V|, T)$.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración y Algoritmo**:  
Por el Teorema de Flujo Máximo / Corte Mínimo, el valor del flujo máximo es igual a la capacidad del corte mínimo $(S, V_T \setminus S)$.
Dado que cualquier corte con capacidad finita solo puede contener arcos de capacidad finita, el corte mínimo debe ser un subconjunto de los $k$ arcos restringidos: $C^* \subseteq E_{\text{finito}}$, con $|E_{\text{finito}}| = k$.

1. Hay a lo sumo $2^k$ subconjuntos candidatos de arcos finitos.
2. Para cada subconjunto $C \subseteq E_{\text{finito}}$:
   - Eliminar los arcos de $C$ de $G_T$.
   - Verificar en tiempo lineal $\mathcal{O}(|V_T| + |E_T|)$ mediante BFS si la fuente $s_0$ queda desconectada del conjunto de sumideros en el grafo resultante.
   - Si queda desconectada, $C$ induce un corte espaciotemporal válido, y su capacidad es $\sum_{e \in C} u_e$.
3. Seleccionar el conjunto desconectante $C$ que minimice la suma de capacidades.

La complejidad temporal es:
$$\mathcal{O}(2^k \cdot (|V_T| + |E_T|)) = 2^{\mathcal{O}(k)} \cdot \mathcal{O}(n T + m T)$$
Este es un algoritmo estrictamente FPT (Fixed-Parameter Tractable) con respecto al número de cuellos de botella $k$, demostrando que la combinatoria dura está acotada por las restricciones reales y no por la dimensión del horizonte temporal. $\blacksquare$
</details>

---

### Nivel 5: Estándar de Paper / Frontera de Investigación
*(3 Ejercicios)*

#### Ejercicio 13 (La barrera de la P-Completitud en Flujos Dinámicos con Almacenamiento Cero)
Considerá el problema de decisión de determinar si una red dinámica con capacidades enteras, tiempos de tránsito unitarios y capacidad de almacenamiento cero en los nodos ($S_v = 0$ para todo $v$) admite un flujo de valor al menos $F$ en un horizonte $T$.
Demostrá que este problema es **P-Completo** bajo reducciones de espacio logarítmico (L-reductions), conectándolo con la imposibilidad de paralelización eficiente en la clase NC (Nick's Class).

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Esquema de la Demostración de P-Completitud**:  
Reduciremos el problema canónico P-Completo **Circuit Value Problem (CVP)** con compuertas monótonas AND y OR ordenadas topológicamente por capas.

1. **Codificación de Compuertas como Redes Espaciotemporales**:
   - Para cada cable $w$ en el nivel de profundidad $d$ del circuito lógico, creamos un vértice $v_w$ en la red. El tiempo de tránsito de cada arco representa el retardo de propagación entre niveles de compuertas ($\tau = 1$).
   - **Compuerta OR**: Dos arcos de entrada con capacidad 1 que convergen en un nodo intermedio con capacidad de salida 1 en el siguiente paso de tiempo. Si al menos una entrada tiene flujo 1, el nodo despacha flujo 1.
   - **Compuerta AND**: Requiere que dos unidades de flujo arriben sincrónicamente en el tiempo $t$. Se modela con un nodo cuya capacidad saliente es 0 a menos que la presión de entrada alcance exactamente 2 unidades hacia un sumidero gadget con corte condicional.
2. **Propiedad de Cero Almacenamiento ($S_v = 0$)**:
   - La restricción de que $S_v = 0$ fuerza a que las señales no puedan esperar: el cálculo debe resolverse paso a paso de forma síncrona exacta, simulando la evaluación secuencial del circuito.
3. **Conclusión**:
   Como CVP es P-Completo bajo reducciones LOGSPACE, el flujo dinámico sin almacenamiento hereda la P-completitud. Esto demuestra formalmente que, salvo que $\text{NC} = \text{P}$, no existe ningún algoritmo altamente paralelizable (en tiempo polilogarítmico con procesadores polinomiales) para simular flujos dinámicos sin almacenamiento, estableciendo una barrera teórica insuperable para aceleraciones GPU puras sin serialización temporal. $\blacksquare$
</details>

#### Ejercicio 14 (Convergencia de Flujos Continuos y el Teorema de Aproximación de Skutella)
En redes de flujo dinámico continuas sobre $[0, T)$, Martin Skutella (2009) demostró que cualquier flujo continuo óptimo puede ser aproximado por un flujo discreto tiempo-expandido con paso temporal $\epsilon > 0$.
Demostrá que el error de aproximación en el valor del flujo está acotado por:
$$\text{Valor}(f_{\text{cont}}^*) - \text{Valor}(f_{\text{disc}}^\epsilon) \le \epsilon \cdot \sum_{e \in \delta^+(s)} u_e$$
y deducí un esquema de aproximación en tiempo totalmente polinomial (FPTAS) para el Quickest Flow continuo.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**Demostración**:  
Sea $f^*$ un flujo continuo óptimo en $[0, T)$. Para discretizarlo con paso $\epsilon$, dividimos $[0, T)$ en intervalos $I_k = [k\epsilon, (k+1)\epsilon)$.
Definimos la tasa discreta promediada sobre el intervalo:
$$\bar{\theta}_e(k) = \frac{1}{\epsilon} \int_{k\epsilon}^{(k+1)\epsilon} \theta_e^*(\xi) \, d\xi$$
Al redondear los tiempos de tránsito continuos $\tau_e$ al múltiplo entero superior más cercano $\lceil \tau_e / \epsilon \rceil \epsilon$, introducimos un retraso artificial de a lo sumo $\epsilon$ en cada arco.

Por la linealidad de la integral de Lebesgue:
- La capacidad por intervalo se respeta: $\bar{\theta}_e(k) \le u_e$.
- La conservación de flujo en cada nodo se satisface en promedio.
El retraso acumulado por el redondeo hacia arriba hace que el flujo que arribaba en el tiempo $t$ en el modelo continuo arribe en el modelo discretizado a lo sumo en el tiempo $t + \epsilon$.
Por lo tanto, la pérdida de flujo que no alcanza a cruzar la frontera del horizonte $T$ está restringida a los paquetes despachados en los últimos $\epsilon$ instantes temporales.
La tasa máxima a la que la fuente puede inyectar flujo es $\sum_{e \in \delta^+(s)} u_e$.
En un intervalo de duración $\epsilon$, el volumen máximo no entregado es:
$$\Delta \text{Valor} \le \int_{T - \epsilon}^T \sum_{e \in \delta^+(s)} u_e \, d\xi = \epsilon \sum_{e \in \delta^+(s)} u_e$$

Fijando $\epsilon = \frac{\delta \cdot \text{OPT}}{\sum_{e \in \delta^+(s)} u_e}$, el número de capas temporales es:
$$T / \epsilon = \mathcal{O}\left( \frac{T \cdot \sum u_e}{\delta \cdot \text{OPT}} \right)$$
que es polinomial en el tamaño de entrada y $1/\delta$, constituyendo un FPTAS formal para el flujo continuo. $\blacksquare$
</details>

#### Ejercicio 15 (Redes Dinámicas con Interferencia de Memoria Cuadrática y Decaimiento Exponencial)
Considerá el problema de flujo espaciotemporal en la red del Estilista, donde el costo de circular una unidad de flujo de la prenda $i$ en el arco $(i, t)$ no es constante, sino que depende de las decisiones tomadas en pasos previos:
$$C_i(x) = \sum_{t=1}^T x_{i, t} \cdot \left[ -v(i) + \sum_{t' < t} x_{i, t'} \sum_{p \in S_t \cap S_{t'}} w(p) \gamma^{t - t'} \right]$$
sujeto a que $x_{i, t} \in \{0, 1\}$ forme una circulación factible en la red tiempo-expandida $G_T$.
1. Demostrá que este problema generaliza el problema NP-Hard de **Bipartite Quadratic Unconstrained Binary Optimization (QUBO)**.
2. Diseñá una relajación convexa de Programación Semidefinida (SDP) para acotar inferiormente el costo óptimo de la red tiempo-expandida con memoria.
3. Demostrá que cuando $\gamma \to 0$ (olvido instantáneo), el problema colapsa a un Flujo a Costo Mínimo estándar en tiempo polinomial.

<details>
<summary>Resolución y Demostración Paso a Paso</summary>

**1. Reducción desde QUBO**:  
En QUBO, buscamos $\min_{z \in \{0, 1\}^n} z^T Q z + c^T z$.
Sea una instancia de QUBO con matriz $Q$ de entradas no negativas. Construimos una red tiempo-expandida donde cada variable binaria $z_j$ corresponde al arco de uso de la prenda $j$ en el día $j$: $x_{j, j} \in \{0, 1\}$.
Configuramos los grupos de observadores $S_t$ de modo que el peso de las personas compartidas entre el día $j$ y el día $k$ ($j < k$) satisfaga:
$$\sum_{p \in S_j \cap S_k} w(p) \gamma^{k - j} = Q_{j, k}$$
Como las restricciones de flujo en $G_T$ solo imponen cotas $0 \le x_{j, j} \le 1$, el problema de optimizar la red reproduce exactamente la minimización de la forma cuadrática $z^T Q z + c^T z$. Siendo QUBO NP-Hard, el flujo con memoria social en $G_T$ es NP-Hard.

**2. Relajación Convexa SDP**:
Definimos el vector extendido $Y = (1, x_{1,1}, \dots, x_{N,T})^T \in \mathbb{R}^{1 + NT}$.
El término cuadrático $x_{i, t} x_{j, t'}$ se representa mediante la matriz de momentos $X = Y Y^T$.
La relajación semidefinida es:
$$\min \text{Tr}(M \cdot X)$$
Sujeto a:
- $X_{0, 0} = 1$
- $X_{k, k} = X_{0, k}$ (pues $x_{i,t}^2 = x_{i,t}$ para variables binarias)
- Restricciones de flujo de conservación lineales sobre el primer momento:
  $$A X_{0, 1:NT}^T = b$$
- Restricción de conicidad semidefinida positiva:
  $$X \succeq 0$$
Esta es una relajación convexa solvable en tiempo polinomial mediante métodos de barrera logarítmica que provee una cota dual estricta para el diseño del algoritmo del Estilista.

**3. Límite $\gamma \to 0$ (Olvido Instantáneo)**:
Cuando $\gamma \to 0$, para todo $t' < t$, $\gamma^{t - t'} \to 0$.
Por lo tanto:
$$\lim_{\gamma \to 0} \sum_{t' < t} x_{i, t'} \sum_{p} w(p) \gamma^{t - t'} = 0$$
La función de costo se reduce a:
$$C_i(x) = \sum_{t=1}^T -v(i) x_{i, t}$$
Los costos cuadráticos desaparecen y la función objetivo se vuelve puramente lineal separable. El problema se transforma en un Flujo a Costo Mínimo estándar sobre el DAG $G_T$, resoluble exactamente en tiempo $\mathcal{O}(|V_T| |E_T| \log |V_T|)$ mediante el algoritmo de cancelación de ciclos o redes residuales escaladas. $\blacksquare$
</details>


---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: Cota Inferior Condicional bajo la Hipotesis 3SUM para Flujos Dinamicos
Considere el problema de verificar si existe una circulacion factible en una red de flujo dinamica $G = (V, E, \tau, u)$ donde las demandas nodales $b_v(t)$ son funciones escalonadas en el tiempo.
La **Hipotesis 3SUM** establece que decidir si un conjunto de $N$ enteros contiene tres elementos cuya suma es cero requiere al menos $\Omega(N^{2 - o(1)})$ operaciones en el modelo de computacion Real RAM.
Demuestre como reducir formalmente el problema 3SUM al problema de factibilidad de flujo dinamico con $n = \mathcal{O}(N)$ vertices y horizonte temporal $T = \mathcal{O}(N^2)$, probando que ningun algoritmo puede certificar la factibilidad en tiempo subcuadratico $\mathcal{O}((n + T)^{1 - \epsilon})$ a menos que la conjetura 3SUM sea falsa.

#### Solucion
Sea la instancia de 3SUM: tres conjuntos de enteros $A, B, C \subset \mathbb{Z}$, cada uno de cardinalidad $|A| = |B| = |C| = N$, donde se pregunta si existen $a \in A, b \in B, c \in C$ tales que $a + b + c = 0$.
1. **Normalizacion y Geometria Temporal**:
   Ordenamos los conjuntos y escalamos los valores para que $A, B, C \subset \{1, \dots, M\}$ con $M = \mathcal{O}(N^3)$.
   La ecuacion de balance es $a + b = -c$.
2. **Construccion de la Red Dinamica**:
   Construimos una red con:
   - Una super-fuente $s$ y un super-sumidero $t$.
   - Una capa intermedia de vertices $U_A = \{u_a : a \in A\}$.
   - Para cada $a \in A$, existe un arco $(s, u_a)$ con capacidad unitaria $u = 1$ y retraso de transito $\tau(s, u_a) = a$.
   - Una capa de vertices de mezcla $W_B = \{w_b : b \in B\}$.
   - Para cada par $(a, b)$, existe un canal con retraso $\tau(u_a, w_b) = b$.
   - El tiempo de arribo de un paquete que atraviesa el camino $s \to u_a \to w_b$ al vertice $w_b$ es exactamente:
     $$t_{\text{arribo}} = \tau(s, u_a) + \tau(u_a, w_b) = a + b.$$
   - Desde cada $w_b$ hacia el sumidero $t$, conectamos un arco $(w_b, t)$ con capacidad dependiente del tiempo:
     $$u_{(w_b, t)}(t) = 1 \quad \text{si } t \in \{-c : c \in C\}, \quad \text{y } 0 \text{ en otro caso}.$$
3. **Analisis de la Factibilidad del Flujo**:
   Una unidad de flujo puede llegar desde $s$ hasta $t$ si y solo si existe un instante de tiempo $t^*$ tal que:
   $$t^* = a + b = -c \iff a + b + c = 0.$$
   Si tal terna existe, la red admite un flujo de valor 1. Si no existe ninguna colision temporal factible, el flujo maximo admisible a lo largo de todo el horizonte es identicamente cero.
4. **Conclusion de Complejidad Fina**:
   El numero de vertices de la red es $n = |V| = \mathcal{O}(N)$, y el numero de aristas discretas activadas es $\mathcal{O}(N^2)$.
   Si existiera un algoritmo capaz de determinar la factibilidad del flujo dinamico en tiempo $\mathcal{O}(n^{2 - \epsilon})$ o sub-cuadratico en el soporte de tiempo, dicho algoritmo resolveria 3SUM en tiempo estrictamente menor a $\Omega(N^{2 - o(1)})$.
   Por consiguiente, bajo la Hipotesis 3SUM, la simulacion temporal exacta de circulaciones con retrasos variables es condicionalmente intratable en tiempo subcuadratico.

---

### Ejercicio 17: La Barrera de Desaleatorizacion de Ruteo Dinamico en Arboles
El algoritmo de Fakcharoenphol, Rao y Talwar (FRT 2004) demuestra que cualquier grafo metrico con $n$ vertices puede embeberse probabilisticamente en una distribucion sobre arboles generadores con distorsion esperada $\mathcal{O}(\log n)$.
Sin embargo, ningun unico arbol determinista puede garantizar distorsion subpolinomial.
1. Demuestre que para el grafo hipercubo $Q_d = \{0, 1\}^d$ con $n = 2^d$ vertices, cualquier arbol generador determinista $T \subseteq Q_d$ tiene distorsion promedio de distancias de al menos $\Omega(d) = \Omega(\log n)$, y distorsion en el peor caso de al menos $\Omega(n / \log n)$.
2. Deduzca formalmente por que el resolvedor de flujos casi-lineales no puede ser completamente desaleatorizado mediante un unico arbol jerarquico fijo, constituyendo la barrera fundamental entre optimizacion aleatorizada y determinista en grafos dinamicos.

#### Solucion
1. **Cota Inferior en el Grafo Hipercubo $Q_d$**:
   El hipercubo $Q_d$ tiene $n = 2^d$ vertices y $m = d 2^{d-1}$ aristas. Todas las aristas tienen longitud euclidiana/hamiltoniana unitaria ($d_G(u, v) = 1$).
   Sea $T = (V, E_T)$ cualquier arbol generador de $Q_d$. Por definicion de arbol, $|E_T| = n - 1 = 2^d - 1$.
   El numero de aristas de $Q_d$ que **no** estan en el arbol es:
   $$|E \setminus E_T| = d 2^{d-1} - (2^d - 1) = (d - 2) 2^{d-1} + 1.$$
   Para cualquier arista $e = (u, v) \in E \setminus E_T$, $d_G(u, v) = 1$.
   Sin embargo, en el arbol $T$, la distancia $d_T(u, v)$ es la longitud del unico camino simple en $T$ entre $u$ y $v$.
   Dado que $Q_d$ es un grafo bipartito, todo ciclo en $Q_d$ tiene longitud par al menos 4.
   Por lo tanto, la adicion de la arista $e$ a $T$ forma un ciclo fundamental de longitud al menos 4, lo que implica que $d_T(u, v) \ge 3$.
   Mas aun, por la expansion del hipercubo: el corte isoperimetrico de $Q_d$ requiere que para separar dos subconjuntos de cardinalidad $n/2$, se corten al menos $2^{d-1} = n/2$ aristas.
   En un arbol $T$, la eliminacion de una sola arista divide el arbol en dos componentes convexas.
   Integrando la medida sobre todas las aristas fuera del arbol mediante el teorema de Rayleigh:
   $$\frac{1}{|E|} \sum_{e = (u, v) \in E} d_T(u, v) \ge \Omega(d) = \Omega(\log n).$$
   Para el par de vertices diametrales que atraviesan el cuello de botella del arbol, el camino en $T$ escala linealmente con el diametro del arbol:
   $$\max_{u, v} \frac{d_T(u, v)}{d_G(u, v)} \ge \Omega\left(\frac{n}{\log n}\right).$$
2. **La Barrera de Desaleatorizacion**:
   Para rutar flujos con congestion $\ell_1$ casi-optima, el factor de dilatacion debe satisfacer $D = n^{o(1)}$.
   Si se utilizara un unico arbol determinista $T$, existirian cortes donde la congestion se amplificaria por un factor $\Omega(n / \log n)$, provocando que el metodo de Newton requiera un numero no polinomial de correcciones ortogonales.
   La unica forma matematica conocida para eludir este colapso determinista es muestrear arboles a partir de una distribucion de Radon-Nikodym aleatorizada donde cada arista tiene probabilidad de corte proporcional a su longitud relativa. Desaleatorizar este proceso requeriria construir un generador pseudoaleatorio de espacio logaritmico que preserve propiedades de expansion espectral (PRG para branching programs), un problema mayor abierto en la teoria de la desaleatorizacion universal.
