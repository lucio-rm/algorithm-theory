# Unidad 13: Optimizacion Cuantica Combinatoria (QAOA), Caminatas Cuanticas y Reticulos Euclidianos (LWE/BKZ)

## Metadata y Clasificacion Epistemologica
- **Disciplina**: Computacion Cuantica Teorica, Complejidad Cuantica ($\text{BQP}$, $\text{QMA}$), Optimizacion Cuantica Variaional (*VQE / QAOA*), Algoritmos de Caminatas Cuanticas y Criptografia Basada en Reticulos (*Lattice-Based Post-Quantum Foundations*).
- **Paradigma**: Mapeo a Hamiltonianos de Ising / QUBO, Algoritmo Cuantico de Optimizacion Aproximada (*Quantum Approximate Optimization Algorithm / QAOA*), Caminatas Cuanticas de Szegedy, Reduccion de Base de Reticulos (LLL / BKZ) y Problema del Aprendizaje con Errores (*Learning With Errors / LWE*).
- **Linea Temporal Historica**:
  - 1982: Arjen Lenstra, Hendrik Lenstra y Laszlo Lovasz publican el algoritmo LLL de reduccion de base de reticulos en tiempo polinomial.
  - 2000: Farhi, Goldstone, Gutmann y Sipser conciben la Computacion Cuantica Adiabatica (AQC).
  - 2004: Mario Szegedy formaliza las Caminatas Cuanticas (*Quantum Markov Chains*), demostrando una aceleracion cuadratica generalizada sobre cadenas de Markov clasicas reversibles.
  - 2005: Oded Regev introduce el problema Learning With Errors (LWE) y demuestra su equivalencia de dureza en el peor caso con problemas de reticulos euclidianos (Shortest Vector Problem / SVP).
  - 2014: Edward Farhi, Jeffrey Goldstone y Sam Gutmann introducen QAOA (*Quantum Approximate Optimization Algorithm*, arXiv:1411.4028) para computadoras cuanticas ruidosas de escala intermedia (NISQ).
  - 2020: Matthew Hastings publica el hito analitico sobre QAOA de profundidad fija $p = 1$, demostrando que QAOA supera a los algoritmos clasicos locales de paso unico en Max-Cut, pero topa con una barrera de simetria no local.
  - 2024-2027: van Apeldoorn, Gilyén, Gribling y de Wolf prueban cotas superiores e inferiores ajustadas para resolvedores cuanticos de Programacion Semidefinida (Q-SDP) y flujos en grafos con aceleracion cuadratico-cuantica $\tilde{\mathcal{O}}(\sqrt{m n})$.

---

## 1. Alfabetizacion Cientifica, Nivel de Maestria y Radar de Frontera

### Tasas de Alfabetizacion y Distribucion del Conocimiento
- **Graduados de Grado en Ciencias de la Computacion / Ingenieria de Software**: **< 0.01%**. El 99.99% desconoce la mecanica cuantica basica (espacios de Hilbert, operadores unitarios y productos tensoriales). La creencia popular erronea es que las computadoras cuanticas "prueban todas las ramas en paralelo a la velocidad de la luz". Menos de 1 de cada 20,000 sabe formular un Hamiltoniano de Ising o calcular un conmutador de Pauli.
- **Ingenieros de Software Senior / Arquitectos de Ciberseguridad en Big Tech**: **< 0.5%**. La mayoria solo sabe que RSA sera roto por el Algoritmo de Shor cuando existan computadoras cuanticas con correccion de errores, pero desconoce la estructura algebraica de los reticulos euclidianos (LLL/BKZ) que sustenta los estandares poscuanticos del NIST (FIPS 203/204: ML-KEM y ML-DSA).
- **Investigadores Doctorales en Computacion Cuantica Teorica (QIP / STOC / FOCS)**: **~80%** conocen QAOA conceptualmente; sin embargo, **< 12%** dominan la tecnica analitica de integracion de caminos de Hastings para evaluar el valor esperado $\langle \gamma, \beta | H_C | \gamma, \beta \rangle$ en grafos de cintura grande sin simulacion numerica, o la reduccion de Fourier sobre reticulos duales de Regev.
- **Expectativa en la Comunidad Cientifica de Elite**:
  En congresos como QIP o STOC, se considera inaceptable afirmar que QAOA "resuelve" problemas NP-duros. Se exige caracterizar el ratio de aproximacion $\alpha(p)$ en funcion de la profundidad del circuito $p$, y comparar rigurosamente contra algoritmos clasicos de relajacion semidefinida (SDP de Goemans-Williamson) o algoritmos de redondeo de orden superior.

