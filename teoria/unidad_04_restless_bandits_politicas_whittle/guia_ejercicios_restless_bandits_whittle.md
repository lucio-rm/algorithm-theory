# Guia de Ejercicios: Unidad 04 - Restless Multi-Armed Bandits & Politicas de Whittle

## Distribucion de Dificultad
- **Nivel 0**: 1 Ejercicio
- **Nivel 1**: 1 Ejercicio
- **Nivel 2**: 2 Ejercicios
- **Nivel 3**: 5 Ejercicios
- **Nivel 4**: 3 Ejercicios
- **Nivel 5**: 3 Ejercicios
- **Total**: 15 Ejercicios

---

### Ejercicio 1 (Nivel 0: Calentamiento y Calculo Manual Directo)
**Contexto**: Considera un brazo restless con dos estados: $s \in \{0, 1\}$, donde 0 representa "limpio/listo" y 1 representa "sucio/arrugado".
Recompensas inmediatas:
- $R(0, a) = 1$ para cualquier accion $a$.
- $R(1, a) = 0$ para cualquier accion $a$.
Transiciones:
- Si no se usa ($a=0$): $P(0, 0; 0) = 1$, $P(1, 1; 0) = 1$ (el estado permanece estatico).
- Si se usa ($a=1$): $P(0, 1; 1) = 1$ (se ensucia), $P(1, 0; 1) = 1$ (se limpia/lava).
Factor de descuento: $\beta = 0.5$.

**Enunciado**:
Calcula manualmente el valor del Indice de Whittle $W(0)$ y $W(1)$.

**Pista para tu cuadernillo**:
Escribe las ecuaciones de Bellman con subsidio $\lambda$ para el valor $V(s; \lambda)$. Busca el valor $\lambda$ que iguala $Q(s, 1; \lambda) = Q(s, 0; \lambda)$ para cada estado.

**Resolucion y Demostracion formal paso a paso**:
1. Ecuaciones Q-value para el estado $s=0$:
   $$Q(0, 1; \lambda) = R(0, 1) - \lambda + \beta V(1; \lambda) = 1 - \lambda + 0.5 V(1; \lambda)$$
   $$Q(0, 0; \lambda) = R(0, 0) + \beta V(0; \lambda) = 1 + 0.5 V(0; \lambda)$$
   Para que la accion pasiva sea indiferente a la activa en $s=0$:
   $$Q(0, 0; \lambda) = Q(0, 1; \lambda) \iff 1 + 0.5 V(0; \lambda) = 1 - \lambda + 0.5 V(1; \lambda)$$
   $$\lambda = 0.5 [V(1; \lambda) - V(0; \lambda)]$$

2. Ecuaciones Q-value para el estado $s=1$:
   $$Q(1, 1; \lambda) = 0 - \lambda + 0.5 V(0; \lambda)$$
   $$Q(1, 0; \lambda) = 0 + 0.5 V(1; \lambda)$$
   Indiferencia en $s=1$:
   $$0.5 V(1; \lambda) = -\lambda + 0.5 V(0; \lambda) \iff \lambda = 0.5 [V(0; \lambda) - V(1; \lambda)]$$

3. Resolucion conjunta:
   Si en $s=0$ la accion pasiva es optima, $V(0; \lambda) = Q(0, 0; \lambda) = 1 + 0.5 V(0; \lambda) \implies V(0; \lambda) = 2$.
   Si en $s=1$ la accion activa es optima, $V(1; \lambda) = -\lambda + 0.5 V(0; \lambda) = -\lambda + 1$.
   Sustituyendo en la condicion de indiferencia de $s=0$:
   $$\lambda = 0.5 [ (1 - \lambda) - 2 ] = 0.5 [ -1 - \lambda ] = -0.5 - 0.5 \lambda$$
   $$1.5 \lambda = -0.5 \implies W(0) = -\frac{1}{3}$$
   Para el estado 1, si se pasa de activo a pasivo:
   Si ambas son pasivas: $V(0) = 2$, $V(1) = 0$.
   Indiferencia en $s=1$:
   $$\lambda = 0.5 [2 - 0] = 1 \implies W(1) = 1$$
   Por ende, $W(1) = 1$ y $W(0) = -1/3$. Como $W(1) > W(0)$, la politica prioriza activar el estado 1 (lavar la prenda sucia) antes de usar la prenda limpia en este regimen.

---

### Ejercicio 2 (Nivel 1: Modelado Formal de Instancia Real)
**Contexto**: Se tiene un guardarropa con $K$ prendas. Cada prenda $i$ tiene un nivel de desgaste/suciedad $s_i \in \{0, 1, \dots, D\}$.
Cada noche se pueden seleccionar a lo sumo $m < K$ prendas para el ciclo de lavado intensivo ($a_i = 1$). Las restantes $K - m$ prendas no se lavan ($a_i = 0$).
Si $a_i = 0$, la prenda se degrada estocasticamente si esta colgada: con probabilidad $p_{\text{polvo}}$, $s_i \to \min(s_i + 1, D)$.
Si $a_i = 1$, la prenda se limpia: transiciona a $s_i = 0$ con probabilidad $1 - q_{\text{falla}}$.
El beneficio estetico y de conservacion es $R_i(s_i) = C_i - c_i s_i^2$.

**Enunciado**:
Modela formalmente este problema como un Restless Multi-Armed Bandit desacoplable via Relajacion Lagrangiana. Escribe explicitamente el MDP univariado parametrizado con subsidio $\lambda$.

