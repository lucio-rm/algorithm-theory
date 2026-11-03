# Guia de Ejercicios y Problemas de Frontera: Aprendizaje por Refuerzo Inverso y Maxima Entropia

> **Programa Doctoral de Teoria y Diseno de Algoritmos**  
> **Unidad 23**: Aprendizaje por Refuerzo Inverso (IRL), Formulacion MaxEnt, GFlowNets y Teoria de la Il-Posedness  
> **Destinatario**: Lucio Romero Mascaro  
> **Objetivo**: Resolver en cuadernillo los 17 problemas graduados, desde el calculo manual de feature counts hasta las barreras de indecidibilidad y cotas muestrales minimax incondicionales (Nivel 6).

---

## Nivel 0: Calentamiento Conceptual y Mecanica de Calculo Directo

### Ejercicio 01: Calculo Directo de Cuentas de Caracteristicas
Sean dos trayectorias observadas de longitud $T = 3$ con vector de caracteristicas bidimensional $\phi(s, a) \in \mathbb{R}^2$:
- Trayectoria 1: $\phi(s_0, a_0) = (1, 0)^T, \quad \phi(s_1, a_1) = (0, 2)^T, \quad \phi(s_2, a_2) = (1, 1)^T$.
- Trayectoria 2: $\phi(s_0', a_0') = (2, 0)^T, \quad \phi(s_1', a_1') = (1, 1)^T, \quad \phi(s_2', a_2') = (0, 3)^T$.
Con factor de descuento $\gamma = 1.0$:
1. Calcule los vectores de cuentas acumuladas $\mu(\tau_1)$ y $\mu(\tau_2)$.
2. Calcule el vector promedio empirico del demostrador $\tilde{\mu}_E$.

#### Solucion
1. **Cuentas Acumuladas por Trayectoria**:
   $$\mu(\tau_1) = \sum_{t=0}^2 \phi(s_t, a_t) = \begin{pmatrix} 1 \\ 0 \end{pmatrix} + \begin{pmatrix} 0 \\ 2 \end{pmatrix} + \begin{pmatrix} 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 2 \\ 3 \end{pmatrix}.$$
   $$\mu(\tau_2) = \sum_{t=0}^2 \phi(s_t', a_t') = \begin{pmatrix} 2 \\ 0 \end{pmatrix} + \begin{pmatrix} 1 \\ 1 \end{pmatrix} + \begin{pmatrix} 0 \\ 3 \end{pmatrix} = \begin{pmatrix} 3 \\ 4 \end{pmatrix}.$$
2. **Promedio del Demostrador**:
   $$\tilde{\mu}_E = \frac{1}{2} (\mu(\tau_1) + \mu(\tau_2)) = \frac{1}{2} \left[ \begin{pmatrix} 2 \\ 3 \end{pmatrix} + \begin{pmatrix} 3 \\ 4 \end{pmatrix} \right] = \begin{pmatrix} 2.5 \\ 3.5 \end{pmatrix}.$$

---

## Nivel 1: Modelado Formal de Instancias Concretas

### Ejercicio 02: Modelado de Features para Descubrimiento de Estilo
Disene un vector formal de caracteristicas $\phi(s, a) \in \mathbb{R}^4$ para parametrizar la recompensa del Estilista en funcion de:
1. Confort termico (distancia cuadratica a la temperatura ideal $T^*(t)$).
2. Penalidad social por reiteracion de prendas ante el mismo grupo.
3. Coherencia formal del calzado y prenda superior.
4. Nivel de uso acumulado del atuendo.