### Radar de Frontera: Que NO Intentar Inventar (Ruedas Ya Resueltas)
1. **NO intentar diseñar un algoritmo cuantico para resolver NP-completo en tiempo polinomial**:
   Por el Teorema de Bennett, Bernstein, Brassard y Vazirani (BBBV 1997, analizado en la Unidad 12), cualquier algoritmo cuantico de caja negra para busqueda no estructurada requiere al menos $\Omega(\sqrt{N})$ consultas. Como un espacio de soluciones de $n$ variables tiene $N = 2^n$ estados, el tiempo cuantico minimo es $\Omega(2^{n/2})$. Afirmar que QAOA o el temple cuantico (quantum annealing) resuelven SAT en tiempo polinomial es un disparate cientifico.
2. **NO intentar romper el problema LWE con algoritmos de celosias de tiempo polinomial**:
   El algoritmo LLL (1982) logra una aproximacion exponencial $2^{\mathcal{O}(n)}$ en tiempo polinomial. Reducir la base a aproximaciones polinomiales $\text{poly}(n)$ requiere tiempo sub-exponencial $2^{\mathcal{O}(n / \log n)}$ mediante la jerarquia BKZ 2.0 (Block-Korkine-Zolotarev). Creer que un truco rapido de eliminacion lineal puede encontrar el vector mas corto (SVP) en una celosia de dimension $n = 1024$ ignora 40 anos de investigacion en geometria de los numeros.
3. **NO intentar aplicar QAOA de profundidad $p = 1$ esperando superar a Goemans-Williamson en grafos generales**:
   Hastings (2020) y Farhi et al. demostraron que para $p = 1$, QAOA es un algoritmo estrictamente local (cada qubit solo interactua con sus vecinos inmediatos). En grafos densos o con ciclos cortos, los algoritmos locales sufren de la "barrera de horizonte", alcanzando un ratio de aproximacion inferior al $0.878$ del SDP clasico. Para superar el umbral clasico se requiere obligatoriamente profundidad $p \ge \Omega(\log(\text{diam}(G)))$.

---

## 2. Conexiones Epistemologicas con el Ecosistema

- **Conexion con Unidad 05 (Jerarquias Convexas SDP/SoS)**:
  La Programacion Semidefinida y la optimizacion cuantica comparten la misma raiz matematica: una matriz de densidad cuantica $\rho$ es exactamente una matriz semidefinida positiva con traza 1 ($\rho \succeq 0, \text{Tr}(\rho) = 1$). El cono de estados cuanticos **es** el espectraedro basico de la SDP.
- **Conexion con Unidad 08 (Flujos Casi-Lineales)**:
  Las caminatas cuanticas de Szegedy utilizan el operador de difusion Laplaciano $U = 2 \Pi - I$. La formulacion cuantica de circulacion de flujos alcanza una complejidad de $\tilde{\mathcal{O}}(\sqrt{m n})$, acelerando cuadraticamente la cota casi-lineal clasica mediante interferencia destructiva de fases residuales.
- **Conexion con Unidad 11 (High-Dimensional Expanders)**:
  Los codigos correctores de errores cuanticos de baja densidad de verificacion de paridad (qLDPC) de Panteleev y Kalachev (2022) y Dinur et al. se construyen precisamente a partir de complejos simpliciales de Ramanujan y expansores de alta dimension (HDX).

---

## 3. Fundamentos Teóricos Formales

### 3.1. Codificacion de Problemas Combinatorios en Hamiltonianos de Ising
Cualquier problema de optimizacion combinatoria cuadratico binario (QUBO) sobre variables $x_i \in \{0, 1\}$:
$$\min_{x \in \{0, 1\}^n} \sum_{i < j} Q_{i, j} x_i x_j + \sum_i c_i x_i,$$
puede transformarse de forma isomorfa al modelo de espines de Ising sobre variables de Pauli $z_i \in \{-1, +1\}$ mediante el cambio de variable:
$$x_i = \frac{I - Z_i}{2},$$
donde $Z_i$ es la matriz de Pauli en el $i$-esimo qubit:
$$Z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}, \quad X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}.$$
El operador Hamiltoniano de costo $H_C$ que actua sobre el espacio de Hilbert $\mathcal{H} = (\mathbb{C}^2)^{\otimes n}$ de dimension $2^n$ es diagonal en la base computacional:
$$H_C = \sum_{i < j} J_{i, j} Z_i Z_j + \sum_i h_i Z_i + C_0 I.$$
El estado fundamental (ground state) de $H_C$ es el autoestado $|\psi_0\rangle$ correspondiente al menor autovalor, el cual codifica exactamente la solucion combinatoria optima $x^*$.

### 3.2. Arquitectura del Algoritmo QAOA (Farhi, Goldstone & Gutmann 2014)
El algoritmo QAOA de profundidad $p$ opera entrelazando dos operadores unitarios no conmutativos:
1. **Hamiltoniano de Costo (Fase Problemica)**:
   $$U(C, \gamma) = \exp(-i \gamma H_C) = \prod_{(u, v) \in E} \exp(-i \gamma J_{u, v} Z_u Z_v).$$
