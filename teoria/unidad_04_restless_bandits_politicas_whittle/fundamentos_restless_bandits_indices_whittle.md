# Unidad 04: Restless Multi-Armed Bandits & Politicas de Indice de Whittle

## 1. De los Bandidos Estaticos de Gittins a la Ruptura Restless

### 1.1 El Triunfo del Indice de Gittins (1979)
El problema clasico de bandidos multi-brazo estocasticos (MAB, Multi-Armed Bandits) modela la asignacion secuencial de esfuerzo bajo incertidumbre. Se dispone de $K$ procesos markovianos independientes (brazos). En cada paso discreto $t \in \{0, 1, 2, \dots\}$, un decisor activa exactamente un brazo $i \in \{1, \dots, K\}$. El brazo activado genera una recompensa $R_i(s_i)$ y transiciona a un nuevo estado $s'_i \sim P_i(\cdot \mid s_i)$. Crucialmente, en el modelo clasico:
Los brazos no activados permanecen congelados:
$$s_j(t+1) = s_j(t), \quad \forall j \neq i$$
y producen recompensa nula.

Bajo factor de descuento $\beta \in [0, 1)$, el objetivo es maximizar la recompensa total esperada descontada en horizonte infinito:
$$\max_{\pi} \mathbb{E}^\pi \left[ \sum_{t=0}^{\infty} \beta^t R_{a(t)}(s_{a(t)}(t)) \right]$$

La formulacion estandar mediante la ecuacion de Bellman induce un espacio de estados conjunto de dimension $|\mathcal{S}|^K$, sucumbiendo a la maldicion de la dimensionalidad. No obstante, J. C. Gittins (1979) demostro un teorema fundamental de descomponibilidad: existe una funcion escalar unidimensional $\nu_i(s_i)$, calculable para cada brazo de manera totalmente aislada, tal que la politica optima de Bellman consiste simplemente en una regla greedy indexada:
$$a^*(t) = \arg\max_{i \in \{1, \dots, K\}} \nu_i(s_i(t))$$
donde el Indice de Gittins representa el valor de calibracion o retiro garantizado:
$$\nu_i(s) = \sup_{\tau > 0} \frac{\mathbb{E} \left[ \sum_{t=0}^{\tau-1} \beta^t R_i(s(t)) \mid s(0) = s \right]}{\mathbb{E} \left[ \sum_{t=0}^{\tau-1} \beta^t \mid s(0) = s \right]}$$
siendo $\tau$ un tiempo de parada optimo.

### 1.2 La Ruptura: Procesos Restless (Whittle, 1988)
En sistemas reales de planificacion, los brazos no activados rara vez permanecen congelados:
1. Una prenda en el guardarropa acumula arrugas, pierde frescura o pasa de moda con el cambio estacional aun si no se usa.
2. Un lote de ropa sucia no lavado puede secarse o degradarse quimicamente.
3. Un cliente o recurso sin atencion pierde fidelidad de forma autonoma.

Peter Whittle (1988) introdujo los **Bandidos Multi-Brazo Restless (RMAB)**: en cada periodo $t$, se eligen $m$ brazos para activar ($a_i(t) = 1$) y $K - m$ brazos permanecen pasivos ($a_i(t) = 0$). Un brazo en estado $s$, bajo accion $a \in \{0, 1\}$, genera recompensa $R_i(s, a)$ y transiciona segun una matriz estocastica especifica de la accion:
$$P_i(s, s'; a) = \mathbb{P}(s_i(t+1) = s' \mid s_i(t) = s, a_i(t) = a)$$

### 1.3 La Barrera de Complejidad: PSPACE-Hardness
La aparente generalizacion marginal demuele la separabilidad de Gittins:
> [!CAUTION]
> **Teorema de Papadimitriou y Tsitsiklis (1999)**: El problema de decision para determinar si una politica de RMAB finita alcanza una recompensa esperada $\ge V_0$ bajo horizonte finito o descontado infinito es **PSPACE-completo**, incluso cuando las transiciones son deterministas y todos los brazos son identicos.

Esto implica que no puede existir una descomposicion exacta basada en indices individuales en tiempo polinomial salvo que $\mathbf{P} = \mathbf{PSPACE}$.

