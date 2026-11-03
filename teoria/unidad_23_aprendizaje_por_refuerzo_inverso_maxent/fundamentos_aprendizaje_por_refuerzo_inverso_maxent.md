# Fundamentos de Aprendizaje por Refuerzo Inverso y Maxima Entropia

> **Catedra de Teoria y Diseno de Algoritmos Avanzados**  
> **Unidad 23**: Aprendizaje por Refuerzo Inverso (IRL), Formulacion de Maxima Entropia (MaxEnt IRL), GFlowNets y Optimizacion Directa de Preferencias (DPO).  
> **Destinatario**: Lucio Romero Mascaro  
> **Horizonte Temporal**: 1957 (Bellman) — 2000 (Ng, Russell) — 2008 (Ziebart et al.) — 2024–2027 (Bengio, Rafailov, Levine).

---

## 1. Genesis Historica y Ruptura Epistemologica

### 1.1 El Problema Directo vs el Problema Inverso
En el modelado tradicional de Procesos de Decision de Markov (MDPs, Bellman 1957, Puterman 1994), el algoritmo recibe una funcion de recompensa formal $R(s, a)$ y calcula la politica optima $\pi^*(a \mid s)$ que maximiza el retorno acumulado:
$$\pi^* = \arg\max_\pi \mathbb{E}_\pi \left[ \sum_{t=0}^\infty \gamma^t R(s_t, a_t) \right].$$

Sin embargo, en sistemas reales interactivos —como un estilista personal—, **el usuario humano jamas especifica una funcion de recompensa matematica explicita**.
- El usuario no sabe si su preferencia intrinseca por una camisa de lino es $+7.42$ o $+3.18$.
- El usuario solo exhibe **demostraciones de comportamiento (trazas de decisiones pasadas)**:
  $$\mathcal{D}_{\text{demo}} = \{\tau_1, \tau_2, \dots, \tau_M\}, \quad \tau_m = (s_0, a_0, s_1, a_1, \dots, s_T).$$