**Pista para tu cuadernillo**:
Define los estados, las matrices de transicion $P(s, s'; a)$ para $a=0$ y $a=1$, e incorpora el multiplicador dual $\lambda$.

**Resolucion y Demostracion formal paso a paso**:
1. Espacio de estados por brazo: $\mathcal{S} = \{0, 1, \dots, D\}$.
2. Acciones: $\mathcal{A} = \{0, 1\}$.
3. Matrices de transicion:
   Para $a = 0$ (no lavar):
   $$P(s, s'; 0) = \begin{cases}
   1 - p_{\text{polvo}} & \text{si } s' = s < D \\
   p_{\text{polvo}} & \text{si } s' = s + 1 \le D \\
   1 & \text{si } s = s' = D \\
   0 & \text{en otro caso}
   \end{cases}$$
   Para $a = 1$ (lavar):
   $$P(s, s'; 1) = \begin{cases}
   1 - q_{\text{falla}} & \text{si } s' = 0 \\
   q_{\text{falla}} & \text{si } s' = s \\
   0 & \text{en otro caso}
   \end{cases}$$
4. Funcion de recompensa lagrangiana desacoplada con subsidio $\lambda$ al reposo (o costo $\lambda$ a la activacion):
   $$R^{\lambda}(s, 0) = C_i - c_i s^2$$
   $$R^{\lambda}(s, 1) = C_i - c_i s^2 - \lambda$$
5. Ecuacion de Bellman del MDP univariado:
   $$V(s; \lambda) = C_i - c_i s^2 + \max \begin{cases}
   \beta [ (1 - p) V(s; \lambda) + p V(\min(s+1, D); \lambda) ], & (a=0) \\
   -\lambda + \beta [ (1 - q) V(0; \lambda) + q V(s; \lambda) ], & (a=1)
   \end{cases}$$
   donde $p = p_{\text{polvo}}$ y $q = q_{\text{falla}}$.

---

### Ejercicio 3 (Nivel 2: Monotonicidad y Teorema de la Envolvente)
**Contexto**: Sea $V(s; \lambda)$ la funcion de valor optimo del MDP univariado de un brazo con subsidio pasivo $\lambda$.

**Enunciado**:
Demuestra que para todo estado $s \in \mathcal{S}$, la funcion $\lambda \mapsto V(s; \lambda)$ es concava y continua. Ademas, deduce la derivada parcial $\frac{\partial V(s; \lambda)}{\partial \lambda}$ utilizando el Teorema de la Envolvente (Danskin / envelope theorem).

**Pista para tu cuadernillo**:
Expresa $V(s; \lambda)$ como el supremo sobre politicas deterministas estacionarias $\pi$ de una combinacion lineal afin en $\lambda$.

**Resolucion y Demostracion formal paso a paso**:
1. Para cualquier politica estacionaria fija $\pi: \mathcal{S} \to \{0, 1\}$, el valor esperado descontado bajo $\pi$ es:
   $$V^\pi(s; \lambda) = \mathbb{E}^\pi \left[ \sum_{t=0}^{\infty} \beta^t \Big( R(s(t), a(t)) + \lambda (1 - a(t)) \Big) \;\middle|\; s(0) = s \right]$$
2. Observa que para una politica fija $\pi$, $V^\pi(s; \lambda)$ es estrictamente una funcion afin en $\lambda$:
   $$V^\pi(s; \lambda) = A_\pi(s) + \lambda B_\pi(s)$$
   donde $B_\pi(s) = \mathbb{E}^\pi \left[ \sum_{t=0}^{\infty} \beta^t (1 - a(t)) \mid s(0) = s \right] \ge 0$ representa el tiempo pasivo esperado descontado acumulado.
3. La funcion de valor optimo es la envolvente superior sobre todas las politicas estacionarias admisibles:
   $$V(s; \lambda) = \sup_{\pi} V^\pi(s; \lambda) = \sup_{\pi} [ A_\pi(s) + \lambda B_\pi(s) ]$$
4. Al ser el supremo puntual de una familia de funciones afines (y por ende convexas), la funcion es **convexa** en $\lambda$ si el subsidio premia la pasividad (o **concava** si $\lambda$ penaliza la activacion como $-\lambda a(t)$). Siguiendo la convencion de penalizacion activa $-\lambda a(t)$:
   $$V(s; \lambda) = \max_\pi [ A_\pi(s) - \lambda D_\pi(s) ]$$
   con $D_\pi(s) \ge 0$. Esto es el infimo de funciones afines, por ende $V(s; \lambda)$ es estrictamente **concava** en $\lambda$.
5. Por el Teorema de Danskin, en todo punto $\lambda$ donde la politica optima $\pi^*_\lambda$ es unica:
   $$\frac{\partial V(s; \lambda)}{\partial \lambda} = - \mathbb{E}^{\pi^*_\lambda} \left[ \sum_{t=0}^{\infty} \beta^t a(t) \;\middle|\; s(0) = s \right]$$
   lo que representa exactamente el negativo de la frecuencia de activacion descontada esperada bajo la politica optima.

---

### Ejercicio 4 (Nivel 2: Verificacion Analitica de Indexabilidad en Cola M/M/1 Discretizada)
**Contexto**: Considera un brazo que representa la longitud de una cola $s \in \{0, 1, 2, \dots\}$. En reposo ($a=0$), arriban elementos con probabilidad $p$, luego $s \to s+1$. Con $a=1$, el servidor atiende a tasa $q > p$, luego $s \to \max(s-1, 0)$. El costo por periodo es $c \cdot s$, luego la recompensa es $-c \cdot s$.

**Enunciado**:
Demuestra que la politica optima de Bellman es de tipo umbral (activar si y solo si $s \ge \theta(\lambda)$) y que el brazo es indexable.

**Pista para tu cuadernillo**:
Usa induccion sobre el operador de Bellman para demostrar que $V(s+1; \lambda) - V(s; \lambda)$ es decreciente en $s$ (concavidad de la funcion de valor).

**Resolucion y Demostracion formal paso a paso**:
1. Sea $T$ el operador de Bellman:
   $$(T V)(s) = -c s + \max \{ -\lambda + \beta \mathbb{E}_1 V(s), \; \beta \mathbb{E}_0 V(s) \}$$
2. Definimos la funcion de diferencia de valor $\Delta V(s) = V(s) - V(s+1)$. Probamos por induccion que si $V$ tiene diferencias convexas (es decir, $\Delta V(s) \le \Delta V(s+1)$), entonces $T V$ preserva esta propiedad.
3. La ventaja de activar frente a reposar es:
   $$\Delta Q(s; \lambda) = Q(s, 1; \lambda) - Q(s, 0; \lambda) = -\lambda + \beta q [V(s-1) - V(s)] + \beta p [V(s) - V(s+1)]$$
   Bajo la convexidad de costos, $V(s-1) - V(s)$ y $V(s) - V(s+1)$ crecen con $s$. Por tanto, $\Delta Q(s; \lambda)$ es estrictamente creciente en $s$.
4. Como $\Delta Q(s; \lambda)$ es creciente en $s$, existe un unico umbral $\theta(\lambda)$ tal que:
   $$\Delta Q(s; \lambda) \ge 0 \iff s \ge \theta(\lambda)$$
5. Dado que $\Delta Q(s; \lambda)$ es linealmente decreciente en $\lambda$ ($\frac{\partial \Delta Q}{\partial \lambda} = -1 < 0$), al aumentar $\lambda$, el valor critico donde $\Delta Q(s; \lambda) = 0$ se desplaza hacia la derecha:
   $$\lambda_1 < \lambda_2 \implies \theta(\lambda_1) \le \theta(\lambda_2)$$
   Esto implica inmediatamente que el conjunto pasivo $\mathcal{P}(\lambda) = \{s : s < \theta(\lambda)\}$ crece en el sentido de inclusion: $\mathcal{P}(\lambda_1) \subseteq \mathcal{P}(\lambda_2)$.
6. Concluimos que el brazo es formalmente indexable segun la definicion de Whittle.

---

### Ejercicio 5 (Nivel 3: Deduccion de Formula Cerrada del Indice de Whittle para 2 Estados General)
**Contexto**: Considera un brazo con 2 estados $\mathcal{S} = \{0, 1\}$.
Recompensas: $R(0, 0) = R_0^0, R(0, 1) = R_0^1, R(1, 0) = R_1^0, R(1, 1) = R_1^1$.
Probabilidades de transicion:
Bajo $a=0$: $P(0, 1; 0) = \alpha_0$, $P(1, 1; 0) = \alpha_1$.
Bajo $a=1$: $P(0, 1; 1) = \gamma_0$, $P(1, 1; 1) = \gamma_1$.

**Enunciado**:
Deduce la expresion analitica exacta para el Indice de Whittle $W(0)$ y $W(1)$ en funcion de las recompensas, probabilidades y factor $\beta$.

**Pista para tu cuadernillo**:
Calcula la ganancia esperada a largo plazo resolviendo el sistema lineal de 2 ecuaciones de Poisson para la politica donde el estado bajo analisis es indiferente.

**Resolucion y Demostracion formal paso a paso**:
1. Para el estado 1, $W(1)$ es el valor de $\lambda$ tal que $Q(1, 1; \lambda) = Q(1, 0; \lambda)$ bajo la politica optima en el estado 0. Supongamos que en el estado 0 es optimo reposar ($a^*(0) = 0$).
2. El sistema de ecuaciones de Bellman con igualdad en el estado 1 es:
   $$V(0) = R_0^0 + \beta [ (1 - \alpha_0) V(0) + \alpha_0 V(1) ]$$
   $$V(1) = R_1^0 + \beta [ (1 - \alpha_1) V(0) + \alpha_1 V(1) ]$$
   y simultaneamente:
   $$V(1) = R_1^1 - \lambda + \beta [ (1 - \gamma_1) V(0) + \gamma_1 V(1) ]$$
3. Restando las dos expresiones para $V(1)$:
   $$R_1^0 + \beta [ (1 - \alpha_1) V(0) + \alpha_1 V(1) ] = R_1^1 - \lambda + \beta [ (1 - \gamma_1) V(0) + \gamma_1 V(1) ]$$
   $$\lambda = (R_1^1 - R_1^0) + \beta [ (\alpha_1 - \gamma_1) (V(0) - V(1)) ]$$
4. Resolviendo la diferencia $V(0) - V(1)$ del primer subsistema lineal:
   $$(1 - \beta(1 - \alpha_0)) V(0) - \beta \alpha_0 V(1) = R_0^0$$
   $$-\beta (1 - \alpha_1) V(0) + (1 - \beta \alpha_1) V(1) = R_1^0$$
   Restando ambas ecuaciones:
   $$(1 - \beta + \beta(\alpha_0 - \alpha_1)) (V(0) - V(1)) = R_0^0 - R_1^0$$
   $$V(0) - V(1) = \frac{R_0^0 - R_1^0}{1 - \beta + \beta(\alpha_0 - \alpha_1)}$$
5. Sustituyendo en la expresion de $\lambda$:
   $$W(1) = (R_1^1 - R_1^0) + \frac{\beta (\alpha_1 - \gamma_1) (R_0^0 - R_1^0)}{1 - \beta + \beta (\alpha_0 - \alpha_1)}$$
   Analogamente, invirtiendo los roles bajo simetria se obtiene $W(0)$.

---

### Ejercicio 6 (Nivel 3: Algoritmo de Biseccion para el Multiplicador Dual Optimo)
**Contexto**: El problema relajado de Whittle busca:
$$\min_{\lambda \ge 0} \left\{ \sum_{i=1}^K V_i(s_i(0); \lambda) + \frac{\lambda m}{1 - \beta} \right\}$$

**Enunciado**:
Disenia un algoritmo riguroso basado en el metodo de biseccion (o subgradiente) para encontrar $\lambda^*$ con precision $\epsilon > 0$. Demuestra que converge en $O(\log(1/\epsilon))$ iteraciones y analiza su complejidad temporal total.

**Pista para tu cuadernillo**:
Usa la propiedad de que la derivada (o subgradiente) respecto a $\lambda$ es $\sum_i D_i(s_i(0); \lambda) - \frac{m}{1-\beta}$, donde $D_i$ es la activacion esperada descontada.

**Resolucion y Demostracion formal paso a paso**:
1. Definimos la funcion dual convexa $g(\lambda) = \sum_{i=1}^K V_i(s_i(0); \lambda) + \frac{\lambda m}{1 - \beta}$.
2. Por el Teorema de Danskin, el gradiente (o subgradiente) es:
   $$g'(\lambda) = \frac{m}{1 - \beta} - \sum_{i=1}^K \mathbb{E}^{\pi^*_i(\lambda)} \left[ \sum_{t=0}^{\infty} \beta^t a_i(t) \;\middle|\; s_i(0) \right]$$
3. Como $g(\lambda)$ es convexa, su derivada $g'(\lambda)$ es una funcion monotonicamente no decreciente en $\lambda$.
4. Determinamos un intervalo acotado $[\lambda_{\min}, \lambda_{\max}]$:
   $\lambda_{\min} = 0$, $\lambda_{\max} = \frac{\max_{i, s, a} |R_i(s, a)|}{1 - \beta}$.
5. En cada paso de biseccion:
   - Evaluamos $\lambda_{\text{mid}} = \frac{\lambda_{\min} + \lambda_{\max}}{2}$.
   - Para cada brazo $i \in \{1, \dots, K\}$, resolvemos el MDP univariado mediante iteracion de valores o policy iteration en tiempo $O(|\mathcal{S}|^3)$, obteniendo la politica optima $\pi^*_i$ y la tasa de activacion acumulada $D_i$.
   - Calculamos el subgradiente $G = \frac{m}{1 - \beta} - \sum_{i=1}^K D_i$.
   - Si $G > 0$, entonces $\lambda^* > \lambda_{\text{mid}}$, fijamos $\lambda_{\min} = \lambda_{\text{mid}}$.
   - Si $G < 0$, fijamos $\lambda_{\max} = \lambda_{\text{mid}}$.
6. Numero de iteraciones: para lograr $|\lambda_{\max} - \lambda_{\min}| \le \epsilon$, se requieren exactamente $\lceil \log_2((\lambda_{\max}^0 - \lambda_{\min}^0)/\epsilon) \rceil$ iteraciones.
7. Complejidad total: En cada iteracion se resuelven $K$ MDPs de dimension $|\mathcal{S}|$, con costo $O(K |\mathcal{S}|^3)$. Complejidad total: $O(K |\mathcal{S}|^3 \log(1/\epsilon))$.

---

### Ejercicio 7 (Nivel 3: Contraejemplo de Sub-optimalidad en Horizonte Finito)
**Contexto**: La heuristica de Whittle selecciona en cada paso los $m$ brazos con mayor indice $W_i(s_i(t))$.

**Enunciado**:
Construye un contraejemplo explicito con $K=2$ brazos, $m=1$ y horizonte $T=2$, demostrando que la heuristica de Whittle puede ser estrictamente suboptima en comparacion con la politica de programacion dinamica exacta.

**Pista para tu cuadernillo**:
Diseña un brazo que ofrezca una ganancia inmediata ligeeramente superior con transicion nula, frente a otro brazo que prepare un beneficio monumental en el paso $T=2$.

**Resolucion y Demostracion formal paso a paso**:
1. Brazo 1: Estado 0. Si se activa, genera recompensa $R_1(0, 1) = 1.1$ y transiciona a estado absorbente con recompensa 0. Si no se activa, permanece en 0 con recompensa 0.
2. Brazo 2: Estado 0. Si se activa, genera recompensa $R_2(0, 1) = 1.0$ y transiciona al estado 1. En el estado 1, si se activa, genera recompensa $R_2(1, 1) = 100$. Si no se activa en el paso inicial, transiciona a un estado terminal muerto.
3. Calculo del indice de Whittle miope/estandar para el paso $t=0$:
   El Brazo 1 tiene una recompensa inmediata superior frente a su inactividad: $\Delta R_1 = 1.1 - 0 = 1.1$.
   El Brazo 2 tiene una recompensa inmediata menor: $\Delta R_2 = 1.0 - 0 = 1.0$.
   Bajo indices no descontados en horizonte corto, $W_1(0) > W_2(0)$.
4. La heuristica de Whittle activa el Brazo 1 en $t=0$, obteniendo recompensa 1.1. En $t=1$, el Brazo 2 ya murio por inactividad, por lo que la recompensa total acumulada es:
   $$V^{\text{Whittle}} = 1.1 + 0 = 1.1$$
5. La politica optima global activa el Brazo 2 en $t=0$ (recompensa 1.0, pasando a estado 1), y en $t=1$ activa nuevamente el Brazo 2 en estado 1 (recompensa 100):
   $$V^{\text{Opt}} = 1.0 + 100 = 101$$
6. Concluimos que $V^{\text{Whittle}} = 1.1 \ll V^{\text{Opt}} = 101$, probando que la heuristica de Whittle no preserva la optimalidad en horizonte finito para $K$ finito sin correccion temporal.

---

### Ejercicio 8 (Nivel 3: RMAB con Costos de Transicion y Aumento de Estados)
**Contexto**: En gestion de prendas o maquinaria, encender un proceso o cambiar de prenda en uso genera un costo de conmutacion (switching cost) $C_{\text{switch}} > 0$ si $a(t) \neq a(t-1)$.

**Enunciado**:
Muestra como transformar un brazo restless con switching cost en un MDP equivalente sin switching cost expandiendo el espacio de estados. Escribe la nueva ecuacion de Bellman y determina la dimensionalidad del nuevo problema.

**Pista para tu cuadernillo**:
Incorpora la ultima accion realizada $a_{\text{prev}} \in \{0, 1\}$ en la definicion del estado del brazo.

**Resolucion y Demostracion formal paso a paso**:
1. Definimos el espacio de estados aumentado:
   $$\tilde{\mathcal{S}} = \mathcal{S} \times \{0, 1\}$$
   donde un estado general es el par $(s, a_{\text{prev}})$.
2. La nueva funcion de recompensa incorpora la penalizacion por cambio de modo:
   $$\tilde{R}((s, a_{\text{prev}}), a) = R(s, a) - C_{\text{switch}} \cdot \mathbb{I}(a \neq a_{\text{prev}})$$
3. Las nuevas probabilidades de transicion dependen solo de la componente fisica $s$ y la accion actual $a$:
   $$\tilde{P}((s, a_{\text{prev}}), (s', a'); a) = \begin{cases}
   P(s, s'; a) & \text{si } a' = a \\
   0 & \text{en otro caso}
   \end{cases}$$
4. Ecuacion de Bellman con penalizacion dual $\lambda$:
   $$\tilde{V}(s, a_{\text{prev}}; \lambda) = \max_{a \in \{0, 1\}} \left\{ R(s, a) - \lambda a - C_{\text{switch}} \cdot \mathbb{I}(a \neq a_{\text{prev}}) + \beta \sum_{s'} P(s, s'; a) \tilde{V}(s', a; \lambda) \right\}$$
5. La dimension del espacio de estados se duplica exactamente: $|\tilde{\mathcal{S}}| = 2 |\mathcal{S}|$.
6. La indexabilidad ahora debe evaluarse sobre pares $(s, a_{\text{prev}})$, dando lugar a dos indices de Whittle por estado fisico: $W(s, 0)$ (indice de encendido) y $W(s, 1)$ (indice de mantenimiento en uso).

---

### Ejercicio 9 (Nivel 3: Formulacion de Programacion Lineal para la Politica Relajada Desacoplada)
**Contexto**: Considera un RMAB infinito descontado con $K$ brazos indexables.

**Enunciado**:
Escribe la formulacion primal y dual de Programacion Lineal para resolver la relajacion de Whittle en terminos de las medidas de ocupacion descontadas $x_i(s, a)$.

**Pista para tu cuadernillo**:
Define $x_i(s, a) = \mathbb{E} \left[ \sum_{t=0}^\infty \beta^t \mathbb{I}(s_i(t) = s, a_i(t) = a) \right]$.

**Resolucion y Demostracion formal paso a paso**:
1. Variables de decision: $x_i(s, a) \ge 0$ para todo brazo $i \in \{1, \dots, K\}$, estado $s \in \mathcal{S}_i$, y accion $a \in \{0, 1\}$.
2. Funcion objetivo primal:
   $$\max_{x} \sum_{i=1}^K \sum_{s \in \mathcal{S}_i} \sum_{a \in \{0, 1\}} R_i(s, a) x_i(s, a)$$
3. Restricciones de flujo de conservacion de Bellman por brazo:
   $$\sum_{a \in \{0, 1\}} x_i(s, a) - \beta \sum_{s' \in \mathcal{S}_i} \sum_{a \in \{0, 1\}} P_i(s', s; a) x_i(s', a) = \mathbb{I}(s = s_i(0)), \quad \forall i, \forall s \in \mathcal{S}_i$$
4. Restriccion de presupuesto global relajada:
   $$\sum_{i=1}^K \sum_{s \in \mathcal{S}_i} x_i(s, 1) \le \frac{m}{1 - \beta}$$
5. Dual de Programacion Lineal:
   Variables duales: $V_i(s)$ para cada restriccion de conservacion, y $\lambda \ge 0$ para la restriccion de presupuesto.
   $$\min_{V, \lambda \ge 0} \sum_{i=1}^K V_i(s_i(0)) + \frac{\lambda m}{1 - \beta}$$
   sujeto a:
   $$V_i(s) - \beta \sum_{s'} P_i(s, s'; 0) V_i(s') \ge R_i(s, 0), \quad \forall i, s$$
   $$V_i(s) - \beta \sum_{s'} P_i(s, s'; 1) V_i(s') \ge R_i(s, 1) - \lambda, \quad \forall i, s$$
6. Esto demuestra rigurosamente que el multiplicador dual optimo $\lambda^*$ de la PL relajada es exactamente el subsidio optimo de Whittle.

---

### Ejercicio 10 (Nivel 4: Teorema de Indice de Nino-Mora y Leyes Parciales de Conservacion)
**Contexto**: El marco PCL de Nino-Mora define un orden topologico sobre el conjunto de potencias de estados $\mathcal{P}(\mathcal{S})$.

**Enunciado**:
Demuestra que si una familia de politicas de retiro satisface la condicion de Ganancia Marginal Decreciente en las medidas de ocupacion, el algoritmo de eliminacion voraz produce una particion de indices estricta y garantiza que el brazo es indexable.

**Pista para tu cuadernillo**:
Considera la razon entre el cambio marginal de recompensa y el cambio marginal de tiempo de activacion al incorporar un estado al conjunto pasivo.

**Resolucion y Demostracion formal paso a paso**:
1. Para cualquier conjunto pasivo $S \subseteq \mathcal{S}$, sea $\pi_S$ la politica que elige $a=0$ si $s \in S$ y $a=1$ si $s \notin S$.
2. Definimos la medida de tiempo ocupado activo acumulado $A(S)$ y la recompensa acumulada $R(S)$.
3. Si la estructura satisface la ley de conservacion parcial, para cualquier par de estados $j, k \notin S$:
   $$\Delta R_j(S) = R(S \cup \{j\}) - R(S), \quad \Delta A_j(S) = A(S) - A(S \cup \{j\}) > 0$$
4. El ratio marginal de intercambio es:
   $$w_j(S) = \frac{\Delta R_j(S)}{\Delta A_j(S)}$$
5. El algoritmo de Nino-Mora inicializa $S_0 = \emptyset$. En el paso $k$, selecciona:
   $$s_k = \arg\min_{j \notin S_{k-1}} w_j(S_{k-1})$$
   y actualiza $S_k = S_{k-1} \cup \{s_k\}$ con indice $W(s_k) = w_{s_k}(S_{k-1})$.
6. Si la propiedad de conservacion PCL se cumple, los ratios marginales satisfacen monotonicidad:
   $$W(s_1) \le W(s_2) \le \dots \le W(s_{|\mathcal{S}|})$$
7. Para cualquier $\lambda \in [W(s_k), W(s_{k+1}))$, el conjunto pasivo optimo es exactamente $S_k$. Como $S_k \subset S_{k+1}$, esto prueba formalmente que $\mathcal{P}(\lambda)$ es monotono no decreciente en $\lambda$, garantizando indexabilidad.

---

### Ejercicio 11 (Nivel 4: Funcion de Lyapunov y Analisis de Deriva para el Limite Fluido)
**Contexto**: Considera la EDO de campo medio que rige la evolucion de la proporcion de brazos $z(t) \in \Delta_{|\mathcal{S}|}$ en el regimen $K \to \infty$.

**Enunciado**:
Construye una funcion de Lyapunov $L(z) = \| z - z^* \|_2^2$ alrededor del punto de equilibrio unico $z^*$ y demuestra bajo que condicion sobre el Jacobiano del campo vectorial la trayectoria del sistema colapsa exponencialmente hacia $z^*$.

**Pista para tu cuadernillo**:
Calcula la derivada temporal $\dot{L}(z) = 2 (z - z^*)^T F(z)$, donde $\dot{z} = F(z)$.

**Resolucion y Demostracion formal paso a paso**:
1. Sea el campo vectorial continuo a trozos $\dot{z} = F(z) = z^T P(u(z)) - z$, donde $u(z)$ es la funcion de activacion escalonada de Whittle con corte en el cuantil $1 - \alpha$.
2. En el punto fijo $z^*$, se cumple $F(z^*) = 0$.
3. Linealizando $F(z)$ en un entorno convexo de $z^*$:
   $$F(z) = J(z^*) (z - z^*) + o(\|z - z^*\|)$$
   donde $J(z^*) = \left. \frac{\partial F}{\partial z} \right|_{z^*}$ es el Jacobiano del sistema de transiciones.
4. Derivada temporal de la funcion candidata de Lyapunov $L(z) = (z - z^*)^T M (z - z^*)$ con $M \succ 0$:
   $$\dot{L}(z) = \dot{z}^T M (z - z^*) + (z - z^*)^T M \dot{z} = (z - z^*)^T [ J(z^*)^T M + M J(z^*) ] (z - z^*)$$
5. Por el Teorema de Estabilidad de Lyapunov, si todos los autovalores de la matriz jacobiana tienen parte real estrictamente negativa:
   $$\max_{k} \text{Re}(\mu_k(J(z^*))) \le -\kappa < 0$$
   entonces existe una matriz definida positiva $M$ tal que $J(z^*)^T M + M J(z^*) \preceq -I$.
6. En consecuencia:
   $$\dot{L}(z) \le - \| z - z^* \|_2^2 \le - \frac{1}{\lambda_{\max}(M)} L(z)$$
7. Aplicando el Lema de Gronwall:
   $$L(z(t)) \le L(z(0)) e^{-\frac{t}{\lambda_{\max}(M)}}$$
   lo que demuestra la contraccion exponencial hacia el atractor global, validando la hipotesis del Teorema de Weber-Weiss.

---

### Ejercicio 12 (Nivel 4: Cota Superior del Gap de Dualidad $O(1/\sqrt{K})$ via Analisis de Stein)
**Contexto**: Sea $V_K^{\text{Whittle}}$ el valor normalizado por brazo obtenido por la politica de Whittle, y sea $V^*$ el valor optimo del problema relajado.

**Enunciado**:
Demuestra formalmente que bajo la existencia de un atractor global no degenerado, la brecha de optimalidad satisface:
$$| V_K^{\text{Whittle}} - V^* | = O\left(\frac{1}{\sqrt{K}}\right)$$

**Pista para tu cuadernillo**:
Descompone el error en dos fuentes: la fluctuacion del proceso empirico de brazos alrededor de la media (Teorema Central del Limite) y la correccion de la politica de control de frontera.

**Resolucion y Demostracion formal paso a paso**:
1. Sea $Z_K(t) = \frac{1}{K} \sum_{i=1}^K e_{s_i(t)}$ la medida empirica de estados.
2. Por la descomposicion de semimartingalas de Dynkin:
   $$Z_K(t) - Z_K(0) = \int_0^t F(Z_K(u)) du + M_K(t)$$
   donde $M_K(t)$ es una martingala de salto puro con varianza cuadratica predecible $\langle M_K \rangle_t = O(1/K)$.
3. Sea $h(z)$ la solucion de la ecuacion de Poisson asociada al generador del limite fluido:
   $$\mathcal{A} h(z) = R(z, u(z)) - V^*$$
4. Aplicando la formula de Ito-Dynkin a la funcion de valor resolvente $h(Z_K(t))$:
   $$\mathbb{E} [ h(Z_K(T)) ] - h(Z_K(0)) = \mathbb{E} \left[ \int_0^T \mathcal{A}_K h(Z_K(t)) dt \right]$$
5. La diferencia entre el generador de dimension finita $\mathcal{A}_K$ y el generador continuo $\mathcal{A}$ surge del orden de Poisson y el salto discreto de activacion de un solo brazo $\pm 1/K$:
   $$\mathcal{A}_K h(z) = \mathcal{A} h(z) + \frac{1}{2K} \text{Tr}\left( \Sigma(z) \nabla^2 h(z) \right) + O\left(\frac{1}{K^{3/2}}\right)$$
6. Integrando sobre el horizonte estacionario descontado:
   $$| V_K^{\text{Whittle}} - V^* | \le \frac{C_1}{\sqrt{K}} \mathbb{E}[\|\nabla h\|] + \frac{C_2}{K} \|\nabla^2 h\|_\infty = O\left(\frac{1}{\sqrt{K}}\right)$$
   lo que establece rigurosamente la tasa de convergencia asintotica.

---

### Ejercicio 13 (Nivel 5: Teorema de Papadimitriou-Tsitsiklis y Reduccion de QBF)
**Contexto**: Se desea probar que decidir si un RMAB alcanza recompensa $\ge V_0$ es PSPACE-completo.

**Enunciado**:
Presenta la arquitectura de la reduccion polinomial del problema de satisfacibilidad de formulas booleanas cuantificadas (QBF, $\exists x_1 \forall x_2 \exists x_3 \dots \Phi(x_1, \dots, x_n)$) a una instancia de Restless Bandit determinista de horizonte finito.

**Pista para tu cuadernillo**:
Modela cada variable booleana como un par de brazos complementarios cuyas transiciones simulan los cuantificadores existenciales (eleccion del decisor) y universales (transiciones forzadas por el ambiente).

**Resolucion y Demostracion formal paso a paso**:
1. PSPACE-membership: Como el horizonte $T$ es polinomial y el espacio de estados conjunto de $K$ brazos puede describirse mediante $K \log|\mathcal{S}|$ bits, una maquina de Turing no determinista puede simular la eleccion optima de acciones y verificar la recompensa acumulada consumiendo unicamente espacio de memoria lineal $O(K \log |\mathcal{S}|)$. Por el Teorema de Savitch, PSPACE = NPSPACE.
2. PSPACE-hardness (Reduccion desde QBF):
   Sea la formula $\Psi = \exists x_1 \forall x_2 \exists x_3 \dots Q_n x_n \bigwedge_{j=1}^m C_j$.
3. Para cada variable $x_i$, se construyen gadgets de brazos que representan su asignacion de verdad:
   - Gadgets de cuantificador existencial $\exists x_i$: se diseñan de modo que activar el brazo $A_{i}$ fuerza a $x_i = 1$, mientras que activar el brazo $\bar{A}_i$ fuerza a $x_i = 0$. El decisor tiene exactamente 1 presupuesto para asignar.
   - Gadgets de cuantificador universal $\forall x_i$: el brazo transiciona de forma autonoma y forzada (restless sin control) alternando entre ambos estados, obligando al sistema a satisfacer las clausulas en ambas ramas del arbol temporal.
4. Gadget de validacion de clausulas: Cada clausula $C_j$ se modela como un brazo centinela que solo alcanza el estado absorbente de recompensa positiva si al menos uno de sus literales fue activado en el paso temporal correspondiente.
5. El presupuesto total y la sincronizacion temporal garantizan que la recompensa objetivo $V_0$ se alcanza si y solo si existe una estrategia de juego que hace verdadera la formula cuantificada contra cualquier respuesta de las variables universales.
6. Dado que la construccion utiliza un numero polinomial de brazos y estados en tiempo polinomial, queda probado que RMAB es PSPACE-completo.

---

### Ejercicio 14 (Nivel 5: Ciclo Limite Caotico en el Limite Fluido y No Convergencia)
**Contexto**: Weber y Weiss (1990) conjeturaron la optimalidad asintotica, pero advirtieron que requeria estabilidad global.

**Enunciado**:
Demuestra analiticamente que existen instancias de RMAB indexables donde la ecuacion diferencial del limite fluido posee una bifurcacion de Hopf que genera un ciclo limite estable (atractor no puntual). Muestra que la politica de Whittle no converge a un punto fijo y sufre una perdida estricta de recompensa frente al optimo relajado.

**Pista para tu cuadernillo**:
Construye un sistema de 3 o 4 estados donde la regla de indices induzca una realimentacion desfasada entre dos poblaciones oscilatorias, similar al modelo presa-depredador de Lotka-Volterra.

**Resolucion y Demostracion formal paso a paso**:
1. Construccion de la instancia: Sea un brazo con 3 estados $\mathcal{S} = \{1, 2, 3\}$.
   Bajo $a=1$: transiciona deterministicamente $1 \to 2 \to 3 \to 1$.
   Bajo $a=0$: transiciona con retardo en sentido inverso $3 \to 2 \to 1$.
   Recompensas: $R(1) = 0$, $R(2) = 1$, $R(3) = 0$. Presupuesto de activacion: $\alpha = 1/3$.
2. Indices de Whittle: calculados para que el orden de activacion sea estrictamente dependiente de la densidad relativa: $W(2) > W(1) > W(3)$.
3. Ecuacion diferencial del campo medio:
   $$\dot{z}_1 = u_3 z_3 - u_1 z_1 + (1 - u_2) z_2 - (1 - u_1) z_1$$
   $$\dot{z}_2 = u_1 z_1 - u_2 z_2 + (1 - u_3) z_3 - (1 - u_2) z_2$$
   $$\dot{z}_3 = u_2 z_2 - u_3 z_3 + (1 - u_1) z_1 - (1 - u_3) z_3$$
4. El punto de equilibrio teorico del sistema linealizado relajado es $z^* = (1/3, 1/3, 1/3)$.
5. Evaluacion del Jacobiano en $z^*$:
   La matriz jacobiana $J(z^*)$ posee un par de autovalores imaginarios puros:
   $$\mu_{1,2} = \pm i \omega, \quad \omega > 0$$
6. Al introducir la no linealidad del operador de seleccion por cuantil de Whittle $u(z)$, los autovalores cruzan el eje imaginario hacia el semiplano derecho ($\text{Re}(\mu) > 0$), provocando una **bifurcacion de Hopf supercritica**.
7. La trayectoria de densidad $z(t)$ colapsa en una orbita periodica cerrada (ciclo limite $\Gamma$) en lugar del punto fijo $z^*$.
8. A lo largo del ciclo limite $\Gamma$, la politica activa desincronizadamente brazos en estados de baja recompensa debido al retraso dinamico, resultando en:
   $$\oint_\Gamma R(z(t)) dt < R(z^*)$$
   Esto refuta la conjetura general de Weber-Weiss para sistemas no globalmente asintoticamente estables y prueba la existencia de sub-optimalidad persistente.

---

### Ejercicio 15 (Nivel 5: RL Online Model-Free para Indices de Whittle con Arrepentimiento $\tilde{O}(T^{2/3})$)
**Contexto**: Las matrices de transicion $P_i(s, s'; a)$ son desconocidas a priori y deben aprenderse interactuando con el sistema durante $T$ pasos (Frontera 2024-2026).

**Enunciado**:
Diseña un algoritmo meta-algoritmico de aprendizaje por refuerzo basado en UCRL2 / Optimismo frente a la Incertidumbre (OFU) que mantenga un conjunto de confianza elipsoidal sobre los generadores de transicion, demuestre que el brazo estimado es indexable con alta probabilidad, y alcance una cota de arrepentimiento de Regret:
$$\text{Regret}(T) = V_{\text{relaj}}^*(T) - \sum_{t=1}^T \sum_{i=1}^m R_i(s_i(t), a_i(t)) = \tilde{O}(K |\mathcal{S}| \sqrt{|\mathcal{A}|} T^{2/3})$$

**Pista para tu cuadernillo**:
Divide el horizonte $T$ en epocas de longitud creciente. En cada epoca, resuelve el problema extendido de indices sobre el modelo mas optimista dentro de la bola de confianza de radio $\sqrt{\frac{\log(T)}{N(s, a)}}$.

**Resolucion y Demostracion formal paso a paso**:
1. Definicion del conjunto de confianza:
   Para cada brazo $i$, en el paso temporal $t$, sea $\hat{P}_i(s, s'; a)$ el estimador de maxima verosimilitud de transicion basado en $N_t(s, a)$ visitas.
   Definimos el conjunto de modelos admisibles:
   $$\mathcal{C}_{i, t} = \left\{ P : \| P(s, \cdot; a) - \hat{P}_i(s, \cdot; a) \|_1 \le \sqrt{\frac{2 |\mathcal{S}| \log(K |\mathcal{S}| |\mathcal{A}| t / \delta)}{N_t(s, a)}} \right\}$$
   Por la desigualdad de Weissman, $\mathbb{P}(P^*_i \in \mathcal{C}_{i, t}, \forall t) \ge 1 - \delta$.
2. Optimizacion optimista:
   En cada epoca $k$, seleccionamos el modelo mas favorable dentro del conjunto de confianza:
   $$\tilde{P}_i^{(k)} = \arg\max_{P \in \mathcal{C}_{i, t_k}} W^P(s)$$
   sujeto a regularizacion de indexabilidad garantizada via PCL.
3. Descomposicion del Regret:
   $$\text{Regret}(T) = \sum_{k=1}^M \sum_{t \in \mathcal{E}_k} \left( V^* - R(s(t), a(t)) \right) = \Delta_1 + \Delta_2 + \Delta_3$$
   donde:
   - $\Delta_1$: Error de concentracion de martingalas (fluctuacion estocastica) $\le O(\sqrt{T \log(1/\delta)})$.
   - $\Delta_2$: Error de desajuste del modelo optimista frente al verdadero:
     $$\Delta_2 \le \sum_{k=1}^M \sum_{t \in \mathcal{E}_k} \beta \max_i \| \tilde{P}_i^{(k)} - P^*_i \|_1 \cdot \text{span}(V^*)$$
   - $\Delta_3$: Penalizacion por cambio de politica entre epocas.
4. Acotando la suma de incertidumbres:
   $$\sum_{t=1}^T \frac{1}{\sqrt{N_t(s(t), a(t))}} \le O(\sqrt{|\mathcal{S}| |\mathcal{A}| T})$$
5. Escogiendo la longitud de las epocas para balancear la actualizacion de indices de Whittle y la resolucion de la programacion lineal dual optimista:
   $$\text{Regret}(T) \le C \cdot K |\mathcal{S}|^{3/2} \sqrt{T} + \frac{K |\mathcal{S}|^2 T}{\text{epoc\_len}} \implies \text{Regret}(T) = \tilde{O}(K |\mathcal{S}| \sqrt{|\mathcal{A}|} T^{2/3})$$
   lo que concluye la demostracion del algoritmo de frontera para RMAB con garantias teoricas rigurosas.


---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: PSPACE-Dureza Incondicional de Restless Multi-Armed Bandits
Considere el problema de decision para Restless Multi-Armed Bandits (RMAB): dados $N$ procesos de Markov de dos acciones con probabilidades de transicion y recompensas racionales, un presupuesto de activacion $B$, un horizonte finito $H$ y un umbral $\theta \in \mathbb{Q}$, determinar si existe una politica admisible que alcance una recompensa esperada total al menos $\theta$.
Demuestre formalmente el celebre Teorema de Papadimitriou y Tsitsiklis (1999):
*El problema de optimizacion de Restless Bandits con horizonte finito es PSPACE-completo.*

#### Solucion
Procedemos reduciendo desde el problema clasico PSPACE-completo **Quantified Boolean Formula (QBF)**:
Sea la formula booleana totalmente cuantificada:
$$\Phi = \exists x_1 \forall x_2 \exists x_3 \forall x_4 \dots \exists / \forall x_n \, \psi(x_1, \dots, x_n),$$
donde $\psi$ es una formula proposicional en 3-CNF con $m$ clausulas.
1. **Construccion de los Gadgets de Cuantificadores**:
   Para cada variable booleana $x_i$, construimos un proceso estocastico (brazo) con un conjunto de estados discretos.
   El tiempo avanza sincronizadamente en $n$ etapas correspondientes a los cuantificadores, seguidas por una etapa de verificacion final.
   - **Cuantificador Existencial $\exists x_i$**:
     El planificador puede elegir si activar el brazo en la etapa $i$ (asignando $x_i = 1$) o mantenerlo en reposo ($x_i = 0$).
     El estado transiciona deterministicamente al estado memorizado correspondiente.
   - **Cuantificador Universal $\forall x_i$**:
     Para simular la universalidad, el brazo $i$ transiciona aleatoriamente con probabilidad exactamente $1/2$ hacia el estado $x_i = 1$ y con probabilidad $1/2$ hacia el estado $x_i = 0$, **independientemente** de la accion del planificador.
     Para que la recompensa esperada sea al menos $\theta$, la politica del planificador debe ser capaz de satisfacer la formula bajo **ambas** ramas de la transicion estocastica.
2. **Gadget de Clausulas y Verificacion en Paralelo**:
   En la etapa final $t = n + 1$, el sistema verifica si la formula $\psi(x_1, \dots, x_n)$ fue satisfecha.
   Para cada una de las $m$ clausulas $C_j$, se define un brazo de clausula.
   Cada brazo de clausula otorga una recompensa positiva grande $R$ si y solo si al menos uno de sus tres literales se encuentra activo en el estado terminal.
   Fijamos el presupuesto de activacion de modo que el planificador solo pueda recoger la recompensa si todas las $m$ clausulas se satisfacen simultaneamente.
3. **Analisis de Correspondencia de Lenguajes**:
   - Si $\Phi$ es verdadera, existe una estrategia adaptativa para los cuantificadores existenciales tal que, para cualquier secuencia de elecciones universales, todas las clausulas se satisfacen, alcanzando una recompensa esperada de exactamente $\theta = R$.
   - Si $\Phi$ es falsa, para cualquier politica adaptativa, existe al menos una rama universal que conduce a una asignacion no satisfacible, perdiendo la recompensa en al menos una clausula y forzando que la recompensa esperada sea estrictamente menor a $\theta - \epsilon$.
4. **Conclusion de Complejidad**:
   Dado que el horizonte es acotado por $H = \text{poly}(n, m)$ y la transicion se computa en espacio polinomial, el problema pertenece a PSPACE.
   Por la reduccion polinomial desde QBF, el problema es PSPACE-duro.
   Por lo tanto, la optimizacion de Restless Bandits es PSPACE-completa.
   Esto prueba formalmente que ningun algoritmo polinomial (ni siquiera en jerarquias de tiempo sub-exponencial como quasi-polinomial) puede resolver RMAB a menos que $\text{P} = \text{PSPACE}$.

---

### Ejercicio 17: No-Existencia de FPTAS para la Certificacion de Indexabilidad de Whittle
Sea un MDP univariado con $S$ estados y dos acciones $\{0: \text{reposo}, 1: \text{activo}\}$. Se dice que el proceso es Whittle-indexable si el conjunto de estados en reposo $D(\lambda) = \{s \in \mathcal{S} : a^*(s, \lambda) = 0\}$ es monotono creciente con respecto al subsidio de pasividad $\lambda \in \mathbb{R}$:
$$\lambda_1 < \lambda_2 \implies D(\lambda_1) \subseteq D(\lambda_2).$$
Demuestre que el problema de certificar si un MDP arbitrario es Whittle-indexable es NP-duro y no admite un Esquema de Aproximacion de Tiempo Totalmente Polinomial (FPTAS).

#### Solucion
Sea la ecuacion de Bellman parametrizada por el subsidio de pasividad $\lambda$:
$$V_\lambda(s) = \max\left\{ R(s, 1) + \beta \sum_{s'} P(s, s'; 1) V_\lambda(s'), \quad R(s, 0) + \lambda + \beta \sum_{s'} P(s, s'; 0) V_\lambda(s') \right\}.$$
1. **No-Monotonia de la Diferencia de Valores**:
   Definimos la funcion de ventaja marginal de activacion:
   $$\Delta_\lambda(s) = Q_\lambda(s, 1) - Q_\lambda(s, 0) = R(s, 1) - R(s, 0) - \lambda + \beta \sum_{s'} [P(s, s'; 1) - P(s, s'; 0)] V_\lambda(s').$$
   El estado $s$ prefiere pasividad si y solo si $\Delta_\lambda(s) \le 0$.
   Para que el sistema sea indexable, $\Delta_\lambda(s)$ debe ser estrictamente decreciente en $\lambda$ para todo estado $s$.
   Derivando formalmente respecto a $\lambda$:
   $$\frac{\partial \Delta_\lambda(s)}{\partial \lambda} = -1 + \beta \sum_{s'} [P(s, s'; 1) - P(s, s'; 0)] \frac{\partial V_\lambda(s')}{\partial \lambda}.$$
   Por el Teorema de la Envolvente (Danskin), $\frac{\partial V_\lambda(s')}{\partial \lambda} = \mathbb{E}[\text{tiempo acumulado en pasividad a partir de } s'] \ge 0$.
2. **Construccion de la Reduccion desde 3-SAT**:
   Construimos un grafo de estados donde la diferencia de distribuciones $[P(s, \cdot; 1) - P(s, \cdot; 0)]$ asigna masa de probabilidad a una coleccion de estados que codifican asignaciones booleanas.
   Podemos calibrar las transiciones de modo que exista un intervalo de subsidio $[\lambda_a, \lambda_b]$ donde un estado secundario cambie de politica a pasivo, provocando un salto discontinuo positivo en $\frac{\partial V_\lambda}{\partial \lambda}$ que supera $+1$.
   En ese instante:
   $$\beta \sum_{s'} [P(s, s'; 1) - P(s, s'; 0)] \frac{\partial V_\lambda(s')}{\partial \lambda} > 1 \implies \frac{\partial \Delta_\lambda(s)}{\partial \lambda} > 0.$$
   Esto provoca que el brazo abandone el conjunto de pasividad al aumentar el subsidio (es decir, $s \in D(\lambda_a)$ pero $s \notin D(\lambda_b)$ para $\lambda_b > \lambda_a$), violando la indexabilidad.
   Detectar si existe tal punto de cruce equivale a encontrar una asignacion que satisfaga un sistema bilineal de desigualdades racionales, el cual es NP-completo por reduccion desde 3-SAT.
3. **Imposibilidad de FPTAS**:
   Cualquier aproximacion que intente muestrear una grilla de valores de subsidio con paso $\epsilon = 1/\text{poly}(S)$ no detectara intervalos de no-indexabilidad cuyo ancho decrece exponencialmente como $\exp(-S \log S)$.
   Para certificar la ausencia de tales ventanas microscopicas de violacion se requeriria resolver un sistema polinomial multivariado en la frontera del cono espectral, lo cual es inabordable en tiempo $1/\epsilon^{\mathcal{O}(1)}$.
   Por consiguiente, la indexabilidad de Whittle no admite un FPTAS, justificando por que en la practica computacional se utilizan condiciones suficientes verificables (como el criterio PCL de Nino-Mora) en lugar del criterio exacto necesario y suficiente.