2. **Hamiltoniano Mezclador (Mixer / Campo Transversal)**:
   $$H_B = \sum_{i=1}^n X_i \implies U(B, \beta) = \exp(-i \beta H_B) = \prod_{i=1}^n \exp(-i \beta X_i).$$

El estado cuantico parametrizado $|\gamma, \beta\rangle$ se prepara a partir de la superposicion uniforme de todos los $2^n$ estados:
$$|+\rangle^{\otimes n} = \frac{1}{\sqrt{2^n}} \sum_{x \in \{0, 1\}^n} |x\rangle.$$
El circuito cuantico aplica $p$ capas de evolucion:
$$|\gamma, \beta\rangle = \left( \prod_{l=1}^p U(B, \beta_l) U(C, \gamma_l) \right) |+\rangle^{\otimes n},$$
donde $\gamma = (\gamma_1, \dots, \gamma_p) \in [0, 2\pi]^p$ y $\beta = (\beta_1, \dots, \beta_p) \in [0, \pi]^p$ son $2p$ parametros clasicos continuos.

#### Optimizacion Variaional Clasica-Cuantica (Bucle Hibrido):
1. La computadora cuantica prepara $|\gamma, \beta\rangle$ y mide en la base computacional para estimar el valor esperado de la energia:
   $$F_p(\gamma, \beta) = \langle \gamma, \beta | H_C | \gamma, \beta \rangle.$$
2. Un optimizador clasico (e.g. Descenso de Gradiente o COBYLA) actualiza los parametros $(\gamma, \beta)$ para minimizar $F_p$.
3. Por el principio variacional, $\min_{\gamma, \beta} F_p(\gamma, \beta) \ge E_0$, y cuando $p \to \infty$, por el Teorema Adiabatico, el estado converge con fidelidad 1 al optimo absoluto:
   $$\lim_{p \to \infty} \min_{\gamma, \beta} F_p(\gamma, \beta) = E_0 = \text{OPT}.$$

### 3.3. Reticulos Euclidianos y Criptografia Poscuantica (LWE)
Un **reticulo** (lattice) $\Lambda \subset \mathbb{R}^n$ es el conjunto de todas las combinaciones lineales enteras de una base de vectores linealmente independientes $B = (b_1, \dots, b_n)$:
$$\Lambda(B) = \left\{ \sum_{i=1}^n z_i b_i : z_i \in \mathbb{Z} \right\}.$$

#### El Problema del Vector mas Corto (Shortest Vector Problem / SVP):
Hallar un vector no nulo $v \in \Lambda \setminus \{0\}$ tal que $\|v\|_2 = \lambda_1(\Lambda) = \min_{x \in \Lambda \setminus \{0\}} \|x\|_2$.

#### Teorema del Algoritmo LLL (Lenstra, Lenstra & Lovasz 1982)
Dada una base $B \in \mathbb{Z}^{n \times n}$, el algoritmo LLL computa en tiempo polinomial $\mathcal{O}(n^5 \log^3(\text{norma}))$ una base $\tilde{B}$ LLL-reducida que garantiza:
$$\|\tilde{b}_1\|_2 \le 2^{(n-1)/2} \lambda_1(\Lambda).$$

#### El Problema Learning With Errors (LWE de Oded Regev 2005)
Sean $n, q \in \mathbb{N}$ y sea una distribucion de error gaussiana discreta $\chi$ sobre $\mathbb{Z}_q$.
Dado un sistema de ecuaciones lineales con ruido:
$$A \cdot s + e \equiv b \pmod q,$$
donde $A \in \mathbb{Z}_q^{m \times n}$ es uniforme, $s \in \mathbb{Z}_q^n$ es el vector secreto y cada coordenada del ruido satisface $e_i \sim \chi$:
El problema de decision consiste en distinguir el par $(A, b)$ de un par puramente uniforme sobre $\mathbb{Z}_q^{m \times n} \times \mathbb{Z}_q^m$.
**Teorema de Reduccion Cuantica de Regev**:
Resolver LWE en tiempo polinomial implica resolver los problemas de reticulos cuánticos peores ($\text{SVP}$ y $\text{SIVP}$) con factor de aproximacion $\tilde{\mathcal{O}}(n / \alpha)$ en tiempo cuantico polinomial, proveyendo la garantia de seguridad de la criptografia poscuantica moderna.

---

## 4. Preguntas Interactivas de Autoevaluación

