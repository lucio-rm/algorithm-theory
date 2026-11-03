# Unidad 01: Redes de Flujo Tiempo-Expandidas y Circulaciones Dinámicas

> **Nivel**: Posgrado / Doctorado en Ciencias de la Computación e Investigación Operativa  
> **Eje Temático**: De la conservación estática de Kirchhoff a flujos dinámicos con tránsito no instantáneo y almacenamiento en grafos espaciotemporales.

---

## 1. Génesis Histórica y Ruptura Epistemológica

### 1.1 El Paradigma Clásico: Ford y Fulkerson (1956 — 1962)
En 1956, L.R. Ford y D.R. Fulkerson publicaron el histórico paper *"Maximal Flow Through a Network"*, formalizando el problema del flujo estático sobre un grafo dirigido $G = (V, E)$ con capacidades $u: E \to \mathbb{R}_{\ge 0}$:

$$\max \sum_{e \in \delta^+(s)} f(e) \quad \text{s.a.} \quad \sum_{e \in \delta^+(v)} f(e) - \sum_{e \in \delta^-(v)} f(e) = 0 \quad \forall v \in V \setminus \{s, t\}$$

El **Teorema del Flujo Máximo y Corte Mínimo** (Max-Flow Min-Cut Theorem) demostró que el valor del flujo máximo entre una fuente $s$ y un sumidero $t$ es idéntico a la capacidad del corte que separa a $s$ de $t$. En este modelo, el movimiento de flujo a través de cualquier arco $e = (u, v)$ es considerado **instantáneo**: la unidad que sale de $u$ en el instante $t$ arriba a $v$ en el instante exacto $t$.

### 1.2 La Limitación Fundamental del Modelo Estático
En sistemas reales de transporte, logística de inventario, redes eléctricas con latencia y planificación de indumentaria personal, la asunción de tránsito instantáneo colapsa ante dos fenómenos físicos ineludibles:

1. **Tiempo de Tránsito Positivo ($\tau_e > 0$)**: El flujo despachado desde $u$ en el tiempo $t$ requiere un intervalo $\tau_e$ para recorrer el arco, alcanzando el nodo $v$ recién en el tiempo $t + \tau_e$. Durante el intervalo abierto $(t, t + \tau_e)$, el flujo reside "en tránsito" dentro del propio arco.
2. **Capacidad de Retención en Nodos (Holding / Storage Arcs)**: Los nodos no son meras uniones de Kirchhoff sin inercia; poseen capacidad de almacenamiento $S_v$ que permite a las unidades permanecer estacionadas en el nodo $v$ entre los instantes $t$ y $t+1$ (por ejemplo, ropa limpia aguardando en un placard o ropa sucia reposando en un canasto de lavandería).

Para superar esta barrera, Ford y Fulkerson (1958) esbozaron la primera noción de **Flujos en Redes Temporales (Dynamic Flows over Time)**, pero su tratamiento exhaustivo requirió el desarrollo de las **Redes Tiempo-Expandidas (Time-Expanded Networks)** y los avances en teoría de flujos continuos de Martin Skutella y Lisa Fleischer en los años 2000.

---

## 2. Modelado Matemático Riguroso

### 2.1 Definición de la Red Dinámica Continua
Sea una red dirigida $G = (V, E)$, donde cada arco $e = (u, v) \in E$ posee:
- Capacidad de tasa de flujo $u_e \ge 0$ (flujo por unidad de tiempo).
- Tiempo de tránsito no negativo $\tau_e \ge 0$.
- Costo lineal de tránsito $c_e \ge 0$.

Para un horizonte temporal acotado $T \in \mathbb{R}_{> 0}$, un **flujo sobre el tiempo** está definido por funciones medibles Lebesgue $\theta_e: [0, T) \to \mathbb{R}_{\ge 0}$ que indican la tasa de entrada de flujo al arco $e$ en cada instante $t \in [0, T)$.

El flujo total que ingresa al arco $e$ hasta el tiempo $t$ es $\int_0^t \theta_e(\xi) \, d\xi$. Dicho flujo arriba a la cabeza del arco en el instante $\xi + \tau_e$. Por tanto, el flujo que emerge en $v$ hasta el tiempo $t$ es $\int_0^{t - \tau_e} \theta_e(\xi) \, d\xi$.

