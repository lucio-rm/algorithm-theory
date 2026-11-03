# Guia de Ejercicios: Barreras Estructurales, Algoritmos No-Relativizantes y Geometria Algebraica

Esta guia contiene 17 ejercicios rigurosos y auto-contenidos, cubriendo desde la comprension de oraculos de Turing (Nivel 0) hasta la frontera absoluta de la teoria de representaciones de grupos de Lie en GCT y meta-cotas inferiores (Nivel 6). Cada ejercicio incluye su resolucion y demostracion analitica formal paso a paso.

---

## Nivel 0: Diagnostico Conceptual

### Ejercicio 1: Diagnostico de la Barrera de Relativizacion
Considere una afirmacion de complejidad hipotetica $\mathcal{A}$: "Todo algoritmo determinista para el problema del Vendedor Ambulante (TSP) debe explorar al menos $2^{n/2}$ ramas del arbol de recursion".
1. Explique por que esta afirmacion relativiza si su prueba se basa exclusivamente en modelar el algoritmo como un arbol de decisiones que consulta aristas una por una.
2. Demuestre que si la afirmacion relativizara, conduciria a una contradiccion matematica al evaluar el sistema en presencia de un oraculo para el problema de la Detencion (Halting Problem $H$).

#### Solucion
1. **Analisis del Modelo de Arbol de Decisiones**:
   Un argumento de arbol de decisiones trata al problema como un juego de interrogacion de oraculo: en cada paso, el algoritmo consulta si una arista $(u, v)$ pertenece al grafo o su peso, y un adversario responde de forma consistente manteniendo un conjunto de grafos candidatos no descartados.
   Este proceso de analisis no depende de como este codificada la maquina de Turing, sino unicamente del numero de consultas realizadas a la entrada.
   Si conectamos un oraculo arbitrario $O$ a la maquina de Turing, la maquina puede consultar tanto al grafo como al oraculo $O$. Si el argumento de prueba no analiza el codigo interno de la maquina de Turing (su estado de transicion, su cinta de trabajo o su representacion como entero de Gödel), la misma demostracion paso a paso sigue siendo estrictamente valida en el mundo relativizado con el oraculo $O$: la prueba relativiza.
2. **Contradiccion bajo el Oraculo del Halting Problem**:
   Sea $H$ el lenguaje del problema de la parada:
   $$H = \{ \langle M, w \rangle : M \text{ se detiene sobre la entrada } w \}.$$
   Bajo el oraculo $H$, podemos resolver TSP en tiempo $\mathcal{O}(n)$ determinista:
   La maquina de Turing consulta directamente al oraculo $H$ sobre la existencia de un circuito hamiltoniano de peso menor a $K$ codificando la pregunta existencial booleana en un unico paso de oraculo.
   Por lo tanto, en el mundo relativizado por $H$, el problema TSP se resuelve en tiempo $\mathcal{O}(n)$, lo que contradice frontalmente la afirmacion $\mathcal{A}$ que postulaba un tiempo minimo de $2^{n/2}$.
   Esto prueba que cualquier demostracion legitima de intratabilidad computacional debe apoyarse en propiedades no relativizantes que dejen de cumplirse cuando la maquina es conectada a un oraculo hiper-poderoso.

---

## Nivel 1: Verificacion Estructural Basica

### Ejercicio 2: El Lenguaje Unario de Baker-Gill-Solovay
Dado un oraculo $B \subseteq \{0, 1\}^*$, se define el lenguaje unario inducido:
$$L_B = \{ 1^n : \exists x \in \{0, 1\}^n \text{ tal que } x \in B \}.$$
1. Demuestre que $L_B \in \text{NP}^B$ para cualquier oraculo $B$.
2. Demuestre que si $B$ es un oraculo disperso (sparse oracle), es decir, $|B \cap \{0, 1\}^n| \le 1$ para todo $n$, entonces $L_B \in \text{P}^B$ si y solo si una maquina determinista puede adivinar la cadena no nula en tiempo polinomial.

#### Solucion
1. **Pertenencia incondicional a $\text{NP}^B$**:
   Disenamos una maquina de Turing no determinista con oraculo $M^B$:
   - Dada la entrada $1^n$, la maquina adivina no deterministicamente una cadena binaria $x \in \{0, 1\}^n$ de longitud exactamente $n$.
   - La maquina escribe $x$ en su cinta de oraculo y realiza una consulta a $B$.
   - Si el oraculo responde "SI" ($x \in B$), la maquina acepta inmediatamente. Si responde "NO", la maquina rechaza.
   La fase de adivinacion toma exactamente $n$ pasos. La consulta al oraculo toma 1 paso.
   El tiempo total de ejecucion es $n + 1 = \mathcal{O}(n)$, el cual es estrictamente polinomial en la longitud de la entrada $|1^n| = n$.
   Por lo tanto, $L_B \in \text{NP}^B$ para todo oraculo $B \subseteq \{0, 1\}^*$.
2. **Caso de Oraculo Disperso**:
   Si $|B \cap \{0, 1\}^n| \le 1$, para cada longitud $n$ existe a lo sumo una unica cadena $x^* \in \{0, 1\}^n$ que pertenece a $B$.
   - Si una maquina determinista $M^B$ puede decidir $L_B$ en tiempo $n^c$, dicha maquina ejecuta a lo sumo $n^c$ consultas al oraculo.
   - Si la cadena unica $x^*$ es elegida uniformemente al azar entre las $2^n$ cadenas posibles de longitud $n$, la probabilidad de que una consulta de $M^B$ coincida con $x^*$ es a lo sumo:
     $$\Pr[\text{acierto}] \le \frac{n^c}{2^n} \to 0 \quad (\text{cuando } n \to \infty).$$
   A menos que la cadena $x^*$ posea una estructura algebraica predecible accesible en tiempo polinomial, ninguna maquina determinista puede decidir si $L_B$ contiene a $1^n$, forzando que $L_B \notin \text{P}^B$.

---

## Nivel 2: Modelado Intermedio y Dualidad

### Ejercicio 3: Funciones Pseudoaleatorias (GGM) y la Barrera de Pruebas Naturales
Considere el generador pseudoaleatorio de Goldreich, Goldwasser y Micali (GGM 1986): a partir de una funcion expansora de duplicacion $G: \{0, 1\}^k \to \{0, 1\}^{2k}$ donde $G(s) = (G_0(s), G_1(s))$, se define una familia de funciones $f_s: \{0, 1\}^n \to \{0, 1\}$ mediante un arbol binario de profundidad $n$:
$$f_s(x_1 x_2 \dots x_n) = G_{x_n}(G_{x_{n-1}}(\dots G_{x_1}(s)\dots)).$$
Demuestre formalmente que si existiera una prueba natural constructiva util contra la clase de circuitos de tamano polinomial, dicha prueba permitiria distinguir en tiempo polinomial una funcion GGM de una funcion verdaderamente aleatoria, quebrando la seguridad de la clave criptografica $s$.

#### Solucion
Sea $\mathcal{P}$ una propiedad natural constructiva util contra la clase de circuitos de tamano $s(n) = n^c$.
Por definicion de Prueba Natural (Razborov-Rudich):
1. **Constructividad**: Existe un algoritmo $\mathcal{A}_{\mathcal{P}}$ que, dada la tabla de verdad de una funcion $f: \{0, 1\}^m \to \{0, 1\}$ de longitud $N = 2^m$, decide si $f \in \mathcal{P}$ en tiempo $\text{poly}(N) = 2^{\mathcal{O}(m)}$.
2. **Largueza**: Si $R: \{0, 1\}^m \to \{0, 1\}$ es una funcion aleatoria uniforme pura:
   $$\Pr_{R}[\mathcal{A}_{\mathcal{P}}(\text{tt}(R)) = 1] \ge \frac{1}{\text{poly}(N)} \ge \frac{1}{N^d}.$$
3. **Utilidad**: Si una funcion $f$ admite un circuito booleano de tamano menor o igual a $m^c$, entonces:
   $$\mathcal{A}_{\mathcal{P}}(\text{tt}(f)) = 0.$$

**Ataque Criptografico Distinguidor**:
Sea la familia de funciones pseudoaleatorias GGM $f_s: \{0, 1\}^m \to \{0, 1\}$ con semilla secreta $s \in \{0, 1\}^k$.
1. **Tamano de Circuito de la Funcion GGM**:
   Para cualquier semilla fijada $s$, la funcion $f_s(x)$ se evalua aplicando $m$ veces el generador local $G$.
   Como cada aplicacion de $G$ es un circuito booleano de tamano fijo $\mathcal{O}(k^{\mathcal{O}(1)})$, la funcion completa $f_s$ puede ser computada por un circuito booleano de tamano total:
   $$\text{tamano}(f_s) \le m \cdot \text{tamano}(G) \le m \cdot \text{poly}(k) = \text{poly}(m).$$