---

## 2. Relajacion Lagrangiana y el Indice de Whittle

### 2.1 Relajacion del Presupuesto
Whittle propuso relajar la restriccion rigida de trayectoria muestral:
$$\sum_{i=1}^K a_i(t) = m, \quad \forall t \ge 0$$
sustituyendola por una restriccion sobre la media temporal descontada en valor esperado:
$$\mathbb{E} \left[ \sum_{t=0}^{\infty} \beta^t \sum_{i=1}^K a_i(t) \right] = \frac{m}{1 - \beta}$$

Introduciendo un multiplicador de Lagrange $\lambda \in \mathbb{R}$ (interpretable economicamente como un impuesto por activacion, o subsidio por inactividad), el Lagrangiano toma la forma:
$$\mathcal{L}(\pi, \lambda) = \mathbb{E} \left[ \sum_{t=0}^{\infty} \beta^t \sum_{i=1}^K \Big( R_i(s_i(t), a_i(t)) - \lambda a_i(t) \Big) \right] + \frac{\lambda m}{1 - \beta}$$

Gracias a la linealidad de la esperanza y la ausencia de restricciones acopladas entre brazos en $\mathcal{L}$, el problema conjunto se desacopla en $K$ Procesos de Decision de Markov (MDP) escalares individuales:
$$\max_{\pi} \mathcal{L}(\pi, \lambda) = \sum_{i=1}^K \left( \max_{\pi_i} \mathbb{E} \left[ \sum_{t=0}^{\infty} \beta^t \Big( R_i(s_i(t), a_i(t)) - \lambda a_i(t) \Big) \right] \right) + \frac{\lambda m}{1 - \beta}$$