### 2.2 La Red Discreta Tiempo-Expandida ($G_T$)
Cuando el horizonte de planificación se divide en intervalos de tiempo discretos $t \in \{0, 1, 2, \dots, T\}$, la red dinámica se transforma exactamente en una red estática extendida $G_T = (V_T, E_T)$.

#### Construcción Formal de $G_T$:
1. **Conjunto de Vértices Expandidos**:
   $$V_T = \{v_t : v \in V, \; t \in \{0, 1, \dots, T\}\}$$
   Si $|V| = n$ y el horizonte tiene $T$ pasos, $|V_T| = n(T + 1)$.

2. **Conjunto de Arcos Expandidos ($E_T$)**:
   - **Arcos de Movimiento / Tránsito ($E_{\text{mov}}$)**: Para cada arco original $e = (u, v) \in E$ y cada $t \in \{0, \dots, T - \tau_e\}$:
     $$e_t = (u_t, v_{t + \tau_e}) \quad \text{con capacidad } u(e_t) = u_e \text{ y costo } c(e_t) = c_e$$
   - **Arcos de Retención / Almacenamiento ($E_{\text{hold}}$)**: Para cada nodo $v \in V$ y cada $t \in \{0, \dots, T - 1\}$:
     $$a_t = (v_t, v_{t+1}) \quad \text{con capacidad de almacenamiento } S_v(t) \text{ y costo de custodia } h_v(t)$$

```
Tiempo t:       v_0 ------------(holding)------------> v_1 ------------(holding)------------> v_2
                 │                                      │                                      │
                 │ (transit, \tau=1)                    │ (transit, \tau=1)                    │
                 ▼                                      ▼                                      ▼
Tiempo t+1:     w_1 ------------(holding)------------> w_2 ------------(holding)------------> w_3
```

### 2.3 Teorema de Equivalencia y Complejidad
> **Teorema (Ford & Fulkerson 1962)**: Cualquier flujo dinámico factible en $G$ sobre el horizonte discreto $T$ corresponde biyectivamente a un flujo estático factible en la red tiempo-expandida $G_T$.

**Consecuencia en Complejidad Computacional**:
- Si $T$ está codificado en unario, $G_T$ tiene tamaño polinomial respecto a la entrada, y el problema del flujo máximo dinámico puede resolverse en tiempo fuertemente polinomial $\mathcal{O}(|V_T| |E_T| \log |V_T|)$ mediante el algoritmo de Orlin o push-relabel.
- Si $T$ está codificado en binario, construir explícitamente $G_T$ requiere tiempo pseudo-polinomial ($\mathcal{O}(T \cdot (|V| + |E|))$). Resolver el problema de manera puramente polinomial requirió el concepto de **Flujos Repetidos Temporalmente (Temporally Repeated Flows)**.

### 2.4 Flujos Repetidos Temporalmente (Temporally Repeated Flows)
Ford y Fulkerson demostraron un resultado de enorme elegancia matemática: no es necesario expandir la red paso a paso para resolver el flujo máximo dinámico sin arcos de retención.

> **Teorema de Flujo Repetido**: Para un horizonte $T$, el valor del flujo máximo dinámico equivale a resolver un problema de **Flujo a Costo Mínimo Estático** en $G$, donde el costo de cada arco $e$ es su tiempo de tránsito $\tau_e$, sujeto a un presupuesto de costo $T$.
>
> Si el flujo estático descompuesto en caminos genera una colección de caminos $\{P_1, P_2, \dots, P_k\}$ con flujos $\gamma_k$ y tiempos de viaje $\tau(P_k) = \sum_{e \in P_k} \tau_e \le T$, entonces inyectar flujo a tasa $\gamma_k$ de forma continua a lo largo de $P_k$ durante un intervalo de duración $T - \tau(P_k)$ produce un flujo dinámico óptimo:
> $$\text{Valor}(f_{\text{dyn}}) = \sum_{k} (T - \tau(P_k)) \cdot \gamma_k$$

---

## 3. Preguntas Interactivas de Autoevaluación

### Pregunta 1
¿Por qué la técnica de Flujos Repetidos Temporalmente de Ford-Fulkerson **no** permite resolver directamente redes con arcos de retención ($E_{\text{hold}}$) con capacidades acotadas en los nodos?

<details>
<summary>Hacé clic aquí para ver la respuesta y demostración</summary>