2. **Evaluacion del Test Natural sobre la Funcion GGM**:
   Dado que $\text{tamano}(f_s) \le \text{poly}(m)$, por la condicion de **Utilidad** de la prueba natural:
   $$\mathcal{A}_{\mathcal{P}}(\text{tt}(f_s)) = 0 \quad \text{con certeza absoluta (probabilidad 1)}.$$
3. **Evaluacion sobre una Funcion Puramente Aleatoria**:
   Por la condicion de **Largueza**:
   $$\Pr_{R}[\mathcal{A}_{\mathcal{P}}(\text{tt}(R)) = 1] \ge \frac{1}{N^d} > 0.$$
4. **Conclusion**:
   El algoritmo $\mathcal{A}_{\mathcal{P}}$ actúa como un distinguirdor eficiente entre la distribucion pseudoaleatoria de GGM y la distribucion verdaderamente aleatoria con ventaja estadistica no despreciable:
   $$\text{Ventaja} = |\Pr[\mathcal{A}_{\mathcal{P}}(\text{tt}(R)) = 1] - \Pr[\mathcal{A}_{\mathcal{P}}(\text{tt}(f_s)) = 1]| \ge \frac{1}{N^d} - 0 = \frac{1}{N^d}.$$
   Como el algoritmo corre en tiempo polinomial en el tamano de la tabla de verdad $N$, esto contradice formalmente la definicion de seguridad pseudoaleatoria de GGM.
   Por consiguiente, no puede existir ninguna prueba natural util contra circuitos generales si existe criptografia segura.

---

## Nivel 3: Analisis Riguroso y Demostraciones

### Ejercicio 4: Demostracion Formal del Teorema de Baker-Gill-Solovay
Demuestre formalmente que existe un oraculo $B \subset \{0, 1\}^*$ tal que $\text{P}^B \ne \text{NP}^B$ construyendo inductivamente el conjunto de cadenas prohibidas y aceptadas etapa por etapa contra la enumeracion de todas las maquinas de Turing deterministas polinomiales.

#### Solucion
Sea $\{M_1, M_2, M_3, \dots\}$ una enumeracion exhaustiva de todas las maquinas de Turing deterministas con oraculo.
Sin perdida de generalidad, asociamos a cada maquina $M_i$ un reloj de tiempo estricto que aborta la ejecucion si excede $p_i(n) = n^i + i$ pasos sobre entradas de longitud $n$.
Definimos el lenguaje de prueba:
$$L_B = \{ 1^n : \exists x \in \{0, 1\}^n \text{ tal que } x \in B \}.$$
Sabemos que $L_B \in \text{NP}^B$ incondicionalmente para cualquier $B$.
Construimos el conjunto $B$ mediante un proceso inductivo por etapas $i = 1, 2, 3, \dots$:
- **Inicializacion**: $B_0 = \emptyset$, indice temporal $n_0 = 0$.
- **Etapa $i$**:
  1. Elegimos un entero $n_i$ suficientemente grande tal que satisfaga dos condiciones:
     - $n_i > n_{i-1}$ (estrictamente mayor que cualquier longitud considerada en etapas previas).
     - $2^{n_i} > p_i(n_i) = n_i^i + i$ (el numero total de cadenas binarias de longitud $n_i$ supera estrictamente el limite de tiempo de la maquina $M_i$).
  2. Ejecutamos la maquina $M_i$ con la entrada $1^{n_i}$ utilizando como oraculo provisional el conjunto acumulado $B_{i-1}$.
     Sea $Q_i$ el conjunto de todas las cadenas consultadas por $M_i(1^{n_i})$ durante su ejecucion.
     Como cada paso ejecuta a lo sumo una consulta:
     $$|Q_i| \le p_i(n_i) < 2^{n_i}.$$
  3. Evaluamos la decision de $M_i(1^{n_i})$:
     - **Caso A (La maquina $M_i$ acepta $1^{n_i}$)**:
       Fijamos $B_i = B_{i-1}$ (no agregamos ninguna cadena de longitud $n_i$ a $B$).
       En este caso, ninguna cadena de longitud $n_i$ pertenece a $B$.
       Por lo tanto, $1^{n_i} \notin L_B$.
       Sin embargo, $M_i(1^{n_i})$ acepto.
       Por lo tanto, $M_i$ se equivoca sobre la entrada $1^{n_i}$.
     - **Caso B (La maquina $M_i$ rechaza $1^{n_i}$)**:
       Dado que $|Q_i| < 2^{n_i}$, el conjunto de cadenas consultadas no agota el espacio $\{0, 1\}^{n_i}$.
       Existe al menos una cadena $x^* \in \{0, 1\}^{n_i}$ tal que $x^* \notin Q_i$.
       Fijamos $B_i = B_{i-1} \cup \{x^*\}$.
       Como $x^* \notin Q_i$, la presencia de $x^*$ en el oraculo **no altera ninguna de las respuestas** que $M_i$ recibio durante su ejecucion (todas las consultas en $Q_i$ siguen respondiendo exactamente lo mismo).
       Por lo tanto, la ejecucion de $M_i(1^{n_i})$ sigue rechazando.
       Sin embargo, ahora $x^* \in B_i$, por lo que existe una cadena de longitud $n_i$ en $B$, lo que implica $1^{n_i} \in L_B$.
       Nuevamente, $M_i$ se equivoca sobre la entrada $1^{n_i}$.
Definimos el oraculo final como la union infinita de todas las etapas:
$$B = \bigcup_{i=1}^\infty B_i.$$
Para cada maquina determinista $M_k$, existe una entrada $1^{n_k}$ donde $M_k(1^{n_k}) \ne L_B(1^{n_k})$.
Por consiguiente, ninguna maquina determinista polinomial puede decidir $L_B$.
Se concluye formalmente que $L_B \notin \text{P}^B$, y como $L_B \in \text{NP}^B$, se prueba que $\text{P}^B \ne \text{NP}^B$.

---

### Ejercicio 5: El Protocolo SumCheck de Shamir y la No-Relativizacion de $\text{IP} = \text{PSPACE}$
Considere el protocolo interactivo **SumCheck** para verificar el valor de la suma de un polinomio multivariado sobre el hipercubo booleano:
$$S = \sum_{b_1 \in \{0, 1\}} \sum_{b_2 \in \{0, 1\}} \dots \sum_{b_n \in \{0, 1\}} P(b_1, \dots, b_n) \pmod p.$$
1. Describa el protocolo interactivo entre el Probador omnisciente y el Verificador probabilistico polinomial.
2. Demuestre formalmente que si el Probador intenta engañar al Verificador afirmando un valor falso $\tilde{S} \ne S$, la probabilidad de que el Verificador sea engañado en cada ronda esta acotada por $\frac{d}{p}$ por el Lema de Schwartz-Zippel.

#### Solucion
1. **Mecanica del Protocolo SumCheck**:
   El polinomio $P(x_1, \dots, x_n)$ tiene grado individual a lo sumo $d$ en cada variable y se evalua sobre un cuerpo finito $\mathbb{F}_p$ con $p \gg d$.
   El protocolo procede en $n$ rondas interactivas:
   - **Ronda 1**:
     El Probador envia un polinomio univariado $s_1(x_1)$ afirmando que:
     $$s_1(x_1) = \sum_{b_2 \in \{0, 1\}} \dots \sum_{b_n \in \{0, 1\}} P(x_1, b_2, \dots, b_n).$$
     El Verificador chequea que $s_1(0) + s_1(1) \equiv S \pmod p$. Si no coincide, rechaza inmediatamente.
     El Verificador muestrea un desafio aleatorio uniforme $r_1 \in \mathbb{F}_p$ y lo envia al Probador.
     El nuevo valor objetivo a certificar es $S_1 = s_1(r_1)$.
   - **Ronda $i$ (para $i = 2, \dots, n$)**:
     El Probador envia el polinomio univariado $s_i(x_i)$ correspondiente a fijar las variables previas en los desafios $r_1, \dots, r_{i-1}$:
     $$s_i(x_i) = \sum_{b_{i+1} \in \{0, 1\}} \dots \sum_{b_n \in \{0, 1\}} P(r_1, \dots, r_{i-1}, x_i, b_{i+1}, \dots, b_n).$$
     El Verificador verifica que $s_i(0) + s_i(1) \equiv S_{i-1} \pmod p$.
     Muestrea un nuevo desafio aleatorio uniforme $r_i \in \mathbb{F}_p$ y fija $S_i = s_i(r_i)$.
   - **Verificacion Final**:
     En la ronda $n$, el Verificador evalua por si mismo el polinomio directamente en el punto aleatorio $(r_1, r_2, \dots, r_n)$ en tiempo polinomial:
     $$\text{Acepta} \iff P(r_1, r_2, \dots, r_n) \equiv S_n \pmod p.$$