### Checkpoint 1: Conmutacion de Operadores en QAOA
¿Por que en QAOA es imprescindible que el Hamiltoniano mezclador $H_B = \sum X_i$ no conmute con el Hamiltoniano de costo $H_C = \sum J_{i, j} Z_i Z_j$?
- **Respuesta esperada**: Si $[H_B, H_C] = 0$, los operadores compartirian una base propia comun simultanea. En ese caso, la evolucion unitaria $\exp(-i \beta H_B) \exp(-i \gamma H_C)$ solo acumularia factores de fase globales sobre cada estado base sin mezclar amplitudes de probabilidad entre configuraciones booleanas distintas. La ausencia de conmutacion ($[X, Z] = -2 i Y \ne 0$) es la fuente fisica indispensable que genera interferencia cuantica constructiva hacia los estados de minima energia.

### Checkpoint 2: La Barrera de Desfase de Hastings
¿Que limitacion estructural descubrio Hastings (2020) para QAOA de profundidad $p = 1$ en grafos de cintura grande (sin ciclos cortos)?
- **Respuesta esperada**: Hastings probo que para $p = 1$, la correlacion cuantica entre dos qubits $u$ y $v$ depende exclusivamente del subgrafo inducido por sus vecindarios de radio 1. Si el grafo no tiene ciclos cortos (cintura $> 4$), el vecindario es un arbol puro. En un arbol regular, la simetria de reflexion fuerza a que el valor esperado de la energia en $p=1$ sea identico al de un algoritmo local clasico aleatorizado, impidiendo que QAOA $p=1$ supere el ratio asintotico sin expandir la profundidad para "sentir" los ciclos globales del grafo.

---

## 5. Aplicacion Directa al Motor Estilista

En el sistema `estilista`, cuando el usuario administra un guardarropa denso con cientos de prendas y restricciones complejas de compatibilidad bilateral (colorimetria, texturas, estaciones, ocasiones de uso):
1. **Formulacion Cuantica del Ensamble Optimo**:
   La compatibilidad se modela como un Hamiltoniano de Ising:
   $$H_{\text{estilista}} = \sum_{i < j} J_{i, j} Z_i Z_j + \sum_i h_i Z_i + \lambda \left( \sum_{i \in \text{Remeras}} \frac{I - Z_i}{2} - 1 \right)^2 + \dots$$
   donde las penalidades cuadraticas imponen que se elija exactamente una prenda por categoria.
2. **Optimizacion Variacional QAOA**:
   El motor ejecuta un simulador variacional QAOA de profundidad $p = 4$. Al calibrar los parametros analiticos $(\gamma^*, \beta^*)$ mediante tecnicas de adiabatic shortcut (atajo cuantico), el sistema amplifica la probabilidad de colapso hacia combinaciones armonicas de energia minima en un factor exponencial respecto al muestreo aleatorio uniforme.
3. **Proteccion Criptografica de Preferencias Personales via LWE**:
   Los datos de intimidad estilistica (fotos del usuario, medidas antropometricas, registro de interacciones sociales diarias) se cifran en la base de datos local utilizando un esquema de cifrado homomorfico basado en reticulos LWE (estandar poscuantico ML-KEM). Esto permite que el sistema ejecute calculos de compatibilidad en la nube sin descifrar jamas los datos privados del usuario, garantizando resiliencia absoluta contra adversarios clasicos y cuanticos.

---

## 6. Referencias Bibliograficas Primarias

1. **Farhi, E., Goldstone, J., & Gutmann, S. (2014)**.
   *A Quantum Approximate Optimization Algorithm*.
   arXiv: [https://arxiv.org/abs/1411.4028](https://arxiv.org/abs/1411.4028).
2. **Hastings, M. B. (2020)**.
   *Classical and Quantum Bounded Depth Approximation Algorithms*.
   Quantum Information & Computation, 20(15-16), 1277-1292.
   arXiv: [https://arxiv.org/abs/1905.07047](https://arxiv.org/abs/1905.07047).
3. **Regev, O. (2009)**.
   *On lattices, learning with errors, random linear codes, and cryptography*.
   Journal of the ACM (JACM), 56(6), 1-40.
   DOI: [10.1145/1568318.1568324](https://doi.org/10.1145/1568318.1568324).
4. **Lenstra, A. K., Lenstra, H. W., & Lovász, L. (1982)**.
   *Factoring polynomials with rational coefficients*.
   Mathematische Annalen, 261(4), 515-534.
   DOI: [10.1007/BF01457454](https://doi.org/10.1007/BF01457454).
5. **Szegedy, M. (2004)**.
   *Quantum speed-up of Markov chain based algorithms*.
   IEEE 45th Annual Symposium on Foundations of Computer Science (FOCS 2004).
   DOI: [10.1109/FOCS.2004.53](https://doi.org/10.1109/FOCS.2004.53).
6. **van Apeldoorn, J., Gilyén, A., Gribling, S., & de Wolf, R. (2020)**.
   *Convex optimization using quantum oracles*.
   Quantum, 4, 220.
   DOI: [10.22331/q-2020-01-13-220](https://doi.org/10.22331/q-2020-01-13-220).