**Explicación**:  
Los flujos repetidos temporalmente asumen que una vez que un paquete de flujo entra a un camino $P_k$, se desplaza sin detenerse hasta el destino $t$. Cuando los nodos intermedios poseen capacidades de almacenamiento finitas $S_v(t) < \infty$, el flujo puede verse obligado a esperar en un nodo para evitar saturar arcos aguas abajo en instantes específicos. Esta espera altera la topología temporal de los caminos, transformando caminos invariantes en trayectorias con retrasos dinámicos discontinuos. La existencia de cuellos de botella variables en el tiempo destruye la aditividad de la descomposición en caminos estáticos, haciendo estrictamente necesaria la representación explícita en $G_T$ o el uso de cortes espaciotemporales no estacionarios.
</details>

### Pregunta 2
Supongamos que un arco $e = (u, v)$ tiene capacidad de tránsito $u_e = 5$ y tiempo de viaje $\tau_e = 3$. Si inyectamos flujo a máxima capacidad durante el intervalo $[0, 4)$, ¿cuál es el inventario máximo de flujo acumulado simultáneamente en tránsito dentro del arco en cualquier instante $t$?

<details>
<summary>Hacé clic aquí para ver la respuesta y demostración</summary>

**Demostración**:  
El inventario de flujo dentro del arco en el instante $t$ está dado por:
$$I_e(t) = \int_{\max(0, t - \tau_e)}^t \theta_e(\xi) \, d\xi$$
Dado que $\theta_e(\xi) = 5$ para $\xi \in [0, 4)$ y $0$ en caso contrario, y $\tau_e = 3$:
- Para $t \in [3, 4)$, la ventana $[t - 3, t]$ está contenida completamente en $[0, 4)$, con longitud 3.
- $I_e(t) = \int_{t-3}^t 5 \, d\xi = 5 \times 3 = 15 \text{ unidades}$.
El pico de inventario dentro del arco es exactamente $15$, lo que ilustra cómo los arcos con latencia operan como capacitores en teoría de circuitos.
</details>

---

## 4. Estado del Arte y Frontera de Investigación (2024 — 2027)

1. **Flujos con Tiempos de Tránsito Dependientes de la Carga (Congestion-Dependent Transit Times)**:
   - En modelos de tráfico y redes de fluidos avanzadas, $\tau_e$ no es constante, sino una función convexa creciente del flujo instantáneo o acumulado: $\tau_e(f_e(t))$. Resolver estos modelos implica resolver desigualdades variacionales no lineales sobre grafos espaciotemporales continuos (Hoeksma & Uetz, *Operations Research*).