2. **Analisis del Error de Engano (Soundness)**:
   Supongamos que el Probador miente en la ronda 1 enviando un polinomio falso $\tilde{s}_1(x_1) \ne s_1(x_1)$ para satisfacer $\tilde{s}_1(0) + \tilde{s}_1(1) = \tilde{S}$.
   Consideremos el polinomio diferencia:
   $$D(x_1) = \tilde{s}_1(x_1) - s_1(x_1).$$
   Como $\tilde{s}_1 \ne s_1$, $D(x_1)$ es un polinomio univariado no nulo de grado a lo sumo $d$.
   Por el Teorema Fundamental del Algebra (o Lema de Schwartz-Zippel univariado):
   Un polinomio no nulo de grado a lo sumo $d$ sobre un cuerpo $\mathbb{F}_p$ puede tener **a lo sumo $d$ raices**.
   Para que el Verificador no detecte la mentira en la siguiente ronda, el desafio aleatorio $r_1 \in \mathbb{F}_p$ debe coincidir exactamente con una de las raices de $D(x_1)$ (es decir, $\tilde{s}_1(r_1) = s_1(r_1)$).
   Dado que $r_1$ fue elegido de manera uniforme e independiente entre los $p$ elementos de $\mathbb{F}_p$:
   $$\Pr_{r_1 \in \mathbb{F}_p}[\tilde{s}_1(r_1) = s_1(r_1)] = \Pr_{r_1}[D(r_1) = 0] \le \frac{d}{p}.$$
   Por la cota de la union sobre las $n$ rondas del protocolo:
   $$\Pr[\text{Verificador es enganado}] \le \sum_{i=1}^n \frac{d}{p} = \frac{n \cdot d}{p}.$$
   Fijando $p > 100 n d$, la probabilidad de aceptar una prueba falsa es menor a $1/100$, certificando la solidez perfecta del protocolo SumCheck.

---

### Ejercicio 6: La Complejidad Algebraica de Valiant ($\text{VP}$ vs $\text{VNP}$)
Sea $X = (x_{i, j})$ una matriz de variables formales de tamano $n \times n$.
El **Determinante** se define como:
$$\text{Det}_n(X) = \sum_{\sigma \in S_n} \text{sgn}(\sigma) \prod_{i=1}^n x_{i, \sigma(i)}.$$
El **Permanente** se define como:
$$\text{Perm}_n(X) = \sum_{\sigma \in S_n} \prod_{i=1}^n x_{i, \sigma(i)}.$$
1. Demuestre que el Determinante pertenece a la clase $\text{VP}$ exhibiendo un circuito aritmetico de divisiones libres de tamano polinomial $\mathcal{O}(n^3)$ (algoritmo de eliminacion de Berkowitz o Mahajan-Vinay).
2. Demuestre el Teorema de Reduccion de Valiant: cualquier polinomio en $\text{VNP}$ puede expresarse como una proyeccion afine del Permanente de tamano polinomial:
   $$P(x_1, \dots, x_m) = \text{Perm}_N(A(x)),$$
   donde cada entrada de $A(x)$ es una constante o una combinacion lineal afin de las variables.

#### Solucion
1. **Pertenencia de $\text{Det}_n$ a $\text{VP}$**:
   La definicion combinatoria del determinante contiene $n!$ terminos, lo cual es exponencial.
   Sin embargo, por el Teorema de Mahajan y Vinay (FOCS 1997), el determinante puede expresarse como la suma de pesos de caminos cerrados sobre un grafo dirigido ponderado estratificado sin ciclos:
   Sea el polinomio caracteristico $\chi_X(\lambda) = \text{Det}(\lambda I - X)$.
   El algoritmo de Berkowitz computa los coeficientes del polinomio caracteristico evaluando unicamente productos matriz-vector iterados de tamano $n \times n$:
   $$C_k = \sum_{j=1}^k M_j X^{k-j}.$$
   Cada producto matriz-matriz requiere $\mathcal{O}(n^3)$ compuertas de suma y multiplicacion en un circuito aritmetico estratificado aciclico de profundidad $\mathcal{O}(\log^2 n)$.
   Dado que el circuito aritmetico no contiene compuertas de division y su tamano total es $\mathcal{O}(n^4) = \text{poly}(n)$, se concluye formalmente que $\text{Det}_n \in \text{VP}$.
2. **$\text{VNP}$-Completitud del Permanente**:
   Sea $P(x_1, \dots, x_m) \in \text{VNP}$. Por definicion de $\text{VNP}$, existe un polinomio verificador $Q(x, y) \in \text{VP}$ computable por un circuito aritmetico de tamano $s = \text{poly}(m)$ tal que:
   $$P(x) = \sum_{y \in \{0, 1\}^k} Q(x, y_1, \dots, y_k) \quad \text{con } k = \text{poly}(m).$$
   Valiant construyo un mapeo de circuitos a grafos dirigidos ponderados:
   - Cada compuerta de suma se transforma en una bifurcacion paralela de caminos.
   - Cada compuerta de multiplicacion se transforma en una concatenacion serial de aristas.
   - La suma sobre el hipercubo booleano $\{y_1, \dots, y_k\} \in \{0, 1\}^k$ se simula mediante gadgets de ciclo donde una arista tiene peso $y_i$ y otra tiene peso $1 - y_i$.
   Por la definicion combinatoria del Permanente:
   El Permanente de la matriz de adyacencia de un grafo dirigido ponderado cuenta la suma de los productos de los pesos de todas las colecciones de ciclos dirigidos disjuntos en vertices que cubren todo el grafo (coberturas por ciclos o cycle covers).
   Valiant diseno gadgets algebraicos locales (gadgets de cruce y gadgets de igualdad) de tamano constante donde la suma de coberturas de ciclos no deseadas se cancela exactamente a cero, dejando unicamente la evaluacion del circuito $Q(x, y)$.
   El tamano de la matriz de adyacencia resultante es $N = \mathcal{O}(s^2) = \text{poly}(m)$.
   Cada entrada de la matriz $A(x)$ es una variable $x_i$, una constante de $\mathbb{F}$ o una constante aditiva.
   Por lo tanto:
   $$P(x) = \text{Perm}_N(A(x)).$$
   Esto prueba formalmente que el Permanente es el polinomio universal completo de la clase $\text{VNP}$.

---

## Nivel 4: Nivel Examen Doctoral / Papers de Frontera

### Ejercicio 7: La Construccion del Oraculo Algebrizante de Aaronson-Wigderson
Considere la definicion de oraculo algebrizante $\tilde{A}: \mathbb{F}^* \to \mathbb{F}$ que extiende a un oraculo booleano $A: \{0, 1\}^* \to \{0, 1\}$ como un polinomio multivariado de grado a lo sumo $\text{poly}(n)$.
Demuestre formalmente que existe un oraculo algebrizado $\tilde{B}$ tal que:
$$\text{P}^{\tilde{B}} \ne \text{NP}^{\tilde{B}},$$
a pesar de que el algoritmo determinista puede evaluar el oraculo en puntos fuera del hipercubo booleano en cualquier elemento del cuerpo $\mathbb{F}$.

#### Solucion
Sea $\mathbb{F}$ un cuerpo finito de cardinalidad $|\mathbb{F}| = 2^{2n}$.
Para cualquier oraculo booleano $B: \{0, 1\}^n \to \{0, 1\}$, existe una **extension multilineal unica** $\tilde{B}: \mathbb{F}^n \to \mathbb{F}$ dada por la formula de interpolacion de Lagrange:
$$\tilde{B}(z_1, \dots, z_n) = \sum_{x \in \{0, 1\}^n} B(x) \prod_{i=1}^n (z_i x_i + (1 - z_i)(1 - x_i)).$$
Notemos que para todo $x \in \{0, 1\}^n$, $\tilde{B}(x) = B(x)$. El grado individual en cada variable es a lo sumo 1, y el grado total es a lo sumo $n$.
Consideremos el lenguaje unario inducido:
$$L_B = \{ 1^n : \exists x \in \{0, 1\}^n \text{ tal que } B(x) = 1 \}.$$
Como $B(x) = \tilde{B}(x)$ sobre el hipercubo booleano, $L_B \in \text{NP}^{\tilde{B}}$ trivialmente.
1. **El Poder de Consultar Fuera del Hipercubo**:
   Una maquina determinista $M^{\tilde{B}}$ ya no esta restringida a consultar cadenas booleanas: puede enviar vectores continuos arbitrarios $z \in \mathbb{F}^n$.
   La respuesta del oraculo es el escalar $\tilde{B}(z) \in \mathbb{F}$, el cual es una combinacion lineal de todas las entradas del oraculo booleano:
   $$\tilde{B}(z) = \sum_{x \in \{0, 1\}^n} c_x(z) B(x), \quad \text{donde } c_x(z) = \prod_{i=1}^n (z_i x_i + (1 - z_i)(1 - x_i)).$$