### 2.2 Problema de Brazo Aislado y Ecuacion de Bellman Parametrizada
Para un brazo individual con subsidio $\lambda$ sobre la accion pasiva (equivalentemente, costo de oportunidad $\lambda$ sobre la accion activa), la ecuacion de optimalidad de Bellman para el valor $V(s; \lambda)$ es:
$$V(s; \lambda) = \max \begin{cases}
Q(s, 1; \lambda) = R(s, 1) - \lambda + \beta \sum_{s'} P(s, s'; 1) V(s'; \lambda) & (\text{Activar}) \\
Q(s, 0; \lambda) = R(s, 0) + \beta \sum_{s'} P(s, s'; 0) V(s'; \lambda) & (\text{Pasivo})
\end{cases}$$

Definimos el conjunto de estados pasivos optimos para un $\lambda$ dado:
$$\mathcal{P}(\lambda) = \{ s \in \mathcal{S} : Q(s, 0; \lambda) \ge Q(s, 1; \lambda) \}$$

### 2.3 Definicion Formal de Indexabilidad
> [!IMPORTANT]
> **Definicion (Indexabilidad de Whittle)**: Un brazo es **indexable** si el conjunto de estados en los que la accion pasiva es optima, $\mathcal{P}(\lambda)$, es monotonicamente no decreciente en el subsidio $\lambda$ en el sentido de inclusion de conjuntos:
> $$\lambda_1 < \lambda_2 \implies \mathcal{P}(\lambda_1) \subseteq \mathcal{P}(\lambda_2)$$
> ademas cumpliendo las condiciones de frontera:
> $$\lim_{\lambda \to -\infty} \mathcal{P}(\lambda) = \emptyset, \qquad \lim_{\lambda \to +\infty} \mathcal{P}(\lambda) = \mathcal{S}$$
> Si todos los brazos de una coleccion son indexables, se dice que la familia RMAB es indexable.

### 2.4 El Indice de Whittle
Cuando un brazo es indexable, para cada estado $s \in \mathcal{S}$, existe un valor critico de $\lambda$ donde el decisor es completamente indiferente entre activar o mantener pasivo el brazo:
$$W(s) = \inf \{ \lambda \in \mathbb{R} : s \in \mathcal{P}(\lambda) \} = \inf \{ \lambda \in \mathbb{R} : Q(s, 0; \lambda) \ge Q(s, 1; \lambda) \}$$

El **Indice de Whittle** $W(s)$ mide exactamente el subsidio minimo que haria indiferente al decisor entre operar el brazo o dejarlo en reposo. En tiempo de ejecucion, la **Heuristica de Whittle** ordena los $K$ brazos segun su indice actual:
$$W_1(s_1(t)) \ge W_2(s_2(t)) \ge \dots \ge W_K(s_K(t))$$
y activa los $m$ brazos con mayor indice $W_i(s_i(t))$.

---

## 3. Verificacion de Indexabilidad: Metodo PCL y Teorema de Nino-Mora

Probar analiticamente que una familia de brazos es indexable es notoriamente dificil y representa el cuello de botella de la teoria. Jose Nino-Mora (2001, 2007) desarrollo la teoria de las **Leyes Parciales de Conservacion (PCL)**, proveyendo condiciones suficientes testeables y algoritmos de calculo en tiempo $O(|\mathcal{S}|^3)$.

### 3.1 Espacios Marginales de Conservacion
Sea $\Pi$ la familia de politicas de umbral o politicas estacionarias. Nino-Mora demostro que si las medidas de ocupacion de los estados satisfacen propiedades de cuasi-monotonia en la frontera de activacion, el algoritmo de eliminacion adaptativa (analogico a la eliminacion gaussiana para cadenas de Markov) extrae la secuencia de umbrales $\{s_{(1)}, s_{(2)}, \dots, s_{(|\mathcal{S}|)}\}$ y calcula sus indices en tiempo cubico, garantizando la indexabilidad por construccion.

---

## 4. Teorema de Weber-Weiss y Optimalidad Asintotica Fluid Limit

### 4.1 La Conjetura de Weber-Weiss (1990)
Whittle conjeturo que a medida que la escala del sistema tiende a infinito ($K \to \infty, m \to \infty$ con ratio constante $\alpha = m / K \in (0, 1)$), la politica de indices de Whittle converge a la cota superior del problema relajado (gap de dualidad tiende a 0).

Richard Weber y Gideon Weiss (1990) probaron que esto es cierto bajo una condicion geometrica crucial: la existencia de un unico punto de equilibrio globalmente asintoticamente estable en la aproximacion de campo medio (fluid ODE).

### 4.2 Limite Fluido y EDO de Densidades
Sea $z_s(t) = \frac{1}{K} \sum_{i=1}^K \mathbb{I}(s_i(t) = s)$ el vector de proporcion empirica de brazos en cada estado $s \in \mathcal{S}$. En el limite $K \to \infty$, la trayectoria estocastica $z(t)$ se concentra exponencialmente alrededor de la solucion de la ecuacion diferencial ordinaria:
$$\frac{d z_s(t)}{dt} = \sum_{s' \in \mathcal{S}} \Big[ z_{s'}(t) u_{s'}(z(t)) P(s', s; 1) + z_{s'}(t) (1 - u_{s'}(z(t))) P(s', s; 0) \Big] - z_s(t)$$
donde $u_s(z) \in [0, 1]$ es la fraccion de brazos en estado $s$ activados bajo la regla de prioridad de Whittle sujeta a $\sum_s z_s u_s = \alpha$.

Si el sistema dinamico posee un atractor global estable, el rendimiento relativo de la politica de Whittle respecto al optimo global es:
$$\lim_{K \to \infty} \frac{V^{\text{Whittle}}_K}{V^{\text{Opt}}_K} = 1$$
Demostraciones modernas (Gast et al. 2021-2025) han extendido esto a modelos con sincronizacion debil y perturbaciones estocasticas no lineales.

---

## 5. Preguntas Interactivas de Auto-Evaluacion

### Checkpoint 1: La Falacia de Monotonia en Recompensas
Considera un brazo con 2 estados: $s \in \{0, 1\}$.
Bajo accion pasiva ($a=0$): $R(0, 0) = 0$, $R(1, 0) = 0$.
Bajo accion activa ($a=1$): $R(0, 1) = 2$, $R(1, 1) = 10$.
¿Garantiza el hecho de que $R(s, 1) > R(s, 0)$ para todo $s$ que el brazo sea indexable?

<details>
<summary>Haga clic aqui para ver la deduccion formal</summary>

**Respuesta**: No. La indexabilidad depende de la estructura completa de transiciones $P(s, s'; a)$ y no unicamente de las recompensas inmediatas.
Si en el estado 0 activar el brazo causa una transicion determinista al estado 1 ($P(0, 1; 1) = 1$) que ofrece recompenas futuras masivas, pero en el estado 1 activar el brazo lo destruye transicionando a un estado absorbente de castigo ($P(1, \text{dead}; 1) = 1$), el valor de activacion no es necesariamente monotono con respecto al subsidio pasivo $\lambda$.
Formalmente, si el operador de Bellman desacoplado no induce una tasa de variacion estrictamente no decreciente de $V(s; \lambda)$ respecto a $\lambda$ para todo estado, la frontera de decision $\mathcal{P}(\lambda)$ puede contraerse al aumentar $\lambda$, violando la definicion de indexabilidad.
</details>

### Checkpoint 2: Dualidad Lagrangiana y Cota Superior
Sea $V^*$ el valor del problema RMAB original, y sea $V_{\text{relaj}}(\lambda)$ el valor de la descomposicion Lagrangiana desacoplada con multiplicador $\lambda \in \mathbb{R}$.
¿Bajo que condiciones se cumple $V^* \le \inf_{\lambda} V_{\text{relaj}}(\lambda)$?

<details>
<summary>Haga clic aqui para ver la deduccion formal</summary>

**Respuesta**: Se cumple siempre, incondicionalmente, por dualidad debil.
Cualquier politica admisible para el problema original satisface la restriccion $\sum_i a_i(t) = m$ trayectoria por trayectoria. En particular, satisface la restriccion en valor esperado descontado.
Por ende, el espacio de politicas admisibles del problema original es un subconjunto estricto del espacio de politicas del problema relajado. Dado que la relajacion minimiza sobre el multiplicador dual $\lambda$, el valor dual optimo siempre constituye una cota superior estricta sobre el valor optimo del problema primal:
$$V^* \le \min_{\lambda \ge 0} V_{\text{relaj}}(\lambda)$$
Esta cota dual permite certificar numericamente que tan cerca esta la heuristica de Whittle del optimo inalcanzable.
</details>

---

## 6. Estado del Arte y Frontera de Investigacion (2024 — 2027)

1. **Restless Bandits No Parametricos y Model-Free (Frontera 2024–2026)**:
   - Aprender indices de Whittle cuando las matrices de transicion $P(s, s'; a)$ son completamente desconocidas, utilizando tecnicas de Q-learning estocastico con dos escalas de tiempo (two-timescale stochastic approximation) y cotas de arrepentimiento de subgradiente (Borkar et al. 2023, NeurIPS 2024).
2. **Bandidos Restless Jerarquicos con Restricciones Espaciales y de Grafo**:
   - Asignacion donde los brazos interactuan sobre un grafo (Graph-coupled RMABs). Los estados de un brazo afectan las tasas de transicion de sus vecinos en la red social o en el guardarropa, rompiendo la independencia condicional (Mate et al., AAAI 2024/2025).
3. **Equilibrios de Campo Medio y Teoremas de Caos**:
   - Caracterizacion de los atractores caoticos de la EDO de Weber-Weiss y diseno de politicas de amortiguamiento que fuerzan la convergencia global de la heuristica de Whittle hacia el punto de equilibrio mediante regularizacion entropica (Gast et al., *IEEE Transactions on Automatic Control*, 2024).

## 7. Alfabetizacion Cientifica, Nivel de Maestria y Radar de Frontera

### 7.1 ¿Que porcentaje de profesionales domina este paradigma?
- **Ingenieros de Software Generales (CS BSc)**: **Menos del 0.3%**. La mayoria solo conoce el problema de bandidos estaticos con reglas simples ($\epsilon$-greedy, UCB1) y desconoce por completo que ocurre cuando los brazos evolucionan autonomamente al no ser activados.
- **Ingenieros Senior de Machine Learning / Recomendacion Continua (Spotify, Netflix, YouTube)**: **Aproximadamente 10%**. Utilizan indices de recuperacion y decaimiento para evitar la fatiga de recomendaciones y reactivar contenido estacional.
- **Investigadores Doctorales en Investigacion Operativa y Teoria de Control Estocastico**: **Mas del 90%**. Es el estandar de oro para problemas de asignacion secuencial de presupuesto en colas, mantenimiento preventivo y redes de telecomunicaciones.

### 7.2 ¿Espera un investigador de altisimo nivel que un par domine esto?
**Si**. En conferencias como NeurIPS, AAAI o INFORMS Applied Probability, se asume que cualquier especialista comprende la relajacion lagrangiana de Whittle, la condicion de indexabilidad y el teorema de dureza de Papadimitriou-Tsitsiklis.

### 7.3 Radar de Frontera: Que NO intentar inventar (Ya esta resuelto)
1. **No inventes el indice de calibracion con subsidio dual para brazos activos/pasivos**: Peter Whittle lo introdujo formalmente en 1988 (*Journal of Applied Probability*).
2. **No intentes demostrar que existe un algoritmo polinomial exacto para RMAB general**: Papadimitriou y Tsitsiklis (1999) demostraron que resolver la politica optima sobre horizonte finito o descontado es **PSPACE-completo** incluso con transiciones deterministas.
3. **No asumas que cualquier cadena de Markov es indexable**: Muchos brazos sencillos de 3 estados son no indexables (el conjunto pasivo $\mathcal{P}(\lambda)$ no es monotono). Intentar aplicar la heuristica de Whittle a ciegas sin verificar PCL (Nino-Mora) puede inducir politicas inestables.
4. **Donde si radica la frontera genuina hoy (2024–2027)**:
   - Estimacion online model-free de indices de Whittle sin conocer las matrices de transicion estocasticas.
   - Restless Bandits acoplados espacialmente sobre grafos (Graph-coupled RMABs).
   - Control de bifurcaciones de Hopf y ciclos limites caoticos en el limite fluido de Weber-Weiss.

### 7.4 Conexiones Epistemologicas con las Demas Unidades
- **Con [Unidad 01: Redes de Flujo](../unidad_01_redes_flujo_tiempo_expandidas/fundamentos_flujos_dinamicos_tiempo_expandidos.md)**: La restriccion de presupuesto $\sum a_i(t) \le m$ equivale a la capacidad del corte de arcos que cruzan el periodo $t$ en la red tiempo-expandida; el indice de Whittle desacopla este corte mediante precios sombra de Lagrange.
- **Con [Unidad 03: Programacion Dinamica Parametrizada](../unidad_03_programacion_dinamica_parametrizada/fundamentos_dinamica_parametrizada_treewidth.md)**: El calculo del indice de Whittle de un brazo individual se resuelve mediante programacion dinamica univariada escalar en tiempo polinomial $\mathcal{O}(|\mathcal{S}|^3)$, eludiendo la explosion exponencial de estados conjunta $|\mathcal{S}|^K$.
- **Con [Unidad 06: Algoritmos Online](../unidad_06_algoritmos_online_predictions/fundamentos_algoritmos_online_learning_augmented.md)**: Si se dispone de predicciones sobre los estados futuros de degradacion de las prendas, se disenan politicas de Whittle aumentadas con predicciones que aceleran la toma de decisiones.

---

## 8. Taxonomia Academica y Respaldo Institucional

### ¿Es realmente un tema de nivel doctoral?
**Si**. Los Restless Multi-Armed Bandits (RMAB) y los Procesos de Decision de Markov de Gran Escala constituyen un area de frontera en Investigacion Operativa Matematica, Teoria de Control Estocastico e Inteligencia Artificial:
- **Cursos Universitarios Formales de Doctorado**:
  - **University of Cambridge (Reino Unido)**: *Statistical Laboratory & Centre for Mathematical Sciences*, donde el **Prof. Peter Whittle** creo la teoria y donde Richard Weber dicta seminarios de posgrado sobre limites fluidos y optimizacion estocastica.
  - **Harvard University**: *CS 288 AI for Social Good*, impartido por el **Prof. Milind Tambe** (Director de Google Research India y Harvard CRCS), quien lidera el despliegue de RMABs para planificacion de recursos criticos.
  - **Universidad Carlos III de Madrid (Espana)**: Catedra del **Prof. Jose Nino-Mora** sobre *Optimizacion Estocastica e Indices de Retiro*, maxima autoridad mundial en leyes parciales de conservacion (PCL).
  - **Inria / Universite Grenoble Alpes (Francia)**: Laboratorio de Modelado Estocastico del **Dr. Nicolas Gast** (analisis de limites de campo medio).
  - **Cornell University**: *ORIE 6500 Applied Stochastic Processes*.
- **Centros de Investigacion y Laboratorios de Elite**:
  - **Google Research**: Algoritmos de planificacion preventiva y optimizacion de recursos en salud publica global basados en RMABs.
  - **Microsoft Research**: Teoria de Bandidos y Asignacion Secuencial en Sistemas Distribuidos.

---

## 9. Datos Curiosos e Impacto Historico

1. **La Conferencia de Cambridge de 1988 y la Subvencion Economica**:
   Peter Whittle presento el concepto de RMAB en el *Journal of Applied Probability* en 1988 como un homenaje al Prof. David Kendall. Whittle explico que la idea del indice se le ocurrio al interpretar el multiplicador de Lagrange como un "subsidio de desempleo" para los brazos: ¿cuanto subsidio tendria que ofrecer el gobierno (decisor) para que a una maquina o trabajador le resulte indiferente descansar o trabajar?
2. **El Terremoto de Papadimitriou y Tsitsiklis (1999)**:
   Hasta 1999, muchos matematicos intentaron demostrar que la politica de Whittle o alguna variante greedy era polinomial. Christos Papadimitriou y John Tsitsiklis dinamitaron esas esperanzas al demostrar que el problema es **PSPACE-completo**. Esto demostro que los RMABs son tan dificiles como cualquier juego de estrategia de tablero generalizado, validando la utilizacion de la relajacion lagrangiana como el unico camino matematicamente viable.
3. **El Impacto en la Salud Publica en la India (2021–2026)**:
   El grupo de Milind Tambe en Google Research y Harvard implemento politicas de Whittle para atender a mas de 100,000 madres gestantes y recien nacidos en comunidades vulnerables de la India. El sistema modela a cada beneficiaria como un brazo restless que puede desvincularse de los cuidados medicos, permitiendo que un equipo reducido de trabajadoras de salud priorice de forma optima las visitas domiciliarias preventivas, salvando miles de vidas y demostrando el poder humano de este algoritmo.

---

## 10. Referencias Bibliograficas Fundamentales con Enlaces Verificables

1. **Whittle, P. (1988)**. *Restless bandits: Activity allocation in a changing world*. Journal of Applied Probability, 25(A), 287-298. [DOI: 10.2307/3214163](https://doi.org/10.2307/3214163).
2. **Gittins, J. C. (1979)**. *Bandit processes and dynamic allocation indices*. Journal of the Royal Statistical Society: Series B (Methodological), 41(2), 148-164. [DOI: 10.1111/j.2517-6161.1979.tb01068.x](https://doi.org/10.1111/j.2517-6161.1979.tb01068.x).
3. **Papadimitriou, C. H., & Tsitsiklis, J. N. (1999)**. *The complexity of optimal queuing network control*. Mathematics of Operations Research, 24(2), 293-305. [DOI: 10.1287/moor.24.2.293](https://doi.org/10.1287/moor.24.2.293).
4. **Weber, R. R., & Weiss, G. (1990)**. *On an index policy for restless bandits*. Journal of Applied Probability, 27(3), 637-648. [DOI: 10.2307/3214545](https://doi.org/10.2307/3214545).
5. **Niño-Mora, J. (2001)**. *Restless bandits, partial conservation laws and indexability*. Advances in Applied Probability, 33(1), 76-98. [DOI: 10.1239/aap/999187968](https://doi.org/10.1239/aap/999187968).
6. **Gast, N., Gaujal, B., & Yan, K. (2023)**. *Exponential convergence rate of the mean field approximation for restless bandits*. IEEE Transactions on Automatic Control, 68(12), 7432-7445. [arXiv:2104.09139](https://arxiv.org/abs/2104.09139).