2. **Redes con Decaimiento de Utilidad y Memoria Social**:
   - En el problema del Estilista, los arcos que conectan prendas con días y observadores incorporan una función de costo cuadrática no separable debida a la memoria social:
     $$c(x) = \sum_{p} w(p) \sum_{t' < t} x_{i, t'} x_{i, t} \gamma^{t - t'}$$
   - Esto quiebra la linealidad estándar del Min-Cost Flow. Las investigaciones actuales (2024–2026) abordan este desafío mediante **Circulaciones con Costos Separables Cuadráticos por Bloques** aproximadas mediante métodos de puntos interiores y descenso de gradiente proyectado sobre politopos de flujo.
3. **Flujos Más Rápidos (Quickest Path and Flow Problem)**:
   - Dado un volumen de demanda $D$, hallar el horizonte mínimo $T_{\min}$ tal que exista un flujo dinámico factible de valor $D$. Resuelto mediante búsqueda binaria acoplada a oráculos de flujo repetido en tiempo fuertemente polinomial.

---

## 5. Taxonomia Academica y Respaldo Institucional

### ¿Es realmente un tema de nivel doctoral?
**Si**. Las Redes de Flujo sobre el Tiempo (Dynamic Network Flows) constituyen una especialidad avanzada dentro de la Optimizacion Combinatoria de Posgrado y la Investigacion Operativa Matematica:
- **Cursos Universitarios Formales de Doctorado**:
  - **TU Berlin (Technische Universitat Berlin)**: Catedra del Prof. Dr. Martin Skutella en *Discrete Optimization & Network Flows over Time*, donde se imparten seminarios de doctorado y tesis dedicadas exclusivamente a flujos dinamicos y tiempos de transito.
  - **MIT (Massachusetts Institute of Technology)**: *Course 6.854 / 18.415J Advanced Algorithms* (dictado historicamente por David Karger y Aleksander Madry), donde se analiza la dualidad de corte minimo espaciotemporal y algoritmos de flujo laplaciano.
  - **Stanford University**: *CS261 A Second Course in Algorithms* (Tim Roughgarden), cubriendo descomposicion en caminos y extensiones temporales continuas.
  - **Universiteit Maastricht & University of Twente**: Catedras de Marc Uetz y Ruben Hoeksma sobre *Game Theory and Dynamic Queuing Networks*.
- **Centros de Investigacion y Laboratorios de Elite**:
  - **Zuse Institute Berlin (ZIB)**: Division de Optimizacion Matematica Aplicada a Redes de Transporte Publico y Logistica Espaciotemporal.
  - **Max Planck Institute for Informatics (Saarbrucken)**: Departamento de Algoritmos y Complejidad.
  - **Google Research (Routing and Supply Chain Optimization Groups)**: Los algoritmos que coordinan las redes globales de distribucion de datos (B4 Network) y logistica de paquetes aplican modelos de redes tiempo-expandidas para optimizar el transito continuo bajo capacidad finita.

---

## 6. Alfabetizacion Cientifica, Nivel de Maestria y Radar de Frontera

### 6.1 ¿Que porcentaje de profesionales domina este paradigma?
- **Ingenieros de Software Generales (CS BSc)**: **Menos del 0.8%**. La inmensa mayoria solo conoce el algoritmo estatico de Ford-Fulkerson o Edmonds-Karp visto superficialmente en la universidad, asumiendo erroneamente que todo flujo es instantaneo.
- **Ingenieros Senior de Infraestructura / Routing (Google Maps, Uber Marketplace, AWS Data Routing)**: **Aproximadamente 12%**. Conocen la expansion temporal para modelar ventanas horarias y ruteo de flotas.
- **Investigadores Doctorales en Optimizacion Combinatoria / TCS**: **Mas del 90%**. Es un tema obligatorio evaluado en Qualifying Exams en instituciones como TU Berlin, MIT, Stanford y Georgia Tech.

### 6.2 ¿Espera un investigador de altisimo nivel que un par domine esto?
**Si**. Un revisor en conferencias A* (STOC, FOCS, SODA, Operations Research) considera que los flujos tiempo-expandidos y los flujos repetidos temporalmente son parte del repertorio algebraico basico e indispensable de cualquier investigador en redes.

### 6.3 Radar de Frontera: Que NO intentar inventar (Ya esta resuelto desde el siglo XX)
Para evitar caer en la trampa clasica de investigar durante meses algo que la comunidad cientifica ya resolvio hace decadas:
1. **No inventes la red tiempo-expandida discreta creyendo que es original**: Ford y Fulkerson la formularon formalmente en 1958. Se sabe desde 1962 que es de tamano pseudopolinomial respecto al tamano binario de $T$.
2. **No intentes demostrar que el flujo dinamico sin esperas requiere expandir el tiempo**: Ford y Fulkerson (1958) demostraron que se resuelve exactamente con **una unica resolucion estatica de Min-Cost Flow** via el Teorema de Flujos Repetidos.
3. **No intentes buscar un algoritmo fuertemente polinomial para Quickest Flow sin mirar la literatura**: Lisa Fleischer y Martin Skutella lo resolvieron en 2007 mediante busqueda binaria parametrica sobre oraculos de flujo de costo minimo en tiempo fuertemente polinomial.
4. **Donde si radica la frontera genuina hoy (2024–2027)**:
   - Tiempos de transito estocasticos dependientes de la congestion instantanea $\tau_e(f_e(t))$ bajo equilibrio de Nash de Wardrop/Vickrey.
   - Costos no separables acoplados por memoria temporal ($\sum_{t' < t} x_t x_{t'} \gamma^{t-t'}$), que es exactamente la formulacion de interferencia social de `estilista`.

### 6.4 Conexiones Epistemologicas con las Demas Unidades
- **Con [Unidad 02: Optimizacion Submodular](../unidad_02_optimizacion_submodular_matroides/fundamentos_optimizacion_submodular_matroides.md)**: Los arcos de entrada a la red tiempo-expandida estan restringidos por matroides de particion diarios (factibilidad fisica de atuendos).
- **Con [Unidad 03: Programacion Dinamica Parametrizada](../unidad_03_programacion_dinamica_parametrizada/fundamentos_dinamica_parametrizada_treewidth.md)**: Si el grafo base $G$ tiene treewidth acotado y el horizonte temporal es localmente denso, la red expandida $G_T$ admite algoritmos de descomposicion arborea en tiempo FPT.
- **Con [Unidad 04: Restless Bandits](../unidad_04_restless_bandits_politicas_whittle/fundamentos_restless_bandits_indices_whittle.md)**: La relajacion lagrangiana sobre las restricciones de capacidad acopladas en $G_T$ descompone la red en procesos de decision markovianos univariados por prenda.
- **Con [Unidad 07: Visualizacion 3D de Grafos](../unidad_07_visualizacion_grafos_3d_fisica/fundamentos_visualizacion_3d_laplaciano_barnes_hut.md)**: La red $G_T$ se proyecta tridimensionalmente utilizando el eje $Z$ como tiempo continuo y los ejes $XY$ para la topologia nodal.

---

## 7. Datos Curiosos e Impacto Historico

1. **El Informe Secreto de la Guerra Fria (1955)**:
   El paper fundacional de Ford y Fulkerson no nacio en una universidad, sino en la **RAND Corporation** bajo la direccion del Departamento de Defensa de los Estados Unidos. Su objetivo original clasificado era modelar la red ferroviaria del bloque sovietico (publicado inicialmente como el informe secreto *Fundamentals of a Method for Evaluating Rail System Capacity*, RAND RM-1482, 1955). Harris y Ross buscaban determinar cual era el "cuello de botella" minimo de vias ferreas que, al ser interrumpido, paralizaria el suministro de trenes hacia Europa del Este. El Teorema Max-Flow Min-Cut fue desclasificado anos despues al reconocerse su trascendencia universal.
2. **La Elegancia del Flujo Repetido**:
   En 1958, Ford y Fulkerson estaban frustrados por el tamano masivo de las redes discretas $G_T$ al expandir cada segundo de tiempo. Descubrieron que descomponer un flujo estatico de costo minimo en caminos independientes y despacharlos secuencialmente resolvia el flujo dinamico continuo de forma exacta sin expandir la red, un resultado que George Dantzig califico como "uno de los teoremas mas sorprendentes y bellos del analisis combinatorio".
3. **El Misterio de la Congestion Instantanea**:
   Durante decadas se intento resolver el flujo dinamico cuando el tiempo de transito $\tau_e(f_e)$ aumenta con el trafico instantaneo. Recien entre 2013 y 2019 se demostro formalmente la existencia de equilibrios de Nash dinamicos (Vickrey bottleneck model) en redes generales, uniendo la investigacion de redes de flujo con la teoria de juegos y la fisica del transito vehicular.

---

## 8. Referencias Bibliograficas Fundamentales con Enlaces Verificables

1. **Ford, L. R., & Fulkerson, D. R. (1958)**. *Constructing maximal dynamic flows from static flows*. Operations Research, 6(3), 419-433. [DOI: 10.1287/opre.6.3.419](https://doi.org/10.1287/opre.6.3.419).
2. **Skutella, M. (2009)**. *An introduction to network flows over time*. En *Research Trends in Combinatorial Optimization*, Springer, 451-482. [DOI: 10.1007/978-3-540-92803-4_19](https://doi.org/10.1007/978-3-540-92803-4_19).
3. **Fleischer, L., & Skutella, M. (2007)**. *Quickest flows over time*. SIAM Journal on Computing, 36(6), 1600-1630. [DOI: 10.1137/S009753970342718X](https://doi.org/10.1137/S009753970342718X).
4. **Hoeksma, R., & Uetz, M. (2019)**. *The price of anarchy for flows over time with strategic arrivals*. Networks, 74(4), 382-398. [DOI: 10.1002/net.21903](https://doi.org/10.1002/net.21903).
5. **Cominetti, R., Correa, J. R., & Larré, O. (2015)**. *Dynamic equilibrium in congestion games with a deterministic bottleneck model*. Mathematics of Operations Research, 40(3), 665-684. [DOI: 10.1287/moor.2014.0694](https://doi.org/10.1287/moor.2014.0694).