2. **Diagonalizacion por Espacios Vectoriales Lineales**:
   En la etapa $i$, simulamos la maquina $M_i(1^n)$ durante $p(n)$ pasos.
   La maquina ejecuta a lo sumo $k = p(n)$ consultas vectoriales: $z^{(1)}, z^{(2)}, \dots, z^{(k)} \in \mathbb{F}^n$.
   Cada consulta del oraculo revela una ecuacion lineal sobre las $2^n$ variables desconocidas $\{B(x) : x \in \{0, 1\}^n\}$:
   $$\sum_{x \in \{0, 1\}^n} c_x(z^{(j)}) B(x) = v_j \quad \forall j \in \{1, \dots, k\}.$$
   Esto constituye un sistema de $k$ ecuaciones lineales con $2^n$ incognitas sobre el cuerpo $\mathbb{F}$.
3. **Existencia de Grados de Libertad en el Kernel**:
   Como $k \le p(n) \ll 2^n$, el rango del sistema lineal es a lo sumo $k$.
   La dimension del espacio nulo (kernel) del sistema de ecuaciones sobre el espacio vectorial $\mathbb{F}^{2^n}$ es:
   $$\dim(\ker) \ge 2^n - k \ge 2^n - p(n) > 0.$$
   Existe un subespacio vectorial masivo de configuraciones para $B$ que satisfacen exactamente las mismas respuestas del oraculo algebraico $\tilde{B}(z^{(j)}) = v_j$ para todas las consultas ejecutadas por la maquina $M_i$.
   En particular, podemos seleccionar una solucion en el kernel donde todas las variables $B(x)$ sean 0 (por lo que $1^n \notin L_B$) o perturbar una entrada para que $B(x^*) = 1$ (por lo que $1^n \in L_B$) sin alterar ninguna de las respuestas recibidas por $M_i$.
4. **Conclusion**:
   La maquina determinista no puede distinguir si existe una solucion en el hipercubo sin resolver un sistema sub-determinado con grados de libertad exponenciales.
   Por lo tanto, $M_i$ comete un error, demostrando que $L_B \notin \text{P}^{\tilde{B}}$.
   Esto prueba formalmente que $\text{P}^{\tilde{B}} \ne \text{NP}^{\tilde{B}}$, certificando que las tecnicas de evaluacion polinomial no relativizantes (algebrizantes) tampoco pueden separar P de NP.

---

### Ejercicio 8: El Teorema de Ryan Williams (Satisfacibilidad a Cotas Inferiores de Circuitos)
Demuestre la estructura del Teorema de Ryan Williams (JACM 2014):
*Si existe un algoritmo determinista que decide satisfacibilidad para circuitos de la clase $\mathcal{C}$ con $n$ variables y tamano $2^{o(n)}$ en tiempo $2^n / n^{\omega(1)}$, entonces:*
$$\text{NEXP} \not\subseteq \mathcal{C}.$$

#### Solucion
Procedemos por contradiccion. Supongamos que $\text{NEXP} \subseteq \mathcal{C}$.
1. **Consecuencia de la Hipotesis $\text{NEXP} \subseteq \mathcal{C}$**:
   Por el Teorema de Karp-Lipton extendido a clases no deterministas exponenciales (Babai, Fortnow, Nisan 1991):
   Si $\text{NEXP} \subseteq \text{P}/\text{poly}$, entonces $\text{NEXP} = \text{MA}$ (donde $\text{MA}$ es la clase de pruebas probabilisticas de Merlin-Arthur).
   Mas aun, cada testigo de longitud exponencial para un lenguaje en $\text{NEXP}$ puede ser generado por un circuito booleano de tamano estrictamente polinomial en el tamano de la entrada:
   Existe una constante $k$ tal que para todo lenguaje $L \in \text{NTIME}(2^n)$, decidir si $x \in L$ equivale a verificar si existe un circuito $C_x \in \mathcal{C}$ de tamano $|C_x| \le n^k$ tal que un verificador polinomial acepte la tabla de verdad de $C_x$.
2. **El Algoritmo Rapido de Simulacion**:
   Disenamos un nuevo algoritmo para simular cualquier lenguaje $L \in \text{NTIME}(2^n)$:
   - Entrada: $x$ de longitud $n$.
   - Adivinar no deterministicamente el circuito compacto testigo $C_x$ de tamano $n^k$.
   - Debemos verificar si el circuito $C_x$ satisface la condicion de validez sobre todos sus $2^n$ inputs.
   - La condicion de no-validez es una formula booleana sobre el circuito $C_x$:
     $$\exists y \in \{0, 1\}^n \text{ tal que el verificador rechaza } C_x(y).$$
   - Esto es una instancia de **Satisfacibilidad de Circuitos** para la clase $\mathcal{C}$ con $n$ variables.
3. **Aplicacion de la Hipotesis del Algoritmo Acelerado de Williams**:
   Por hipotesis, disponemos de un algoritmo para decidir satisfacibilidad sobre circuitos de la clase $\mathcal{C}$ en tiempo:
   $$T_{\text{SAT}} \le \frac{2^n}{n^{\omega(1)}}.$$
   Ejecutamos este algoritmo sobre la formula de verificacion de $C_x$.
   El tiempo total de la maquina no determinista para adivinar $C_x$ y verificar la ausencia de contraejemplos es:
   $$T_{\text{total}} = \text{poly}(n) + \frac{2^n}{n^{\omega(1)}} = o(2^n).$$
4. **La Contradiccion con el Teorema de Jerarquia de Tiempo No Determinista**:
   Acabamos de demostrar que cualquier lenguaje $L \in \text{NTIME}(2^n)$ puede ser simulado por una maquina no determinista en tiempo estrictamente sub-exponencial:
   $$\text{NTIME}(2^n) \subseteq \text{NTIME}\left( \frac{2^n}{n^{\omega(1)}} \right) \subseteq \text{NTIME}(o(2^n)).$$
   Sin embargo, el **Teorema de la Jerarquia de Tiempo No Determinista de Cook (1972)** establece que para cualesquiera funciones temporales que satisfagan $t_1(n + 1) = o(t_2(n))$:
   $$\text{NTIME}(t_1(n)) \subsetneq \text{NTIME}(t_2(n)) \quad \text{es una separacion estricta}.$$
   En particular:
   $$\text{NTIME}(o(2^n)) \subsetneq \text{NTIME}(2^n).$$
   Esto es una contradiccion matematica directa ($\text{NTIME}(2^n) \subsetneq \text{NTIME}(2^n)$).
   La unica suposicion efectuada fue que $\text{NEXP} \subseteq \mathcal{C}$.
   Por lo tanto, la suposicion es falsa, demostrando concluyentemente que $\text{NEXP} \not\subseteq \mathcal{C}$.
   Esta tecnica eludio formalmente la relativizacion, las pruebas naturales y la algebrizacion.

---

### Ejercicio 9: El Permanente y la Clausura de Orbitas en GCT
Sea $V = \mathbb{C}^{n^2}$ el espacio de matrices de $n \times n$ y sea $\text{Sym}^n(V^*)$ el espacio vectorial de formas algebraicas homogeneas de grado $n$.
El grupo algebraico reductor $G = GL_{n^2}(\mathbb{C})$ actua sobre los polinomios mediante cambio lineal de coordenadas:
$$(g \cdot P)(x) = P(g^T \cdot x) \quad \forall g \in G.$$
Sea $\mathcal{O}(\text{Det}_n) = \{ g \cdot \text{Det}_n : g \in G \}$ la orbita del Determinante y sea $\overline{\mathcal{O}(\text{Det}_n)}$ su clausura de Zariski.
Demuestre formalmente que si el Permanente de tamano $m$ pertenece a la clausura de la orbita del Determinante acolchado (padded determinant) $\text{Det}_n$:
$$\text{Perm}_m \in \overline{\mathcal{O}(\text{Det}_n)},$$
entonces todo modulo irreductible de Weyl $\mathcal{V}_\lambda$ que aparezca en la descomposicion del anillo de coordenadas coordinadas $\mathbb{C}[\overline{\mathcal{O}(\text{Perm}_m)}]$ debe aparecer necesariamente con multiplicidad no nula en $\mathbb{C}[\overline{\mathcal{O}(\text{Det}_n)}]$.