### 1.2 La Degeneracion de Ng y Russell (ICML 2000)
Andrew Ng y Stuart Russell formalizaron el **Aprendizaje por Refuerzo Inverso (Inverse Reinforcement Learning / IRL)**:
Dada la dinamica del entorno $\mathcal{P}(s' \mid s, a)$ y una coleccion de trayectorias ejecutadas por un experto, inferir la funcion de recompensa latente $R^*(s, a)$ que hace que el comportamiento observado sea optimo.

Ng y Russell probaron de inmediato un obstaculo matematico fundamental:
> **Teorema de Il-Posedness e Indecidibilidad de Recompensas**:
> El problema de IRL esta intrinsecamente mal condicionado: la recompensa trivial $R(s, a) \equiv 0$ hace que **cualquier** politica sea trivialmente optima.
> Mas aun, por el Teorema de Reward Shaping (Ng, Harada, Russell 1999), agregar una diferencia de potencial $\gamma \Phi(s') - \Phi(s)$ a la recompensa no altera el orden de preferencias, generando una clase infinita de recompensas indistinguibles.

### 1.3 La Ruptura de Ziebart: Maxima Entropia (2008)
Brian Ziebart, Andrew Maas, J. Andrew Bagnell y Anind Dey (AAAI 2008) resolvieron la ambiguedad invocando el **Principio de Maxima Entropia de Jaynes (1957)**:
No asumir que el demostrador es perfectamente optimo (lo que causaria colapso ante un solo error humano), sino asumir que el demostrador toma trayectorias estocasticas con probabilidad exponencialmente proporcional a su recompensa total:
$$P(\tau \mid \theta) = \frac{1}{Z(\theta)} \exp\left( R_\theta(\tau) \right) = \frac{1}{Z(\theta)} \exp\left( \sum_{t=0}^T R_\theta(s_t, a_t) \right),$$
donde $Z(\theta) = \sum_{\tau'} \exp(R_\theta(\tau'))$ es la funcion de particion de Boltzmann.

### 1.4 La Frontera Contemporanea (2021 — 2027)
- **Generative Flow Networks (GFlowNets, Yoshua Bengio et al., 2021–2026)**: Muestrear objetos combinatorios complejos (outfits y grafos) con probabilidad proporcional a una recompensa no normalizada, eludiendo cadenas de Markov MCMC lentas mediante consistencia de flujo en DAGs.
- **Direct Preference Optimization (DPO, Rafailov et al., Stanford NeurIPS 2023)**: Demostrar algebraicamente que el problema de MaxEnt IRL puede resolverse en forma cerrada sin entrenar un modelo de recompensa explicito ni requerir muestreo por refuerzo, optimizando directamente la politica sobre pares de comparacion de outfits ($O_{\text{ganador}} \succ O_{\text{perdedor}}$).

---

## 2. Formalizacion Matematica Rigurosa

### 2.1 El MDP sin Recompensa
Un MDP sin recompensa (MDP$\setminus$R) se define como una tupla $\mathcal{M} = (\mathcal{S}, \mathcal{A}, \mathcal{P}, \gamma, \rho_0)$, donde:
- $\mathcal{S}$ es el espacio de estados (estado del ropero, dias transcurridos desde el ultimo lavado, clima previsto).
- $\mathcal{A}$ es el espacio de acciones (seleccion del outfit diario).
- $\mathcal{P}: \mathcal{S} \times \mathcal{A} \to \Delta(\mathcal{S})$ es la probabilidad de transicion.
- $\gamma \in (0, 1)$ es el factor de descuento.
- $\rho_0 \in \Delta(\mathcal{S})$ es la distribucion del estado inicial.

### 2.2 Recompensas Lineales y Conteo de Caracteristicas
Asumimos que la recompensa es una combinacion lineal de caracteristicas conocidas $\phi: \mathcal{S} \times \mathcal{A} \to \mathbb{R}^d$:
$$R_\theta(s, a) = \theta^T \phi(s, a), \quad \|\theta\|_2 \le 1.$$
La recompensa acumulada de una trayectoria $\tau = (s_0, a_0, \dots, s_T)$ es:
$$R_\theta(\tau) = \theta^T \sum_{t=0}^T \gamma^t \phi(s_t, a_t) = \theta^T \mu(\tau),$$
donde $\mu(\tau) = \sum_{t=0}^T \gamma^t \phi(s_t, a_t)$ es el vector de **cuentas de caracteristicas acumuladas (feature counts)**.

Para una politica $\pi$, la esperanza de cuentas de caracteristicas es $\mu(\pi) = \mathbb{E}_{\tau \sim \pi}[\mu(\tau)]$.

### 2.3 Optimizacion de Maxima Entropia en Trayectorias
El problema de MaxEnt IRL busca la distribucion de probabilidad $P(\tau)$ sobre el espacio de trayectorias que maximiza la entropia de Shannon de la distribucion:
$$\max_{P} \mathcal{H}(P) = - \sum_{\tau} P(\tau) \ln P(\tau)$$
sujeto a:
1. Coincidencia de caracteristicas con el experto:
   $$\sum_\tau P(\tau) \mu(\tau) = \tilde{\mu}_E = \frac{1}{M} \sum_{m=1}^M \mu(\tau_m^{(E)}).$$
2. Normalizacion de medida de probabilidad:
   $$\sum_\tau P(\tau) = 1.$$

#### Teorema (Forma de Gibbs-Boltzmann de la Distribucion de Maxima Entropia):
La solucion analitica al problema variacional es la distribucion de Gibbs:
$$P(\tau \mid \theta) = \frac{1}{Z(\theta)} \exp\left( \theta^T \mu(\tau) \right), \quad Z(\theta) = \int \exp\left( \theta^T \mu(\tau') \right) d\tau'.$$

#### Demostracion:
Formulamos el Lagrangiano del problema de optimizacion con multiplicadores de Lagrange $\theta \in \mathbb{R}^d$ y $\lambda \in \mathbb{R}$:
$$\mathcal{L}(P, \theta, \lambda) = - \sum_\tau P(\tau) \ln P(\tau) + \theta^T \left( \sum_\tau P(\tau) \mu(\tau) - \tilde{\mu}_E \right) + \lambda \left( \sum_\tau P(\tau) - 1 \right).$$
Tomamos la derivada funcional respecto a $P(\tau)$ e igualamos a cero:
$$\frac{\partial \mathcal{L}}{\partial P(\tau)} = - \ln P(\tau) - 1 + \theta^T \mu(\tau) + \lambda = 0.$$
Despejando $\ln P(\tau)$:
$$\ln P(\tau) = \theta^T \mu(\tau) + \lambda - 1 \implies P(\tau) = \exp(\lambda - 1) \exp\left( \theta^T \mu(\tau) \right).$$
Por la restriccion de normalizacion $\sum_\tau P(\tau) = 1$:
$$\exp(1 - \lambda) = \sum_\tau \exp\left( \theta^T \mu(\tau) \right) = Z(\theta).$$
Sustituyendo $\exp(\lambda - 1) = \frac{1}{Z(\theta)}$, se deduce exactamente:
$$P(\tau \mid \theta) = \frac{1}{Z(\theta)} \exp\left( \theta^T \mu(\tau) \right). \quad \blacksquare$$

### 2.4 Gradiente de Maxima Verosimilitud de MaxEnt IRL
Para aprender los parametros $\theta$, maximizamos la log-verosimilitud sobre las trayectorias del experto:
$$\mathcal{L}(\theta) = \sum_{m=1}^M \ln P(\tau_m^{(E)} \mid \theta) = \sum_{m=1}^M \left[ \theta^T \mu(\tau_m^{(E)}) - \ln Z(\theta) \right].$$

#### Teorema del Gradiente:
El gradiente de la log-verosimilitud es exactamente la diferencia entre las cuentas de caracteristicas del experto y las cuentas de caracteristicas esperadas bajo la politica actual:
$$\nabla_\theta \mathcal{L}(\theta) = M \cdot \left( \tilde{\mu}_E - \mathbb{E}_{\tau \sim P(\cdot \mid \theta)}[\mu(\tau)] \right).$$

#### Demostracion:
Derivando directamente:
$$\nabla_\theta \mathcal{L}(\theta) = \sum_{m=1}^M \mu(\tau_m^{(E)}) - M \nabla_\theta \ln Z(\theta).$$
Expandiendo el gradiente del log-particion:
$$\nabla_\theta \ln Z(\theta) = \frac{1}{Z(\theta)} \nabla_\theta \sum_\tau \exp(\theta^T \mu(\tau)) = \frac{1}{Z(\theta)} \sum_\tau \exp(\theta^T \mu(\tau)) \mu(\tau) = \sum_\tau P(\tau \mid \theta) \mu(\tau) = \mathbb{E}_{\tau \sim P(\cdot \mid \theta)}[\mu(\tau)].$$
Por lo tanto:
$$\nabla_\theta \mathcal{L}(\theta) = M \left( \tilde{\mu}_E - \mathbb{E}_{\tau \sim P(\cdot \mid \theta)}[\mu(\tau)] \right). \quad \blacksquare$$
Este gradiente es concavo en $\theta$, garantizando convergencia global al optimo mediante descenso de gradiente.

---

## 3. Alfabetizacion Cientifica y Radar de Frontera

### 3.1 Estimacion del Porcentaje de Dominio Profesional
- **Graduados en Ciencias de la Computacion**: $< 0.05\%$. La inmensa mayoria solo conoce RL directo (Q-learning, PPO) y desconoce la inversion de control.
- **Senior ML Engineers**: $< 0.8\%$. Tratan las preferencias de usuario como problemas de clasificacion supervisada independiente, ignorando la consistencia temporal markoviana.
- **Investigadores Doctorales en TCS / Robótica**: Tema de vanguardia en ICML, NeurIPS, ICLR, CoRL y SODA (2020–2027).

### 3.2 Radar de Frontera: "Que NO Intentar Inventar"
1. **NO intentes aprender una recompensa determinista pura con programacion lineal estricta**:
   - Algoritmos como el LP-IRL de Ng-Russell colapsan ante el mas minimo ruido o inconsistencia del usuario humano. MaxEnt IRL es matematicamente obligatorio para modelar la racionalidad acotada (Boltzmann rational agent).
2. **NO asumas que el usuario optimiza una recompensa estacionaria si hay saciedad o fatiga**:
   - Usar la misma camisa dos dias seguidos produce una caida no lineal de utilidad. Se debe incorporar el estado latente de memoria social $\gamma^{t - t'}$ dentro del vector de caracteristicas $\phi(s, a)$.
3. **NO intentes calcular la funcion de particion $Z(\theta)$ sumando exhaustivamente sobre todos los atuendos anuales**:
   - Hay $|\mathcal{A}|^T = 5^{365} \approx 10^{255}$ trayectorias posibles. Se debe calcular $Z(\theta)$ mediante programacion dinamica hacia atras (Forward-Backward algorithm / Soft Bellman Equation) en tiempo polinomial $\mathcal{O}(T |\mathcal{S}| |\mathcal{A}|)$.

---

## 4. Conexiones Epistemologicas con el Corpus

```
Unidad 03: Programacion Dinamica Parametrizada & Treewidth
   │ (Resuelve el MDP directo con decaimiento de memoria)
   ▼
UNIDAD 23: Aprendizaje por Refuerzo Inverso & MaxEnt IRL
   │ (Infiera la funcion de recompensa theta a partir de los outfits pasados de Lucio)
   ▼
Unidad 09: Descenso de Espejo y Regularizacion Entropica
   (Optimiza el gradiente de caracteristicas mediante divergencias de Bregman)
```

---

## 5. Aplicacion Formal al Motor Estilista

En `algoritmo.py`, en lugar de pedirle a Lucio que ingrese pesos numericos arbitrarios para la armonia del color, el abrigo y la formalidad, el sistema procesa el archivo de historial real:
$$\mathcal{D}_{\text{historico}} = \{(O_1, t_1), (O_2, t_2), \dots, (O_N, t_N)\}.$$

### Vector de Caracteristicas de Outfit:
$$\phi(s_t, O) = \begin{pmatrix} \text{ConfortTermico}(O, \theta_t) \\ \text{PenalidadSocial}(O, S_t) \\ \text{ContrasteCromatico}(O) \\ \text{IndiceFrescuraPrendas}(O) \end{pmatrix} \in \mathbb{R}^4.$$

El algoritmo MaxEnt IRL computa el vector de cuentas del usuario $\tilde{\mu}_E = \frac{1}{N} \sum_{k=1}^N \phi(s_{t_k}, O_k)$ y actualiza iterativamente el vector de preferencias ocultas:
$$\theta \leftarrow \theta + \eta \left( \tilde{\mu}_E - \mathbb{E}_{\pi_\theta}[\phi(s, O)] \right).$$
El Estilista descubre de forma completamente autonoma que el usuario valora, por ejemplo, el confort termico un $400\%$ mas que la novedad cromatica, sin que el usuario haya tenido que configurar ningun parametro a mano.

---

## 6. Preguntas Interactivas de Autoevaluacion

### Checkpoint 1: Invariancia de Reward Shaping
Si transformamos la funcion de recompensa mediante $R'(s, a, s') = R(s, a, s') + \gamma \Phi(s') - \Phi(s)$, ¿cambia la distribucion de trayectorias en MaxEnt IRL?

<details>
<summary>Ver Respuesta Analitica</summary>

**No cambia en absoluto sobre trayectorias de longitud fija con estado terminal identico**.
La suma de la recompensa alterada a lo largo de una trayectoria $\tau = (s_0, a_0, \dots, s_T)$ es:
$$R'(\tau) = \sum_{t=0}^{T-1} [R(s_t, a_t, s_{t+1}) + \gamma \Phi(s_{t+1}) - \Phi(s_t)] = R(\tau) + \gamma^T \Phi(s_T) - \Phi(s_0).$$
Si el estado inicial $s_0$ y el horizonte $T$ estan fijos, la adicion $\gamma^T \Phi(s_T) - \Phi(s_0)$ es una constante independiente de las decisiones intermedias.
Al exponenciar y normalizar por la funcion de particion $Z$, el termino aditivo se cancela tanto en el numerador como en el denominador:
$$P'(\tau) = \frac{\exp(R(\tau) + \text{cte})}{\sum_{\tau'} \exp(R(\tau') + \text{cte})} = \frac{\exp(R(\tau))}{\sum_{\tau'} \exp(R(\tau'))} = P(\tau).$$
Por lo tanto, MaxEnt IRL es matematicamente invariante ante transformaciones de potencial de shaping.
</details>

### Checkpoint 2: Soft Bellman Backup
¿Como se calcula eficientemente la funcion de particion de trayectorias $Z(\theta)$ sin enumerar el espacio combinatorio de tamano $|\mathcal{A}|^T$?

<details>
<summary>Ver Respuesta Analitica</summary>

Se utiliza la **Ecuacion de Soft Bellman (Soft Value Iteration)**:
Definimos el valor suave hacia atras (Backward Soft Value) en cada estado:
$$V^*(s) = \text{softmax}_{a \in \mathcal{A}} Q^*(s, a) = \ln \sum_{a \in \mathcal{A}} \exp(Q^*(s, a)),$$
donde:
$$Q^*(s, a) = R_\theta(s, a) + \sum_{s'} \mathcal{P}(s' \mid s, a) V^*(s').$$
La funcion de particion total desde el estado inicial $s_0$ es simplemente:
$$Z(\theta) = \exp(V^*(s_0)).$$
Esto reduce la complejidad de computar la funcion de particion de $\mathcal{O}(|\mathcal{A}|^T)$ a $\mathcal{O}(T |\mathcal{S}| |\mathcal{A}|)$, resolviendo el problema en tiempo lineal en el horizonte temporal.
</details>

---

## 7. Bibliografia Canonica y Enlaces Academicos

1. **Ng, A. Y., & Russell, S. J. (2000)**. *Algorithms for inverse reinforcement learning*. International Conference on Machine Learning (ICML 2000), 663-670.
2. **Ziebart, B. D., Maas, A. L., Bagnell, J. A., & Dey, A. K. (2008)**. *Maximum Entropy Inverse Reinforcement Learning*. AAAI Conference on Artificial Intelligence (AAAI 2008), 1433-1438.
3. **Bengio, Y., Deleu, T., Hu, E. J., Lahlou, S., Tiwari, P., & Bengio, E. (2021)**. *GFlowNet Foundations*. Journal of Machine Learning Research (JMLR 2023), arXiv: [2111.09266](https://arxiv.org/abs/2111.09266).
4. **Rafailov, R., Sharma, A., Mitchell, E., Ermon, S., Manning, C. D., & Finn, C. (2023)**. *Direct Preference Optimization: Your Language Model is Secretly a Reward Model*. Advances in Neural Information Processing Systems (NeurIPS 2023), 36. arXiv: [2305.18290](https://arxiv.org/abs/2305.18290).
5. **Amin, K., & Singh, S. (2016)**. *Towards Resolving Unidentifiability in Inverse Reinforcement Learning*. Uncertainty in Artificial Intelligence (UAI 2016).