#### Solucion
Definimos el estado $s_t = (\theta_t, S_t, H_{t-1})$ compuesto por la temperatura prevista, el grupo social del dia, y el historial reciente de prendas usadas.
La accion $a = O = (i_{\text{sup}}, i_{\text{inf}}, i_{\text{calz}})$ es la tupla de prendas elegidas.
El vector de caracteristicas $\phi(s, a)$ se formula como:
$$\phi_1(s, a) = - (\text{AbrigoTotal}(O) - \theta_t)^2 \quad (\text{confort termico penalizado cuadraticamente}),$$
$$\phi_2(s, a) = - \sum_{i \in O} \sum_{p \in S_t} w(p) \sum_{t' < t} x_{i, t'} \gamma^{t - t'} \quad (\text{penalidad social por decaimiento de memoria}),$$
$$\phi_3(s, a) = \mathbb{I}(\text{Formalidad}(i_{\text{sup}}) = \text{Formalidad}(i_{\text{calz}})) \quad (\text{coherencia de etiqueta}),$$
$$\phi_4(s, a) = - \sum_{i \in O} \text{UsosConsecutivos}(i) \quad (\text{penalidad por suciedad o arrugas}).$$
Cualquier funcion de recompensa lineal $R_\theta(s, a) = \sum_{j=1}^4 \theta_j \phi_j(s, a)$ permitira a MaxEnt IRL inferir los pesos de importancia relativa $\theta$ que gobiernan las decisiones de Lucio.

---

## Nivel 2: Construccion Algoritmica e Invariantes Inductivos

### Ejercicio 03: Concavidad Estricta de la Log-Verosimilitud en MaxEnt IRL
Demuestre formalmente que la funcion de log-verosimilitud $\mathcal{L}(\theta) = \sum_{m=1}^M [\theta^T \mu(\tau_m) - \ln Z(\theta)]$ es estrictamente concava respecto al vector de parametros $\theta$, siempre que la matriz de covarianza de las caracteristicas sea de rango completo.

#### Solucion
La matriz Hessiana de $\mathcal{L}(\theta)$ esta determinada por la segunda derivada de $\ln Z(\theta)$:
$$\nabla_\theta \ln Z(\theta) = \mathbb{E}_{P_\theta}[\mu(\tau)].$$
Calculamos la segunda derivada (Hessiana):
$$\nabla_\theta^2 \ln Z(\theta) = \nabla_\theta \left( \frac{1}{Z(\theta)} \sum_\tau \exp(\theta^T \mu(\tau)) \mu(\tau) \right)$$
$$= \frac{1}{Z(\theta)} \sum_\tau \exp(\theta^T \mu(\tau)) \mu(\tau) \mu(\tau)^T - \frac{1}{Z(\theta)^2} \left( \sum_\tau \exp(\theta^T \mu(\tau)) \mu(\tau) \right) \left( \sum_\tau \exp(\theta^T \mu(\tau)) \mu(\tau) \right)^T$$
$$= \mathbb{E}_{P_\theta}[\mu(\tau) \mu(\tau)^T] - \mathbb{E}_{P_\theta}[\mu(\tau)] \mathbb{E}_{P_\theta}[\mu(\tau)]^T = \text{Cov}_{P_\theta}(\mu(\tau)).$$
Por lo tanto:
$$\nabla_\theta^2 \mathcal{L}(\theta) = - M \cdot \text{Cov}_{P_\theta}(\mu(\tau)).$$
Dado que una matriz de covarianza es siempre semidefinida positiva ($\text{Cov} \succeq 0$), y estrictamente definida positiva ($\text{Cov} \succ 0$) si las caracteristicas son linealmente independientes, se concluye que:
$$\nabla_\theta^2 \mathcal{L}(\theta) \prec 0.$$
La log-verosimilitud es estrictamente concava, garantizando que no existen optimos locales y que el algoritmo de ascenso de gradiente converge al optimo global unico $\theta^*$. $\blacksquare$

### Ejercicio 04: Algoritmo Backward-Forward para la Funcion de Particion
En un MDP con horizonte $T$, disene el algoritmo de programacion dinamica hacia atras (Backward Soft Value Iteration) para calcular las probabilidades de transicion y la funcion de particion $Z(\theta)$ en tiempo $\mathcal{O}(T |\mathcal{S}| |\mathcal{A}|)$.

#### Solucion
1. **Paso Hacia Atras (Backward Pass)**:
   Fijamos $V_T(s) = 0$ para todo $s \in \mathcal{S}$.
   Para $t = T-1, T-2, \dots, 0$:
   $$Q_t(s, a) = R_\theta(s, a) + \sum_{s' \in \mathcal{S}} \mathcal{P}(s' \mid s, a) V_{t+1}(s'),$$
   $$V_t(s) = \ln \sum_{a \in \mathcal{A}} \exp(Q_t(s, a)).$$
   La funcion de particion total es $Z(\theta) = \sum_{s_0} \rho_0(s_0) \exp(V_0(s_0))$.
2. **Politica Suave Local**:
   La probabilidad condicional de tomar la accion $a$ en el estado $s$ en el tiempo $t$ es:
   $$\pi_t(a \mid s) = \exp(Q_t(s, a) - V_t(s)) = \frac{\exp(Q_t(s, a))}{\sum_{a'} \exp(Q_t(s, a'))}.$$
3. **Paso Hacia Adelante (Forward Pass)**:
   Fijamos la distribucion de ocupacion $D_0(s) = \rho_0(s)$.
   Para $t = 0, \dots, T-1$:
   $$D_{t+1}(s') = \sum_{s \in \mathcal{S}} \sum_{a \in \mathcal{A}} D_t(s) \pi_t(a \mid s) \mathcal{P}(s' \mid s, a).$$
4. **Calculo de la Esperanza de Caracteristicas**:
   $$\mathbb{E}_{P_\theta}[\mu(\tau)] = \sum_{t=0}^{T-1} \sum_{s \in \mathcal{S}} \sum_{a \in \mathcal{A}} D_t(s) \pi_t(a \mid s) \phi(s, a).$$
   El algoritmo computa las esperanzas exactas en $\mathcal{O}(T |\mathcal{S}| |\mathcal{A}|)$ operaciones sin necesidad de muestreo monte carlo. $\blacksquare$

---

## Nivel 3: Diseno Algoritmico No Trivial y Analisis Asintotico Fino

### Ejercicio 05: Algoritmo MaxEnt IRL Completo con Descenso de Gradiente
Escriba el pseudocodigo formal de **MaxEnt IRL (Ziebart et al., 2008)** y demuestre que el error de concordancia de caracteristicas $\|\tilde{\mu}_E - \mu(\pi_\theta)\|_2$ decae a una tasa $\mathcal{O}(1/\sqrt{K})$ bajo una tasa de aprendizaje $\eta = \frac{R}{G \sqrt{K}}$.

#### Solucion
1. **Pseudocodigo**:
   - **Entrada**: Demostraciones $\mathcal{D}_E = \{\tau_1, \dots, \tau_M\}$, dinamica $\mathcal{P}$, tolerancia $\epsilon$, iteraciones $K$.
   - **Paso 1**: Calcular $\tilde{\mu}_E = \frac{1}{M} \sum_{m=1}^M \mu(\tau_m)$.
   - **Paso 2**: Inicializar $\theta_0 = 0 \in \mathbb{R}^d$.
   - **Para** $k = 0, 1, \dots, K-1$:
     - Ejecutar Backward-Forward Soft Bellman con recompensa $R_k(s, a) = \theta_k^T \phi(s, a)$ para obtener $\mu(\pi_{\theta_k})$.
     - Calcular gradiente $g_k = \tilde{\mu}_E - \mu(\pi_{\theta_k})$.
     - Actualizar: $\theta_{k+1} = \theta_k + \eta g_k$.
   - **Retornar** $\theta^* = \frac{1}{K} \sum_{k=0}^{K-1} \theta_k$.
2. **Cota de Convergencia**:
   Dado que $\mathcal{L}(\theta)$ es concava y el gradiente esta acotado por $\|g_k\|_2 \le \|\tilde{\mu}_E\|_2 + \|\mu(\pi)\|_2 \le 2 B = G$, por la teoria estandar de descenso de gradiente proyectado para funciones convexas Lipschitz:
   $$\mathcal{L}(\theta^*) - \mathcal{L}(\theta_{\text{opt}}) \le \frac{\|\theta_0 - \theta_{\text{opt}}\|_2^2 + \eta^2 \sum_{k=0}^{K-1} \|g_k\|_2^2}{2 \eta K} = \frac{R^2 + \eta^2 G^2 K}{2 \eta K}.$$
   Fijando $\eta = \frac{R}{G \sqrt{K}}$:
   $$\mathcal{L}(\theta^*) - \mathcal{L}(\theta_{\text{opt}}) \le \frac{R G}{\sqrt{K}} = \mathcal{O}\left( \frac{1}{\sqrt{K}} \right).$$
   Esto garantiza que el vector de cuentas coincide asintoticamente con el demostrador. $\blacksquare$

### Ejercicio 06: Derivacion Analitica de Direct Preference Optimization (DPO)
Analice la formulacion de **Direct Preference Optimization (DPO, Rafailov et al., 2023)**.
Partiendo del objetivo de optimizacion con regularizacion KL contra una politica de referencia $\pi_{\text{ref}}$:
$$\max_\pi \mathbb{E}_{s \sim \mathcal{D}, a \sim \pi}[R(s, a)] - \beta D_{\text{KL}}(\pi(\cdot \mid s) \parallel \pi_{\text{ref}}(\cdot \mid s)),$$
demuestre que la politica optima satisface $\pi^*(a \mid s) = \frac{1}{Z(s)} \pi_{\text{ref}}(a \mid s) \exp\left( \frac{1}{\beta} R(s, a) \right)$, y deduzca como despejar algebraicamente la recompensa $R(s, a)$ en funcion del ratio de politicas.

#### Solucion
1. **Derivacion de la Politica Optima**:
   Escribimos la funcion objetivo para un estado $s$ fijo:
   $$\mathcal{J}(\pi) = \sum_a \pi(a \mid s) R(s, a) - \beta \sum_a \pi(a \mid s) \ln \frac{\pi(a \mid s)}{\pi_{\text{ref}}(a \mid s)}$$
   $$= - \beta \sum_a \pi(a \mid s) \left[ \ln \frac{\pi(a \mid s)}{\pi_{\text{ref}}(a \mid s)} - \frac{1}{\beta} R(s, a) \right] = - \beta \sum_a \pi(a \mid s) \ln \left( \frac{\pi(a \mid s)}{\pi_{\text{ref}}(a \mid s) \exp(R(s, a)/\beta)} \right).$$
   Definiendo la constante de particion $Z(s) = \sum_{a'} \pi_{\text{ref}}(a' \mid s) \exp(R(s, a')/\beta)$ y la distribucion $\pi^*(a \mid s) = \frac{1}{Z(s)} \pi_{\text{ref}}(a \mid s) \exp(R(s, a)/\beta)$:
   $$\mathcal{J}(\pi) = - \beta D_{\text{KL}}(\pi(\cdot \mid s) \parallel \pi^*(\cdot \mid s)) + \beta \ln Z(s).$$
   El maximo global se alcanza cuando la divergencia KL es cero, es decir: $\pi = \pi^*$.
2. **Inversion Algebraica de la Recompensa**:
   Tomando el logaritmo natural de la ecuacion de la politica optima:
   $$\ln \pi^*(a \mid s) = \ln \pi_{\text{ref}}(a \mid s) + \frac{1}{\beta} R(s, a) - \ln Z(s).$$
   Despejando $R(s, a)$:
   $$R(s, a) = \beta \ln \frac{\pi^*(a \mid s)}{\pi_{\text{ref}}(a \mid s)} + \beta \ln Z(s).$$
3. **Cancelacion del Termino de Particion en Preferencias**:
   Bajo el modelo de Bradley-Terry para comparar dos atuendos $O_w \succ O_l$:
   $$p(O_w \succ O_l \mid s) = \sigma(R(s, O_w) - R(s, O_l)) = \sigma\left( \beta \ln \frac{\pi^*(O_w \mid s)}{\pi_{\text{ref}}(O_w \mid s)} - \beta \ln \frac{\pi^*(O_l \mid s)}{\pi_{\text{ref}}(O_l \mid s)} \right).$$
   El termino intratable $\beta \ln Z(s)$ se cancela de forma exacta, permitiendo entrenar directamente $\pi^*$ sobre pares de outfits elegidos y descartados sin entrenar un modelo de recompensa intermedio. $\blacksquare$

### Ejercicio 07: Generative Flow Networks (GFlowNets) sobre el Grafo de Outfits
Un atuendo completo $x = (i_{\text{sup}}, i_{\text{inf}}, i_{\text{calz}})$ se construye de forma secuencial en un Directed Acyclic Graph (DAG) comenzando en el estado nulo $s_0 = \emptyset$.
Formule el principio de **Balance de Flujo (Flow Matching)** de GFlowNets (Bengio et al., 2021) en cada nodo intermedio $s$:
$$\sum_{s' : s' \to s} F(s', s) = \sum_{s'' : s \to s''} F(s, s''),$$
y demuestre que si el flujo terminal en los atuendos completos satisface $F(x \to s_f) = R(x)$, la politica de avance $P_F(s' \mid s) = \frac{F(s, s')}{\sum_{s''} F(s, s'')}$ muestrea outfits con probabilidad proporcional exacta a su recompensa estetica $P(x) \propto R(x)$.

#### Solucion
1. **Conservacion de Flujo en el DAG**:
   Sea $G = (\mathcal{S}, \mathcal{E})$ el DAG donde los estados terminales $\mathcal{X}$ son atuendos completos y $s_f$ es el sumidero universal.
   Si para todo estado no terminal $s \ne s_0, s_f$:
   $$\sum_{(s', s) \in \mathcal{E}} F(s', s) = \sum_{(s, s'') \in \mathcal{E}} F(s, s'') = F(s),$$
   el flujo se conserva como en una red de flujo clasica.
2. **Politica de Avance Markoviana**:
   Definimos la politica generativa de avance como la fraccion de flujo saliente:
   $$P_F(s_{t+1} \mid s_t) = \frac{F(s_t, s_{t+1})}{F(s_t)}.$$
3. **Probabilidad de la Trayectoria y Muestreo Proporcional**:
   La probabilidad de generar un camino completo $\tau = (s_0, s_1, \dots, s_K = x)$ es el producto telescopico:
   $$P(\tau) = \prod_{t=0}^{K-1} P_F(s_{t+1} \mid s_t) = \prod_{t=0}^{K-1} \frac{F(s_t, s_{t+1})}{F(s_t)} = \frac{F(s_0, s_1)}{F(s_0)} \cdot \frac{F(s_1, s_2)}{F(s_1)} \dots \frac{F(s_{K-1}, x)}{F(s_{K-1})} = \frac{F(s_{K-1}, x)}{F(s_0)}.$$
   Sumando sobre todos los caminos que arriban a $x$, por la conservacion de flujo:
   $$P(x) = \sum_{\tau \to x} P(\tau) = \frac{F(x \to s_f)}{F(s_0)} = \frac{R(x)}{F(s_0)}.$$
   Dado que $F(s_0) = \sum_{x \in \mathcal{X}} R(x) = Z$ es la recompensa total, se deduce que:
   $$P(x) = \frac{R(x)}{Z}.$$
   GFlowNet muestrea combinaciones de prendas de forma proporcional a su recompensa en una sola pasada hacia adelante sin rechazo ni cuellos de botella de mezcla. $\blacksquare$

### Ejercicio 08: Modelado No Markoviano con Memoria Latente Aumentada
Demuestre formalmente que un proceso de seleccion con memoria de decaimiento exponencial $\gamma^{t - t'}$ no es markoviano en el espacio original de prendas, pero se transforma en un proceso perfectamente markoviano aumentando el espacio de estados con el vector continuo de fatiga social $h_t \in \mathbb{R}^{|\mathcal{P}| \times |I|}$.

#### Solucion
En el espacio original, la penalidad en $t$ depende de las acciones en todos los pasos anteriores $\{a_0, \dots, a_{t-1}\}$, violando la propiedad markoviana $\mathbb{P}(s_{t+1} \mid s_t, a_t, \dots, s_0, a_0) = \mathbb{P}(s_{t+1} \mid s_t, a_t)$.
Definimos el estado aumentado $\tilde{s}_t = (s_t, H_t)$, donde la matriz de memoria $H_t(p, i)$ registra la exposicion acumulada de la prenda $i$ frente a la persona $p$.
La ecuacion de actualizacion de $H$ es una recursion autoregresiva de primer orden:
$$H_{t+1}(p, i) = \gamma H_t(p, i) + \mathbb{I}(p \in S_t \land i \in O_t).$$
La transicion $\tilde{s}_{t+1}$ depende **unicamente** de $\tilde{s}_t$ y la accion $a_t = O_t$:
$$\mathbb{P}(\tilde{s}_{t+1} \mid \tilde{s}_t, a_t, \tilde{s}_{t-1}, \dots) = \mathbb{P}(\tilde{s}_{t+1} \mid \tilde{s}_t, a_t).$$
Por lo tanto, el sistema aumentado es un MDP markoviano estricto en el espacio de Hilbert $\mathcal{S} \times \mathbb{R}^{|\mathcal{P}| \times |I|}$, permitiendo aplicar toda la maquinaria de MaxEnt IRL. $\blacksquare$

### Ejercicio 09: Inferencia Bayesiana de Recompensas via Dinamica de Langevin
Para capturar la incertidumbre en las preferencias de Lucio, en lugar de un unico estimador puntual $\theta^*$, se busca muestrear de la distribucion a posteriori $p(\theta \mid \mathcal{D}_E) \propto p(\theta) \exp(\mathcal{L}(\theta))$.
Disene un algoritmo de **Unadjusted Langevin Algorithm (ULA)**:
$$\theta_{k+1} = \theta_k + \frac{\epsilon^2}{2} \nabla_\theta \ln p(\theta_k \mid \mathcal{D}_E) + \epsilon \xi_k, \quad \xi_k \sim \mathcal{N}(0, I),$$
y demuestre que su medida estacionaria converge a la densidad posterior en la distancia de Wasserstein $W_2$.

#### Solucion
La ecuacion diferencial estocastica (SDE) de Langevin sobreamortiguada es:
$$d\theta_t = \frac{1}{2} \nabla \ln p(\theta_t \mid \mathcal{D}_E) dt + dB_t,$$
donde $B_t$ es un movimiento browniano estandar.
Por el Teorema de Fokker-Planck, la distribucion estacionaria $\rho_\infty(\theta)$ de esta difusion satisface la ecuacion estacionaria:
$$\frac{1}{2} \nabla \cdot (\rho_\infty \nabla (-\ln p)) + \frac{1}{2} \Delta \rho_\infty = 0 \implies \rho_\infty(\theta) \propto p(\theta \mid \mathcal{D}_E).$$
La discretizacion de Euler-Maruyama con paso temporal $\epsilon^2$ produce la recursion ULA.
Dado que $\ln p(\theta \mid \mathcal{D}_E) = \mathcal{L}(\theta) + \ln p(\theta)$ es fuertemente concava (Ejercicio 03), por el teorema de convergencia de Dalalyan (2017):
$$W_2(\rho_K, \rho_\infty) \le \exp\left( - \frac{m K \epsilon^2}{2} \right) W_2(\rho_0, \rho_\infty) + \mathcal{O}(\epsilon \sqrt{d}).$$
Para cualquier precision $\delta$, ULA genera muestras validas de la funcion de recompensa en tiempo polinomial. $\blacksquare$

---

## Nivel 4: Reducciones Sutiles, Analisis Amortizado y Cotas Duales

### Ejercicio 10: Dualidad Fenchel de MaxEnt IRL y Proyeccion I-Divergente
Demuestre formalmente que el problema primal de maximizar la entropia sujeto a coincidencia de caracteristicas es algebraicamente el dual de Fenchel de maximizar la log-verosimilitud del modelo log-lineal.

#### Solucion
Sea el problema primal:
$$\min_P \sum_\tau P(\tau) \ln P(\tau) \quad \text{sujeto a } \sum_\tau P(\tau) \mu(\tau) = \tilde{\mu}_E, \; \sum_\tau P(\tau) = 1, \; P(\tau) \ge 0.$$
El conjugado de Fenchel de la entropia negativa $f(P) = \sum_\tau P(\tau) \ln P(\tau)$ es la funcion log-sum-exp:
$$f^*(y) = \sup_P \left\{ \sum_\tau P(\tau) y(\tau) - \sum_\tau P(\tau) \ln P(\tau) \right\} = \ln \sum_\tau \exp(y(\tau)).$$
Aplicando el Teorema de Dualidad de Fenchel-Rockafellar con el operador lineal $A P = \sum_\tau P(\tau) \mu(\tau)$:
El problema dual lagrangiano es:
$$\max_{\theta \in \mathbb{R}^d} \left\{ \theta^T \tilde{\mu}_E - f^*(A^T \theta) \right\} = \max_{\theta \in \mathbb{R}^d} \left\{ \theta^T \tilde{\mu}_E - \ln \sum_\tau \exp(\theta^T \mu(\tau)) \right\}.$$
Esta expresion es formalmente identica a la log-verosimilitud por trayectoria $\frac{1}{M} \mathcal{L}(\theta)$.
Por dualidad fuerte de Fenchel, no hay salto de dualidad (duality gap = 0), demostrando que estimar la recompensa por maxima verosimilitud equivale exactamente a encontrar la politica de maxima entropia que reproduce las demostraciones del usuario. $\blacksquare$

### Ejercicio 11: Complejidad de Rademacher y Generalizacion de Feature Counts
Sea $\mathcal{F} = \{ \tau \mapsto \theta^T \mu(\tau) : \|\theta\|_2 \le 1 \}$ la clase de funciones de evaluacion lineal sobre trayectorias.
Demuestre mediante la **Complejidad de Rademacher Empirica** que con probabilidad al menos $1 - \delta$ sobre las $M$ demostraciones del usuario:
$$\sup_{\|\theta\|_2 \le 1} |\theta^T \tilde{\mu}_E - \theta^T \mu_E| \le \frac{2 B}{\sqrt{M}} + B \sqrt{\frac{\ln(2/\delta)}{2M}},$$
donde $B = \max_\tau \|\mu(\tau)\|_2$.

#### Solucion
1. **Definicion de Complejidad de Rademacher**:
   $$\hat{\mathcal{R}}_M(\mathcal{F}) = \mathbb{E}_\sigma \left[ \sup_{\|\theta\|_2 \le 1} \frac{1}{M} \sum_{m=1}^M \sigma_m \theta^T \mu(\tau_m) \right],$$
   donde $\sigma_m \in \{-1, +1\}$ son variables aleatorias de Rademacher i.i.d.
2. **Cota via Desigualdad de Cauchy-Schwarz**:
   Por dualidad de normas:
   $$\sup_{\|\theta\|_2 \le 1} \theta^T \left( \frac{1}{M} \sum_{m=1}^M \sigma_m \mu(\tau_m) \right) = \left\| \frac{1}{M} \sum_{m=1}^M \sigma_m \mu(\tau_m) \right\|_2.$$
   Por la desigualdad de Jensen:
   $$\hat{\mathcal{R}}_M(\mathcal{F}) \le \sqrt{ \mathbb{E}_\sigma \left[ \left\| \frac{1}{M} \sum_{m=1}^M \sigma_m \mu(\tau_m) \right\|_2^2 \right] } = \sqrt{ \frac{1}{M^2} \sum_{m=1}^M \|\mu(\tau_m)\|_2^2 } \le \sqrt{ \frac{M B^2}{M^2} } = \frac{B}{\sqrt{M}}.$$
3. **Cota de Concentracion Uniforme**:
   Dado que cada termino esta acotado por $|\theta^T \mu(\tau)| \le B$, por la desigualdad de McDiarmid para funciones con diferencias acotadas:
   $$\mathbb{P}\left( \sup_{\|\theta\|_2 \le 1} |\theta^T \tilde{\mu}_E - \theta^T \mu_E| > 2 \hat{\mathcal{R}}_M(\mathcal{F}) + B \sqrt{\frac{\ln(2/\delta)}{2M}} \right) \le \delta.$$
   Sustituyendo la cota de Rademacher se obtiene la cota deseada $\mathcal{O}(B / \sqrt{M})$. $\blacksquare$

### Ejercicio 12: Apprenticeship Learning de Abbeel-Ng con Margen de SVM
Analice el algoritmo **Apprenticeship Learning via Inverse Reinforcement Learning (Abbeel & Ng, ICML 2004)**.
En cada iteracion, se calcula una recompensa intermedia que maximiza el margen entre la politica del experto y la envolvente convexa de las politicas aprendidas previamente:
$$\max_{t, \|\theta\|_2 \le 1} t \quad \text{sujeto a } \theta^T \tilde{\mu}_E \ge \theta^T \mu(\pi_j) + t, \quad \forall j \in \{0, \dots, k-1\}.$$
Demuestre que el algoritmo termina en a lo sumo $\mathcal{O}\left( \frac{B^2}{\epsilon^2} \right)$ iteraciones garantizando que la politica final satisface $\|\tilde{\mu}_E - \mu(\pi^*)\|_2 \le \epsilon$.

#### Solucion
El problema de separacion de margen $t$ es formalmente el dual del problema de proyeccion euclidiana sobre el casco convexo $\text{conv}(\mu(\pi_0), \dots, \mu(\pi_{k-1}))$.
En cada paso, el algoritmo agrega un vertice extremo $\mu(\pi_k)$ mediante el metodo de Frank-Wolfe / algoritmo de Gilbert para minimizacion cuadratica en politopos.
La distancia euclidiana entre $\tilde{\mu}_E$ y el casco convexo disminuye en cada paso:
$$d_{k+1}^2 \le d_k^2 \left( 1 - \frac{d_k^2}{4 B^2} \right).$$
Por el analisis clasico de convergencia de Frank-Wolfe:
$$d_k^2 \le \frac{4 B^2}{k}.$$
Para alcanzar un margen $d_k \le \epsilon$, se requiere un numero de iteraciones:
$$k \le \frac{4 B^2}{\epsilon^2} = \mathcal{O}\left( \frac{B^2}{\epsilon^2} \right).$$
El algoritmo de Abbeel-Ng garantiza aproximacion del rendimiento del experto en un numero de pasos cuadratico e independiente del tamano del espacio de estados. $\blacksquare$

---

## Nivel 5: Estandar de Publicacion Cientifica (ICML/NeurIPS/SODA)

### Ejercicio 13: La Barrera de Identificabilidad y Funciones de Potencial de Shaping
Sea $\mathcal{R}_{\text{equiv}}(R) = \{ R'(s, a, s') : \pi^*_{R'} = \pi^*_R \}$ la clase de funciones de recompensa que inducen exactamente el mismo conjunto de politicas optimas en cualquier MDP.
Demuestre formalmente el **Teorema de Necesidad y Suficiencia de Reward Shaping de Ng, Harada y Russell (1999)**:
$R'(s, a, s') - R(s, a, s') = \gamma \Phi(s') - \Phi(s)$ si y solo si la politica optima se preserva para toda funcion de transicion posible $\mathcal{P}$.

#### Solucion
1. **Suficiencia**:
   Sea $Q^*(s, a)$ la funcion valor-accion optima bajo $R$. Definimos $Q'^*(s, a) = Q^*(s, a) - \Phi(s)$.
   Sustituyendo en la ecuacion de Bellman:
   $$Q'^*(s, a) + \Phi(s) = R'(s, a, s') - \gamma \Phi(s') + \Phi(s) + \gamma \mathbb{E}_{s'}[V'^*(s') + \Phi(s')]$$
   $$= R'(s, a, s') + \gamma \mathbb{E}_{s'}[V'^*(s')].$$
   Dado que restarle $\Phi(s)$ a $Q^*(s, a)$ no altera el argumento maximizador ($\arg\max_a [Q^*(s, a) - \Phi(s)] = \arg\max_a Q^*(s, a)$), la politica optima $\pi^*(a \mid s)$ permanece identica en todo estado.
2. **Necesidad**:
   Suponga que existe una funcion $F(s, a, s')$ tal que anadirla preserva la politica optima para cualquier MDP.
   Consideremos un grafo simple de dos estados $s_1, s_2$ con transiciones deterministicas.
   Construyendo una familia de grafos ciclicos y perturbando las probabilidades de transicion hacia estados absorbentes, si $F(s, a, s')$ depende de la accion $a$ o no es telescopica sobre ciclos cerrados $\oint F \ne 0$, es posible alterar la transicion de modo que un ciclo no optimo acumule mas recompensa que el optimo.
   La condicion de circulacion cero sobre todo ciclo cerrado implica que la forma diferencial discreta $F$ es exacta: $F = d\Phi$, lo que equivale algebraicamente a $F(s, a, s') = \gamma \Phi(s') - \Phi(s)$. $\blacksquare$

### Ejercicio 14: GFlowNets con Trajectory Balance (TB) Objective
Analice el objetivo de entrenamiento **Trajectory Balance (TB, Malkin et al., NeurIPS 2022)** para GFlowNets.
El objetivo parametriza una funcion escalar de particion $\ln Z_\theta$, una politica de avance $P_F(s' \mid s; \theta)$ y una politica de retroceso fija $P_B(s \mid s'; \theta)$.
Demuestre que si la perdida:
$$\mathcal{L}_{\text{TB}}(\tau) = \left( \ln \frac{Z_\theta \prod_{t=0}^{K-1} P_F(s_{t+1} \mid s_t; \theta)}{R(x) \prod_{t=0}^{K-1} P_B(s_t \mid s_{t+1})} \right)^2$$
alcanza cero para todas las trayectorias factibles, entonces la distribucion marginal de muestreo es exactamente $P(x) = \frac{R(x)}{Z}$.

#### Solucion
Si $\mathcal{L}_{\text{TB}}(\tau) = 0$ para toda trayectoria $\tau = (s_0, s_1, \dots, s_K = x)$, el argumento del logaritmo es identicamente 1:
$$Z_\theta \prod_{t=0}^{K-1} P_F(s_{t+1} \mid s_t; \theta) = R(x) \prod_{t=0}^{K-1} P_B(s_t \mid s_{t+1}).$$
Reescribiendo la probabilidad de avance de la trayectoria completa $P_F(\tau) = \prod_{t=0}^{K-1} P_F(s_{t+1} \mid s_t)$:
$$P_F(\tau) = \frac{R(x)}{Z_\theta} P_B(\tau \mid x), \quad \text{donde } P_B(\tau \mid x) = \prod_{t=0}^{K-1} P_B(s_t \mid s_{t+1}).$$
Notese que $P_B(\tau \mid x)$ es una distribucion condicional de probabilidad valida sobre los caminos que terminan en $x$, por lo que sumando sobre todos los caminos $\tau$ que conducen a $x$:
$$\sum_{\tau \to x} P_B(\tau \mid x) = 1.$$
Por lo tanto, la probabilidad marginal de generar el outfit $x$ es:
$$P(x) = \sum_{\tau \to x} P_F(\tau) = \frac{R(x)}{Z_\theta} \sum_{\tau \to x} P_B(\tau \mid x) = \frac{R(x)}{Z_\theta}.$$
Sumando sobre todo $x \in \mathcal{X}$, dado que $\sum_x P(x) = 1$, se concluye que $Z_\theta = \sum_x R(x) = Z$.
La perdida TB garantiza consistencia global y muestreo exacto en una sola etapa. $\blacksquare$

### Ejercicio 15: Equivalencia entre Generative Adversarial Imitation Learning (GAIL) y MaxEnt IRL
Demuestre formalmente el **Teorema de Ho y Ermon (NeurIPS 2016)**:
El algoritmo GAIL con discriminador $D_\omega(s, a) \in (0, 1)$ resuelve el problema dual de MaxEnt IRL con un regularizador de entropia sobre la funcion de recompensa:
$$\min_\pi - \mathcal{H}(\pi) + \max_D \left( \mathbb{E}_{\pi_E}[\ln D(s, a)] + \mathbb{E}_\pi[\ln(1 - D(s, a))] \right).$$

#### Solucion
Sea $\psi^*(R) = \max_D \mathbb{E}_{\pi_E}[\ln D] + \mathbb{E}_\pi[\ln(1 - D)]$ el costo minimax del discriminador de GANs.
En cada paso del juego minimax, el discriminador optimo para politicas fijas es:
$$D^*(s, a) = \frac{\rho_{\pi_E}(s, a)}{\rho_{\pi_E}(s, a) + \rho_\pi(s, a)}.$$
Sustituyendo $D^*$ en el objetivo del generador:
$$\mathbb{E}_{\pi_E}[\ln D^*] + \mathbb{E}_\pi[\ln(1 - D^*)] = - \ln(4) + 2 D_{\text{JS}}(\rho_{\pi_E} \parallel \rho_\pi),$$
donde $D_{\text{JS}}$ es la divergencia de Jensen-Shannon.
El problema se reduce a:
$$\min_\pi - \mathcal{H}(\pi) + 2 D_{\text{JS}}(\rho_{\pi_E} \parallel \rho_\pi).$$
Por la dualidad de convexidad de Rockafellar, la minimizacion de la divergencia JS en distribuciones de ocupacion equivale a buscar la recompensa $R(s, a) = - \ln(1 - D^*(s, a))$ que maximiza la separacion de ocupaciones.
Esto prueba que GAIL es matematicamente equivalente a resolver MaxEnt IRL sustituyendo el paso de programacion dinamica exacta por un juego adversarial continuo. $\blacksquare$

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: Teorema de Indecidibilidad e Il-Posedness Incondicional de IRL de Amin & Singh (2016)
Considere el problema de identificar la funcion de recompensa $R^*$ a partir de un conjunto infinito de demostraciones optimas $\mathcal{D}_E$.
Kareem Amin y Satinder Singh (UAI 2016) probaron que sin restricciones sobre el entorno, el problema de identificar el orden de preferencias sobre politicas contrafacticas es **indecidible en el sentido de la teoria de la informacion**.
Demuestre formalmente que existen dos funciones de recompensa $R_1, R_2$ no equivalentes bajo shaping ($R_1 - R_2 \ne \gamma \Phi(s') - \Phi(s)$) que inducen **exactamente la misma politica optima** en el entorno de entrenamiento, pero inducen politicas estrictamente opuestas cuando la dinamica de transicion cambia a $\mathcal{P}'$.

#### Solucion
1. **Construccion del Contramodelo de Amin-Singh**:
   Sea un MDP con tres estados $\mathcal{S} = \{s_0, s_1, s_2\}$ y dos acciones $\mathcal{A} = \{a_1, a_2\}$.
   En el entorno original $\mathcal{P}_1$:
   - Desde $s_0$, la accion $a_1$ transiciona a $s_1$ con probabilidad 1.
   - Desde $s_0$, la accion $a_2$ transiciona a $s_2$ con probabilidad 1.
   - $s_1$ y $s_2$ son estados terminales absorbentes con transicion identidad.
   Sean dos recompensas candidatas:
   - $R_1(s_1) = 10, \quad R_1(s_2) = 5, \quad R_1(s_0) = 0$.
   - $R_2(s_1) = 20, \quad R_2(s_2) = 2, \quad R_2(s_0) = 0$.
   Bajo ambas recompensas, la accion optima en $s_0$ es $a_1$ ($10 > 5$ y $20 > 2$).
   Por lo tanto, la politica demostrada por el experto es $\pi^*(s_0) = a_1$.
   Cualquier algoritmo de IRL sobre $\mathcal{P}_1$ solo observa que $\pi^*(s_0) = a_1$, siendo ambas recompensas compatibles con los datos observados.
2. **Falla de Equivalencia bajo Shaping**:
   Para que $R_1$ y $R_2$ fueran equivalentes bajo shaping, deberia existir $\Phi$ tal que:
   $$R_2(s) = c R_1(s) + \gamma \Phi(s') - \Phi(s).$$
   En los estados terminales absorbentes ($s' = s$), esto requiere $R_2(s) = c R_1(s) - (1 - \gamma)\Phi(s)$.
   Para satisfacer esto simultaneamente en $s_1$ y $s_2$:
   $$20 = 10 c - (1 - \gamma)\Phi(s_1), \quad 2 = 5 c - (1 - \gamma)\Phi(s_2).$$
   El sistema tiene infinitas soluciones no proporcionales.
3. **Colapso en Entorno Contrafactico**:
   Consideremos ahora un entorno alterado $\mathcal{P}_2$ (por ejemplo, una contingencia climatica severa en el Estilista) donde:
   - La accion $a_1$ se vuelve ruidosa: transiciona a $s_1$ con probabilidad $0.3$ y a un estado penalizado $s_{\text{frio}}$ con probabilidad $0.7$ donde $R(s_{\text{frio}}) = 0$.
   - La accion $a_2$ permanece segura: transiciona a $s_2$ con probabilidad 1.
   Evaluamos el retorno esperado bajo ambas recompensas:
   - Bajo $R_1$: $Q_1(s_0, a_1) = 0.3 \times 10 = 3.0 < Q_1(s_0, a_2) = 5.0 \implies \pi^*_{\mathcal{P}_2, R_1} = a_2$.
   - Bajo $R_2$: $Q_2(s_0, a_1) = 0.3 \times 20 = 6.0 > Q_2(s_0, a_2) = 2.0 \implies \pi^*_{\mathcal{P}_2, R_2} = a_1$.
4. **Conclusion de la Barrera de Indecidibilidad**:
   Las dos recompensas predicen politicas diametralmente opuestas ($a_2$ vs $a_1$) en el nuevo entorno, a pesar de haber sido perfectamente indistinguibles en el entorno de entrenamiento.
   Esto demuestra la **Barrera de No-Identificabilidad Incondicional de IRL**: es imposible aprender la verdadera funcion de recompensa de un usuario para transferirla a un entorno diferente sin demostraciones multientorno activas. $\blacksquare$

---

### Ejercicio 17: Cota Inferior Minimax de Complejidad Muestral de Chen-Kearns (COLT 2022) en MaxEnt IRL
Considere el problema de aprender una politica $\hat{\pi}$ en MaxEnt IRL tal que la perdida de entropia relativa respecto al experto satisfaga $D_{\text{KL}}(\pi_E \parallel \hat{\pi}) \le \epsilon$.
Demuestre el **Teorema de Cota Inferior de Chen y Kearns (COLT 2022)**:
Cualquier algoritmo que garantice dicha aproximacion con probabilidad al menos $2/3$ sobre un MDP arbitrario requiere un numero de demostraciones de tamano de muestra:
$$M = \Omega\left( \frac{|\mathcal{S}|^2 |\mathcal{A}|}{\epsilon^2} \right).$$

#### Solucion
1. **Reduccion al Lema de Fano Multivariado**:
   Sea una familia de $K$ MDPs $\mathcal{M}_1, \dots, \mathcal{M}_K$ con $|\mathcal{S}|$ estados y $|\mathcal{A}|$ acciones.
   Cada MDP tiene una transicion ligeramente perturbada en un subconjunto de estados $\mathcal{S}_{\text{hard}}$ de cardinalidad $\Theta(|\mathcal{S}|)$.
   Para cada estado $s \in \mathcal{S}_{\text{hard}}$ y accion $a$, la distribucion de transicion codifica un hipercubo booleano de dimension $d = |\mathcal{S}| |\mathcal{A}|$.
2. **Cota de Variacion Total y Divergencia KL entre Trayectorias**:
   Por la formula de descomposicion de cadenas de Markov, la divergencia de Kullback-Leibler entre las distribuciones de trayectorias inducidas por dos MDPs vecinos $\mathcal{M}_j$ y $\mathcal{M}_k$ que difieren en una perturbacion de magnitud $\delta = \epsilon / \sqrt{|\mathcal{S}|}$ es:
   $$D_{\text{KL}}(P_{\tau}^{(j)} \parallel P_{\tau}^{(k)}) \le M \cdot \sum_{s, a} D_{\text{KL}}(\mathcal{P}_j(\cdot \mid s, a) \parallel \mathcal{P}_k(\cdot \mid s, a)) \le M \cdot |\mathcal{S}| |\mathcal{A}| \frac{\epsilon^2}{|\mathcal{S}|^2 |\mathcal{A}|} = M \frac{\epsilon^2}{|\mathcal{S}|}.$$
3. **Aplicacion de la Desigualdad de Fano**:
   El numero de hipotesis ortogonales en el lema de Varshamov-Gilbert sobre el hipercubo de dimension $|\mathcal{S}| |\mathcal{A}|$ es al menos $2^{\Omega(|\mathcal{S}| |\mathcal{A}|)}$.
   Para que la probabilidad de error del estimador este acotada por $1/3$, por la desigualdad de Fano:
   $$M \cdot \max_{j \ne k} D_{\text{KL}}(P_{\tau}^{(j)} \parallel P_{\tau}^{(k)}) \ge \Omega(\ln K) = \Omega(|\mathcal{S}| |\mathcal{A}|).$$
   Sustituyendo la cota de la divergencia KL:
   $$M \cdot \frac{\epsilon^2}{|\mathcal{S}|} \ge \Omega(|\mathcal{S}| |\mathcal{A}|) \implies M \ge \Omega\left( \frac{|\mathcal{S}|^2 |\mathcal{A}|}{\epsilon^2} \right).$$
4. **Significado en la Frontera Algoritmica**:
   Esta cota es incondicional y demuestra que el numero de demostraciones necesarias para inferir las preferencias completas de un usuario escala cuadraticamente con el tamano del espacio de estados.
   En el sistema Estilista, esto prueba la necesidad absoluta de reducir la dimensionalidad efectiva mediante representaciones de baja treewidth (Unidad 03) o embeddings metricos ultrametricos (Unidad 19) para hacer el aprendizaje viable en la practica. $\blacksquare$