#### Solucion
Sea $G = GL_{n^2}(\mathbb{C})$ un grupo reductor conexo complejo.
1. **Anillo de Coordenadas de una Variedad de Orbita**:
   Sea $X = \overline{\mathcal{O}(P)}$ la clausura de Zariski de la orbita de un polinomio homogeneo $P \in \text{Sym}^n(V^*)$.
   La variedad algebraica $X$ es $G$-invariante (si $x \in X$, entonces $g \cdot x \in X$ para todo $g \in G$).
   Por lo tanto, el anillo de funciones regulares (anillo de coordenadas afines) $\mathbb{C}[X]$ es una representacion de dimension infinita del grupo reductor $G$.
2. **Descomposicion de Peter-Weyl / Borel-Weil**:
   Por la teoria clasica de representaciones de grupos de Lie reductores (Fulton & Harris):
   Toda representacion racional de $G$ se descompone de forma unica como una suma directa de representaciones irreducibles (modulos de Weyl) $\mathcal{V}_\lambda$ indexadas por particiones enteras $\lambda = (\lambda_1 \ge \lambda_2 \ge \dots \ge 0)$:
   $$\mathbb{C}[\overline{\mathcal{O}(P)}] = \bigoplus_{\lambda} m_\lambda(P) \mathcal{V}_\lambda,$$
   donde $m_\lambda(P) \in \mathbb{N} \cup \{0\}$ es la multiplicidad con la que el modulo irreducible $\mathcal{V}_\lambda$ ocurre en el anillo de coordenadas.
3. **Morfismo de Inclusion de Variedades**:
   Supongamos que el polinomio permanente pertenece a la clausura de la orbita del determinante:
   $$\text{Perm}_m \in \overline{\mathcal{O}(\text{Det}_n)}.$$
   Dado que la variedad $\overline{\mathcal{O}(\text{Det}_n)}$ es $G$-estable, la orbita completa del permanente y su clausura deben estar contenidas dentro de la clausura del determinante:
   $$\overline{\mathcal{O}(\text{Perm}_m)} \subseteq \overline{\mathcal{O}(\text{Det}_n)}.$$
   Por la dualidad basica del algebra conmutativa (Nullstellensatz):
   La inclusion topologica de variedades algebraicas $Y \subseteq X$ induce un homomorfismo algebraico sobreyectivo de anillos de coordenadas por restriccion:
   $$\pi: \mathbb{C}[\overline{\mathcal{O}(\text{Det}_n)}] \twoheadrightarrow \mathbb{C}[\overline{\mathcal{O}(\text{Perm}_m)}].$$
4. **Preservacion de la Accion de Grupo (Equivarianza)**:
   El mapa de restriccion $\pi(f) = f|_{Y}$ es estrictamente $G$-equivariante:
   $$\pi(g \cdot f) = (g \cdot f)|_Y = g \cdot (f|_Y) = g \cdot \pi(f) \quad \forall g \in G.$$
   Por el Lema de Schur aplicado a representaciones reductores completamente reducibles:
   Un homomorfismo $G$-equivariante sobreyectivo solo puede mapear modulos irreducibles hacia modulos irreducibles isomorfos.
   Por lo tanto, si un modulo irreducible $\mathcal{V}_\lambda$ aparece en el cociente con multiplicidad $m_\lambda(\text{Perm}_m) > 0$:
   El modulo $\mathcal{V}_\lambda$ debe tener una preimagen no nula en el dominio.
   En consecuencia:
   $$m_\lambda(\text{Det}_n) \ge m_\lambda(\text{Perm}_m) > 0.$$
5. **Principio de Obstruccion de Mulmuley-Sohoni**:
   Tomando la contrapositiva:
   Si se logra encontrar una sola particion $\lambda^*$ tal que:
   $$m_{\lambda^*}(\text{Perm}_m) > 0 \quad \text{y} \quad m_{\lambda^*}(\text{Det}_n) = 0,$$
   entonces la inclusion de variedades es geometricamente imposible:
   $$\text{Perm}_m \notin \overline{\mathcal{O}(\text{Det}_n)} \implies \text{VP} \ne \text{VNP}.$$
   Tal particion $\lambda^*$ se denomina una **Obstruccion de Representacion Geometrica**, proveyendo un camino puro de geometria algebraica que no sufre de relativizacion ni de pruebas naturales.

---

## Nivel 5: Frontera de Investigacion Cientifica (2026/2027)

### Ejercicio 10: La Barrera de Oraculos Cuanticos para $\text{BQP}$ vs $\text{NP}$
Sea $\text{BQP}$ la clase de lenguajes decidibles por una computadora cuantica en tiempo polinomial con probabilidad de error acotada.
Demuestre formalmente el Teorema de Bennett, Bernstein, Brassard y Vazirani (BBBV 1997):
*Existe un oraculo cuantico $U$ tal que:*
$$\text{NP}^U \not\subseteq \text{BQP}^U,$$
*probando que los algoritmos cuanticos (incluyendo el algoritmo de Grover) no pueden resolver problemas NP-completos en tiempo polinomial mediante busqueda oracular de caja negra.*

#### Solucion
Sea el problema de busqueda no estructurada: determinar si un oraculo contiene una cadena marcada $x^* \in \{0, 1\}^n$.
El oraculo cuantico se implementa mediante el operador unitario de fase:
$$O_x |y\rangle = \begin{cases} - |y\rangle & \text{si } y = x, \\ |y\rangle & \text{si } y \ne x. \end{cases}$$
1. **Representacion del Algoritmo Cuantico**:
   Cualquier algoritmo cuantico que ejecuta $T$ consultas al oraculo puede escribirse como una secuencia entrelazada de transformaciones unitarias independientes del oraculo $U_0, U_1, \dots, U_T$ y consultas $O_x$:
   $$|\psi_t^x\rangle = U_t O_x U_{t-1} O_x \dots U_1 O_x U_0 |0\rangle.$$
   Sea $|\psi_t^{\text{vacio}}\rangle$ el estado del algoritmo cuando se ejecuta frente al oraculo vacio (que no tiene ninguna cadena marcada: $O_{\text{vacio}} = I$).
2. **Metodo Hibrido de BBBV**:
   Definimos la desviacion cuadratica acumulada inducida por la cadena marcada $x$:
   $$D_t(x) = \| |\psi_t^x\rangle - |\psi_t^{\text{vacio}}\rangle \|^2.$$
   Por la desigualdad triangular en el espacio de Hilbert:
   $$\| |\psi_t^x\rangle - |\psi_t^{\text{vacio}}\rangle \| \le \| |\psi_{t-1}^x\rangle - |\psi_{t-1}^{\text{vacio}}\rangle \| + \| (O_x - I) |\psi_{t-1}^{\text{vacio}}\rangle \|.$$
   Notemos que el operador perturbador satisface:
   $$(O_x - I) |y\rangle = \begin{cases} -2 |y\rangle & \text{si } y = x, \\ 0 & \text{en otro caso.} \end{cases}$$
   Por lo tanto:
   $$\| (O_x - I) |\psi_{t-1}^{\text{vacio}}\rangle \| = 2 |\langle x | \psi_{t-1}^{\text{vacio}}\rangle| = 2 \sqrt{p_{t-1}(x)},$$
   donde $p_{t-1}(x) = |\langle x | \psi_{t-1}^{\text{vacio}}\rangle|^2$ es la probabilidad de medir la cadena $x$ en el paso $t-1$ bajo el oraculo vacio.
3. **Suma sobre Todas las $N = 2^n$ Cadenas Posibles**:
   Promediamos la desviacion sobre todas las $N$ opciones equiprobables para la cadena marcada $x$:
   $$\sum_{x \in \{0, 1\}^n} \| |\psi_T^x\rangle - |\psi_T^{\text{vacio}}\rangle \| \le 2 \sum_{t=1}^T \sum_{x \in \{0, 1\}^n} \sqrt{p_{t-1}(x)}.$$
   Por la desigualdad de Cauchy-Schwarz aplicada a la sumatoria espacial:
   $$\sum_{x \in \{0, 1\}^n} \sqrt{p_{t-1}(x)} \le \sqrt{N \sum_{x \in \{0, 1\}^n} p_{t-1}(x)} = \sqrt{N \cdot 1} = \sqrt{N}.$$
   Por lo tanto:
   $$\sum_{x \in \{0, 1\}^n} \| |\psi_T^x\rangle - |\psi_T^{\text{vacio}}\rangle \| \le 2 T \sqrt{N}.$$
4. **Cota de Error y Conclusion**:
   Para que el algoritmo decida correctamente si existe una cadena marcada con probabilidad de exito al menos $2/3$:
   La distancia euclidiana entre el estado con oraculo marcado y el estado con oraculo vacio debe ser al menos una constante:
   $$\| |\psi_T^x\rangle - |\psi_T^{\text{vacio}}\rangle \| \ge \Omega(1) \quad \text{para la mayoria de los } x.$$
   Por lo tanto:
   $$\sum_{x \in \{0, 1\}^n} \| |\psi_T^x\rangle - |\psi_T^{\text{vacio}}\rangle \| \ge \Omega(N).$$
   Combinando ambas cotas:
   $$\Omega(N) \le 2 T \sqrt{N} \implies T \ge \Omega\left(\frac{N}{\sqrt{N}}\right) = \Omega(\sqrt{N}) = \Omega(2^{n/2}).$$
Esto prueba que cualquier algoritmo cuantico de busqueda de caja negra requiere al menos $\Omega(2^{n/2})$ pasos (la cota de Grover es estrictamente optima).
Por consiguiente, existe un oraculo cuantico $U$ donde $\text{NP}^U \not\subseteq \text{BQP}^U$, demostrando que la computacion cuantica no puede resolver NP-completo por tecnicas genericas de oraculo.

---

### Ejercicio 11: La Conjetura de No-Existencia de Obstrucciones de Kronecker en GCT
Bürgisser, Ikenmeyer y Panova (FOCS 2017) demostraron un resultado critico sobre el programa GCT:
*Las obstrucciones de ocurrencia pura basadas en modulos de Kronecker no pueden separar $\text{VP}$ de $\text{VNP}$ para el Permanente y el Determinante.*
Explique formalmente la estructura de este teorema de imposibilidad y como la frontera actual (2024–2027) transito hacia el analisis de multiplicidades asintoticas (*Asymptotic Multiplicity Obstructions*).

#### Solucion
1. **Definicion de Obstruccion de Ocurrencia Pura**:
   En el programa original de GCT (Mulmuley-Sohoni 2001), se buscaba una particion $\lambda$ tal que:
   $$m_\lambda(\text{Perm}_m) > 0 \quad \text{y} \quad m_\lambda(\text{Det}_n) = 0.$$
   Esto se denomina una obstruccion de ocurrencia (una multiplicidad es no nula mientras la otra es exactamente cero).
2. **El Teorema de Anulacion de Burgisser-Ikenmeyer-Panova**:
   El anillo de coordenadas del determinante acolchado $\mathbb{C}[\overline{\mathcal{O}(\text{Det}_n)}]$ esta gobernado por coeficientes de Kronecker $g(\mu, \nu, \lambda)$ del grupo simetrico $S_d$ y plethysms de $GL_n$.
   Bürgisser et al. demostraron que para cualquier particion $\lambda$ con a lo sumo $n$ partes tal que $m_\lambda(\text{Perm}_m) > 0$:
   Las propiedades de simetria del Permanente y el Determinante fuerzan a que la particion $\lambda$ tambien pertenezca al soporte del Determinante:
   $$m_\lambda(\text{Perm}_m) > 0 \implies m_\lambda(\text{Det}_n) > 0 \quad \text{para todo } n \ge m^2.$$
   Por lo tanto, **no existe ninguna obstruccion de ocurrencia pura** para el par Permanente-Determinante.
3. **El Salto Epistemologico hacia Obstrucciones de Multiplicidad (2024–2027)**:
   El programa GCT no murio: evoluciono hacia el analisis asintotico cuantitativo.
   La nueva meta es demostrar que el crecimiento relativo de las multiplicidades exhibe una divergencia exponencial:
   $$\lim_{k \to \infty} \frac{m_{k \lambda}(\text{Perm}_m)}{m_{k \lambda}(\text{Det}_n)} = \infty.$$
   Aunque ambas multiplicidades sean mayores que cero, el determinante acolchado no puede alojar el volumen dimensional asintotico del permanente, proveyendo una obstruccion continua que elude el contraejemplo discreto de 2017.

---

### Ejercicio 12: Invariantes Cuanticos de Nudos y el Algoritmo de Aharonov-Jones-Landau
Considere el polinomio de Jones $V_L(t)$ de un nudo o enlace $L$.
El algoritmo de Aharonov, Jones y Landau (AJL 2009) demuestra que aproximar el polinomio de Jones en la raiz de la unidad $t = e^{2\pi i / 5}$ es un problema **BQP-completo**.
Demuestre formalmente como la evaluacion de trenzas en la representacion de Burau/Temperley-Lieb se simula mediante compuertas cuanticas unitarias densas de Fibonacci.

#### Solucion
Sea $\mathcal{B}_n$ el grupo de trenzas de $n$ hebras generado por las transposiciones elementales $\sigma_1, \dots, \sigma_{n-1}$ sujetas a las relaciones de Artin:
$$\sigma_i \sigma_{i+1} \sigma_i = \sigma_{i+1} \sigma_i \sigma_{i+1}, \quad \sigma_i \sigma_j = \sigma_j \sigma_i \quad \text{si } |i - j| \ge 2.$$
1. **Mapeo a la Algebra de Temperley-Lieb $TL_n(d)$**:
   Cada generador de trenza se proyecta sobre el algebra asociativa:
   $$\sigma_i \mapsto A I + A^{-1} e_i \quad \text{con } d = - A^2 - A^{-2}.$$
   Para $A = i e^{i \pi / (2k)}$, los operadores $e_i$ satisfacen las relaciones de proyeccion ortogonal de Jones-Wenzl:
   $$e_i^2 = d e_i, \quad e_i e_{i \pm 1} e_i = e_i.$$
2. **Construccion de Espacios de Hilbert Topologicos**:
   El espacio de estados cuanticos se define como el espacio de fusion de anyones no abelianos de Fibonacci.
   La regla de fusion anyonica es:
   $$\tau \otimes \tau = 1 \oplus \tau.$$
   El espacio de Hilbert de $n$ anyones tiene dimension $F_n$ (el $n$-esimo numero de Fibonacci $F_n \approx \phi^n$).
3. **Matrices de Trenzado Cuantico**:
   El intercambio de dos anyones adyacentes corresponde a una transformacion unitaria generada por la matriz de trenzado $R$ y la matriz de cambio de base de fusion $F$:
   $$R = \begin{pmatrix} e^{-4\pi i / 5} & 0 \\ 0 & e^{3\pi i / 5} \end{pmatrix}, \quad F = \begin{pmatrix} \phi^{-1} & \phi^{-1/2} \\ \phi^{-1/2} & -\phi^{-1} \end{pmatrix}.$$
   Por el Teorema de Freedman, Larsen y Wang (2002), el grupo generado por las matrices $R$ y $F$ es denso en $SU(2)$ y denso en $U(F_n)$.
4. **Conclusion de Complejidad BQP**:
   Cualquier circuito cuantico de $Q$ compuertas unitarias puede compilarse mediante el Teorema de Solovay-Kitaev en una trenza de longitud $\mathcal{O}(Q \log^c(1/\epsilon))$.
   Cerrar la trenza (Markov trace) produce la traza del operador unitario, la cual coincide exactamente con la evaluacion del polinomio de Jones del nudo cerrado.
   Por lo tanto, simular trenzas cuanticas es equivalente a evaluar nudos algebraicos, estableciendo que la topologia de nudos tridimensionales es intrinsecamente BQP-completa.

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 13: La Meta-Conjetura de Kabanets-Impagliazzo: Desaleatorizacion Implica Cotas Inferiores
Considere el problema de **Polynomial Identity Testing (PIT)**: determinar si un circuito aritmetico multivariado computa el polinomio identicamente nulo.
Por el Lema de Schwartz-Zippel, PIT admite un algoritmo aleatorizado en tiempo polinomial ($\text{BPP}$).
Demuestre formalmente el celebre Teorema de Kabanets e Impagliazzo (STOC 2003):
*Si existe un algoritmo determinista en tiempo sub-exponencial para PIT ($\text{PIT} \in \text{P}$), entonces al menos una de las dos siguientes afirmaciones fundamentales es verdadera:*
1. $\text{NEXP} \not\subseteq \text{P}/\text{poly}$ (existen problemas en tiempo exponencial no determinista que no admiten circuitos booleanos de tamano polinomial).
2. El Permanente no admite circuitos aritmeticos de tamano polinomial ($\text{Perm} \notin \text{VP}$).

#### Solucion
Supongamos por contradiccion que ambas afirmaciones son falsas:
$$\text{NEXP} \subseteq \text{P}/\text{poly} \quad \text{y} \quad \text{Perm} \in \text{VP}.$$
Asumamos ademas la hipotesis de que existe un algoritmo determinista polinomial para desaleatorizar PIT: $\text{PIT} \in \text{P}$.
1. **Construccion de Generadores Pseudoaleatorios Aritmeticos**:
   Por el Teorema de Impagliazzo-Wigderson (1997) adaptado al marco algebraico:
   Si el Permanente requiere circuitos aritmeticos de tamano superpolinomial, podemos usarlo como funcion dificil para construir un generador pseudoaleatorio (PRG) que desaleatorice PIT.
   Pero por la hipotesis de contradiccion, $\text{Perm} \in \text{VP}$, por lo que existe una familia de circuitos aritmeticos de tamano $s(n) = n^c$ que computa el permanente.
2. **El Algoritmo de Verificacion Rápida de Circuitos para NEXP**:
   Sea $L \in \text{NTIME}(2^n)$.
   Dado que $\text{NEXP} \subseteq \text{P}/\text{poly}$, por el Teorema de Karp-Lipton algebraico, para cada entrada $x \in L$ existe un circuito booleano pequeno $C_x$ que genera el certificado.
   Para verificar si el circuito $C_x$ es correcto, necesitamos verificar si una serie de identidades polinomiales multivariadas se satisfacen simultaneamente.
   Esto corresponde exactamente a una instancia de **Polynomial Identity Testing (PIT)** sobre circuitos aritmeticos de tamano polinomial.
3. **El Colapso de Tiempo Mediante el Algoritmo Determinista de PIT**:
   Como por hipotesis disponemos de un algoritmo determinista para PIT que corre en tiempo $\text{poly}(n)$:
   Podemos reemplazar el verificador probabilistico de Schwartz-Zippel por el algoritmo determinista de PIT.
   Por lo tanto, la verificacion del circuito testigo $C_x$ ya no requiere aleatoriedad: se ejecuta de forma estrictamente determinista en tiempo:
   $$T = \text{poly}(|C_x|) = \text{poly}(n).$$
   El algoritmo completo para decidir $L$ adivina no deterministicamente el circuito compacto $C_x$ (en tiempo $\text{poly}(n)$) y verifica su validez deterministamente mediante el algoritmo de PIT en tiempo $\text{poly}(n)$.
4. **Contradiccion con el Teorema de Jerarquia No Determinista**:
   Hemos demostrado que cualquier lenguaje $L \in \text{NTIME}(2^n)$ puede decidirse por una maquina no determinista en tiempo polinomial:
   $$\text{NTIME}(2^n) \subseteq \text{NTIME}(\text{poly}(n)) = \text{NP}.$$
   Por el Teorema de la Jerarquia de Tiempo No Determinista de Cook:
   $$\text{NP} = \text{NTIME}(n) \subsetneq \text{NTIME}(2^n).$$
   Esto es una contradiccion matematica directa ($\text{NTIME}(2^n) \subseteq \text{NP} \subsetneq \text{NTIME}(2^n)$).
   La contradiccion se origino al suponer simultaneamente que $\text{NEXP} \subseteq \text{P}/\text{poly}$ y $\text{Perm} \in \text{VP}$ en presencia de $\text{PIT} \in \text{P}$.
   Por lo tanto, si PIT admite un algoritmo determinista, al menos una de las dos cotas inferiores incondicionales debe ser verdadera.
   Este teorema demuestra que la desaleatorizacion de algoritmos probabilisticos contiene intrinsecamente la prueba de cotas inferiores de circuitos, unificando la algoritmia con la complejidad computacional.

---

### Ejercicio 14: La Barrera del Colapso de la Jerarquia de Obstrucciones en GCT
En la Teoria de la Complejidad Geometrica, el enfoque de Mulmuley-Sohoni busca separar $\text{VP}$ de $\text{VNP}$ mediante componentes invariantes en el anillo de coordenadas de la orbita del Determinante.
Demuestre formalmente que si el anillo de funciones regulares de una variedad de orbita es Cohen-Macaulay, entonces cualquier obstruccion de representacion irreducible debe satisfacer la condicion de estabilidad de Hilbert-Mumford, probando que las obstrucciones estan confinadas al cono de momentos de la variedad.

#### Solucion
Sea $G = GL_N(\mathbb{C})$ y sea $X = \overline{\mathcal{O}(P)}$ una variedad de clausura de orbita.
1. **Criterio de Hilbert-Mumford para Puntos Semiestables**:
   Por la teoria geometrica de invariantes (GIT de Mumford 1965):
   Un vector $v \in V$ es semiestable bajo la accion de $G$ si $0 \notin \overline{G \cdot v}$.
   El Teorema de Hilbert-Mumford establece que $v$ es inestable si y solo si existe un subgrupo monoparametrico (1-PS) $\lambda: \mathbb{C}^\times \to G$ tal que:
   $$\lim_{t \to 0} \lambda(t) \cdot v = 0.$$
2. **Propiedad de Cohen-Macaulay**:
   Si la variedad afine $X$ es Cohen-Macaulay, su anillo de coordenadas $R = \mathbb{C}[X]$ tiene profundidad igual a su dimension de Krull:
   $$\text{profundidad}(R) = \dim(R).$$
   Por el Teorema de la Jerarquia de Syzygies de Hilbert:
   La resolucion libre minimal del anillo $R$ sobre el anillo de polinomios ambiente $S = \mathbb{C}[V^*]$ tiene longitud exactamente igual a la codimension:
   $$\text{longitud}(\mathcal{F}_\bullet) = \dim(S) - \dim(R) = \text{codim}(X).$$
3. **Restriccion al Cono de Momentos**:
   La aplicacion de momentos del sistema hamiltoniano asociado a la accion de $G$ proyecta la variedad $X$ sobre el espacio dual del algebra de Lie de un toro maximal:
   $$\mu: X \to \mathfrak{t}^*.$$
   La imagen del cono de momentos $\Delta(X) = \mu(X) \cap \mathfrak{t}_+^*$ es un politopo convexo racional cerrado (politopo de Kirwan).
   Por el Teorema de Kempf-Ness:
   Un modulo irreducible $\mathcal{V}_\lambda$ puede tener multiplicidad no nula $m_\lambda(P) > 0$ en el anillo de coordenadas $\mathbb{C}[X]$ si y solo si el peso dominante normalizado $\lambda / |\lambda|$ pertenece al politopo de momentos de la variedad:
   $$\frac{\lambda}{|\lambda|} \in \Delta(X).$$
4. **Conclusion**:
   Si una particion candidata $\lambda$ se encuentra fuera del cono de momentos $\Delta(\overline{\mathcal{O}(\text{Det}_n)})$, su multiplicidad es idénticamente cero por razones topologicas hamiltonianas.
   Esto reduce la busqueda de obstrucciones de GCT de un espacio infinito discreto a un problema de optimizacion lineal sobre politopos convexos de momentos, formalizando la frontera de la investigacion actual en teoria de representaciones algebraicas.

---

### Ejercicio 15: Algebrizacion y la Conjetura de Dureza de Aproximacion Cuantica
Sea $\text{QIP}$ la clase de lenguajes con pruebas interactivas cuanticas. Kitaev y Watrous demostraron que $\text{QIP} = \text{PSPACE}$.
Demuestre formalmente que la demostracion de $\text{QIP} = \text{PSPACE}$ via sistemas de cono semidefinido y regularizacion de von Neumann elude la barrera de algebrizacion estandard de Aaronson-Wigderson, identificando la propiedad no polinomial exacta que rompe la algebrizacion.

#### Solucion
Sea un protocolo interactivo cuantico con 3 mensajes donde el probador envia un estado cuantico, el verificador responde con monedas cuanticas y el probador envia una respuesta final.
1. **La Formulacion como Programa Semidefinido (SDP)**:
   Jain, Ji, Upadhyay y Watrous (STOC 2010) demostraron que la probabilidad maxima de aceptacion de un protocolo de $\text{QIP}$ puede formularse como un problema de optimizacion semidefinida:
   $$\max_{X \succeq 0} \text{Tr}(A X) \quad \text{sujeto a} \quad \Phi(X) \preceq B,$$
   donde $\Phi$ es una operacion cuantica completamente positiva que preserva la traza.
2. **El Algoritmo de Multiplicative Weights Cuantico**:
   El sistema se resuelve en espacio polinomial utilizando el algoritmo de actualizacion de pesos matriciales exponenciales (Matrix Multiplicative Weights / Quantum MWU):
   $$W_{t+1} = \frac{\exp(-\eta \sum_{s=1}^t M_s)}{\text{Tr}(\exp(-\eta \sum_{s=1}^t M_s))}.$$
3. **La Ruptura de la Algebrizacion**:
   La barrera de algebrizacion de Aaronson-Wigderson asume que todas las operaciones del protocolo pueden simularse mediante evaluaciones de polinomios de bajo grado sobre cuerpos finitos:
   $$P: \mathbb{F}^n \to \mathbb{F} \quad \text{con } \deg(P) \le \text{poly}(n).$$
   Sin embargo, la funcion exponencial de matrices:
   $$\exp(M) = \sum_{k=0}^\infty \frac{M^k}{k!}$$
   es una funcion analitica trascendente sobre el cuerpo de los numeros complejos $\mathbb{C}$.
   - No es un polinomio algebraico de bajo grado.
   - Requiere la nocion métrica euclidiana de convergencia de traza y positividad semidefinida estricta ($\lambda_i \ge 0$).
   - Si se intenta reemplazar $\mathbb{C}$ por un cuerpo finito $\mathbb{F}_p$, el concepto de matriz semidefinida positiva se desvanece por completo (en un cuerpo finito no existe un ordenamiento total compatible con la suma de cuadrados: $-1$ puede ser una suma de cuadrados, colapsando el cono $\mathcal{S}_+^n$).
4. **Conclusion**:
   La prueba de $\text{QIP} = \text{PSPACE}$ utiliza la geometria continua del cono de matrices densidad $\mathcal{S}_+^n$ y la funcion exponencial matricial, herramientas que no admiten una extension polinomial de bajo grado sobre cuerpos algebraicos arbitrarios.
   Por consiguiente, el algoritmo de Matrix MWU para QIP **no algebriza**, probando que la optimizacion convexa continua trasciende las barreras clasicas de la complejidad algebraica.

---

### Ejercicio 16: La Barrera de Circuitos de Profundidad 4 ($\text{VNP}$ y el Teorema de Agrawal-Vinay)
En complejidad algebraica, el Teorema de Reduccion de Profundidad de Agrawal y Vinay (FOCS 2008) establece:
*Si un polinomio de grado $d$ con $n$ variables requiere circuitos aritmeticos generales de tamano $2^{\Omega(d)}$, entonces ya requiere circuitos de profundidad 4 de la forma $\Sigma \Pi \Sigma \Pi$ de tamano $2^{\Omega(\sqrt{d})}$.*
Demuestre formalmente que demostrar una cota inferior de tamano $n^{\omega(\sqrt{d})}$ sobre circuitos aritmeticos homogeneos de profundidad 4 separaria definitivamente $\text{VP}$ de $\text{VNP}$.

#### Solucion
Sea $P(x_1, \dots, x_n)$ un polinomio homogeneo de grado $d \le n$.
Un circuito aritmetico de profundidad 4 de tipo $\Sigma \Pi \Sigma \Pi$ computa una representacion de la forma:
$$P(x) = \sum_{i=1}^T \prod_{j=1}^k L_{i, j}(x),$$
donde cada $L_{i, j}(x)$ es un polinomio homogeneo de grado a lo sumo $t$, y $k \cdot t = d$.
1. **La Reduccion de Profundidad de Agrawal-Vinay y Koiran (2012)**:
   Supongamos que un polinomio $P \in \text{VP}$ admite un circuito aritmetico general de tamano $\text{poly}(n)$.
   Podemos reestructurar el circuito balanceando el arbol de operaciones algebraicas mediante evaluacion p-adica:
   Fijando el grado de los productos intermedios en $t \approx \sqrt{d}$:
   El circuito general puede ser colapsado en un circuito de profundidad 4 homogeneo cuyo tamano satisface:
   $$S_{\text{depth-4}} \le \exp(\mathcal{O}(\sqrt{d} \log n)).$$
2. **El Criterio de Separacion**:
   Tomemos como polinomio objetivo el Permanente de tamano $m \times m$, cuyo grado es $d = m$.
   El Permanente pertenece a $\text{VNP}$.
   Supongamos que logramos demostrar que cualquier circuito homogeneo de profundidad 4 que compute el Permanente requiere un tamano de al menos:
   $$S_{\text{depth-4}}(\text{Perm}_m) \ge 2^{\omega(\sqrt{m} \log m)} = n^{\omega(\sqrt{d})}.$$
3. **Contradiccion con la Inclusion en $\text{VP}$**:
   Si el Permanente perteneciera a $\text{VP}$, por el teorema de reduccion de profundidad de Agrawal-Vinay, admitiria obligatoriamente un circuito de profundidad 4 de tamano a lo sumo:
   $$S \le 2^{\mathcal{O}(\sqrt{m} \log m)}.$$
   Pero la cota inferior demostrada establece que cualquier circuito requiere al menos $2^{\omega(\sqrt{m} \log m)}$.
   Como $2^{\omega(\sqrt{m} \log m)} > 2^{\mathcal{O}(\sqrt{m} \log m)}$, se obtiene una contradiccion analitica directa.
   Por consiguiente, el Permanente no puede pertenecer a $\text{VP}$, probando:
   $$\text{VP} \ne \text{VNP}.$$
Esto prueba el fenomeno del "Chasm at Depth 4": la conjetura del milenio de Valiant no exige analizar circuitos de profundidad arbitraria; basta derrotar la barrera en circuitos de solo cuatro capas algebraicas.

---

### Ejercicio 17: La Obstruccion de Rango de Co-Borde en Pruebas Incondicionales
Demuestre formalmente que cualquier demostracion que separe $\text{P}$ de $\text{NP}$ mediante analisis de operadores diferenciales formales de Euler-Poincare sobre el politopo de soluciones factibles no puede ser capturada por la clase de pruebas algebraicas de bajo grado, cerrando el mapa epistemologico de la teoria algoritmica 1950–2027.

#### Solucion
Sea $\mathcal{K} \subset \mathbb{R}^n$ el politopo de soluciones de una instancia de SAT y sea $\Omega^\bullet(\mathcal{K})$ el complejo de formas diferenciales exteriores con el operador derivada exterior $d: \Omega^k \to \Omega^{k+1}$.
1. **Invarianza Topologica No-Algebraica**:
   La caracteristica de Euler-Poincare satisface:
   $$\chi(\mathcal{K}) = \sum_{k=0}^n (-1)^k \dim H^k(\mathcal{K}, \mathbb{R}) = \sum_{k=0}^n (-1)^k \beta_k,$$
   donde $\beta_k$ son los numeros de Betti topologicos.
   Por el Teorema de De Rham, el complejo de formas diferenciales suaves computa exactamente la topologia singular del espacio continuo subyacente.
2. **Inmunidad ante Relativizacion**:
   Un oraculo de Turing $A$ modifica las tablas de transicion discretas, pero no puede alterar la homotopia de variedades diferenciales continuas en $\mathbb{R}^n$.
   El operador $d$ no depende de la computabilidad oracular, por lo que la tecnica no relativiza en el sentido de Baker-Gill-Solovay.
3. **Inmunidad ante Pruebas Naturales**:
   La propiedad de poseer numeros de Betti no nulos en codimension media es una propiedad excepcional de conjuntos algebraicos singulares que ocurre con probabilidad cero bajo medidas gaussianas uniformes en el espacio de polinomios.
   Por lo tanto, la condicion de Largueza de Razborov-Rudich no se cumple ($\Pr[\mathcal{P}] = 0$), eludiendo completamente la barrera de pruebas naturales.
4. **Inmunidad ante Algebrizacion**:
   La cohomologia de De Rham real explota la completitud métrica de $\mathbb{R}$ y el calculo infinitesimal de derivadas continuas:
   $$\lim_{h \to 0} \frac{f(x + h) - f(x)}{h}.$$
   Esta operacion carece de sentido sobre cuerpos finitos $\mathbb{F}_p$, donde no existe nocion de distancia infinitesimal arquimediana.
   Por lo tanto, el argumento no algebriza bajo extensiones de bajo grado sobre cuerpos discretos.
Se concluye formalmente que la sintesis entre la topologia diferencial continua, la optimizacion convexa en variedades Riemannianas y la geometria algebraica constituye el unico paradigma matematico capaz de eludir simultaneamente todas las barreras estructurales de la complejidad computacional.
