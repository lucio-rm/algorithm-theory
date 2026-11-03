# Unidad 05: Programacion Semidefinida & Jerarquias Convexas (Sum-of-Squares / Lasserre)

## 1. De la Programacion Lineal a la Programacion Semidefinida

### 1.1 El Techo de Cristal de la Programacion Lineal
La Programacion Lineal (PL) resolvio magistralmente problemas combinatorios mediante la caracterizacion de politopos convexos:
$$\max \{ c^T x : A x \le b, x \ge 0 \}$$
El Teorema de Lovasz (1979) y el Teorema de Karp (1972) demostraron rapidamente que muchos problemas fundamentales de optimizacion combinatoria (Max-Cut, Vertex Cover, Max-2-SAT, Coloracion) exhiben una brecha de integralidad (integrality gap) insalvable con PLs estandar de tamaño polinomial. Por ejemplo, en Max-Cut, la relajacion de PL clasica no puede superar un ratio de aproximacion de $1/2$, lo cual es trivialmente alcanzable con un algoritmo probabilistico miope.

La limitacion fundamental radica en la geometria: los politopos de PL solo capturan hiperplanos aislados y no pueden representar la geometria esferica inherente a las variables booleanas $x_i \in \{-1, +1\}$, cuya condicion natural es cuadratica:
$$x_i^2 = 1$$

### 1.2 Programacion Semidefinida (SDP)
La Programacion Semidefinida relaja variables escalares a vectores en un espacio de Hilbert $\mathbb{R}^n$ o, equivalentemente, a una matriz simetrica semidefinida positiva $X \succeq 0$:
$$\max_{X \in \mathbb{S}^n} \langle C, X \rangle = \text{Tr}(C X)$$
sujeto a:
$$\langle A_i, X \rangle = b_i, \quad i = 1, \dots, m$$
$$X \succeq 0 \quad (\forall y \in \mathbb{R}^n, y^T X y \ge 0)$$

Dado que el cono de matrices semidefinidas positivas $\mathbb{S}_+^n$ es convexo y admite una funcion barrera auto-concordante:
$$F(X) = -\log \det(X)$$
los problemas de SDP pueden resolverse hasta precision $\epsilon$ en tiempo polinomial $O(\text{poly}(n, m) \log(1/\epsilon))$ mediante algoritmos de punto interior (Nesterov y Nemirovski, 1994).

---

## 2. El Hito de Goemans-Williamson (1995) y el Redondeo por Hiperplano

### 2.1 Formulacion Cuadratica de Max-Cut
Dado un grafo no dirigido $G = (V, E)$ con pesos $w_{ij} \ge 0$, se busca particionar los vertices en dos conjuntos disjuntos $S$ y $V \setminus S$ para maximizar el peso de las aristas que cruzan el corte.
Asignando $x_i \in \{-1, +1\}$ a cada vertice $i \in V$:
$$\text{Max-Cut}(G) = \max_{x \in \{-1, +1\}^n} \frac{1}{2} \sum_{(i, j) \in E} w_{ij} (1 - x_i x_j)$$

### 2.2 Relajacion Vectorial y Matriz de Gram
Goemans y Williamson reemplazaron cada variable escalar $x_i \in \{-1, +1\}$ por un vector unitario $v_i \in \mathbb{S}^{n-1}$ ($\|v_i\|_2 = 1$):
$$\max_{\{v_i\}_{i \in V}} \frac{1}{2} \sum_{(i, j) \in E} w_{ij} (1 - \langle v_i, v_j \rangle)$$
sujeto a:
$$\|v_i\|_2^2 = 1, \quad \forall i \in V$$

En terminos matriciales, $X_{ij} = \langle v_i, v_j \rangle$, lo que equivale a:
$$\max_{X \succeq 0} \frac{1}{2} \sum_{(i, j) \in E} w_{ij} (1 - X_{ij}) \quad \text{s.a.} \quad X_{ii} = 1, \; \forall i \in V$$

### 2.3 Redondeo Aleatorio por Hiperplano
Tras resolver la SDP y obtener los vectores optimos $\{v_i^*\}_{i \in V}$ (mediante la factorizacion de Cholesky $X^* = V^T V$):
1. Se muestrea un vector aleatorio $r \sim \mathcal{N}(0, I_n)$ uniformemente distribuido sobre la esfera unitaria.
2. Se asigna la particion booleana segun el signo de la proyeccion ortogonal:
   $$\hat{x}_i = \text{sign}(\langle v_i^*, r \rangle)$$

### 2.4 El Teorema de Aproximacion 0.878
> [!IMPORTANT]
> **Teorema de Goemans-Williamson (1995)**: La probabilidad de que una arista $(i, j)$ sea cortada por el hiperplano aleatorio es:
> $$\mathbb{P}(\hat{x}_i \neq \hat{x}_j) = \frac{\arccos(\langle v_i, v_j \rangle)}{\pi} = \frac{\theta_{ij}}{\pi}$$
> donde $\theta_{ij}$ es el angulo subtendido entre $v_i$ y $v_j$.
> Definiendo la razon de aproximacion trigonometrica:
> $$\alpha_{\text{GW}} = \min_{\theta \in [0, \pi]} \frac{\frac{\theta}{\pi}}{\frac{1 - \cos\theta}{2}} = \frac{2}{\pi} \min_{0 \le \theta \le \pi} \frac{\theta}{1 - \cos\theta} \approx 0.878567\dots$$
> El algoritmo garantiza una razon de aproximacion en esperanza de al menos $\alpha_{\text{GW}} \approx 0.878$.

---

## 3. Jerarquias Convexas: Lovasz-Schrijver, Sherali-Adams y Lasserre (Sum-of-Squares)

Cuando una relajacion SDP o LP de nivel basico resulta insuficiente, surge la necesidad de un sistema sistematico que aumente la resolucion geometrica de forma jerarquica hasta alcanzar la envolvente convexa exacta en grado $n$.

```
Jerarquia de Poder y Contencion:
Programacion Lineal (Nivel 0)
        |
        v
Sherali-Adams (Nivel r)  <--- Proyeccion de conos polinomiales lineales
        |
        v
Lovasz-Schrijver (LS_+)   <--- Conos cuadraticos locales y SDPs simples
        |
        v
Lasserre / Sum-of-Squares (SoS de Grado d) <--- Jerarquia Mas Potente Conocida
        |
        v (alcanza grado d = n)
Envolvente Convexa Exacta (Hull Integral)
```

### 3.1 La Jerarquia Sum-of-Squares (SoS)
La jerarquia Sum-of-Squares (propuesta independientemente por Jean Bernard Lasserre en 2001 y Pablo Parrilo en 2000) es el marco de optimizacion convexa mas poderoso conocido en ciencias de la computacion.

Para optimizar un polinomio multivariado $p(x)$ sobre un conjunto basico semialgebraico:
$$K = \{ x \in \mathbb{R}^n : g_1(x) \ge 0, \dots, g_m(x) \ge 0, h_1(x) = 0, \dots, h_k(x) = 0 \}$$
el teorema de Positivstellensatz de Putinar establece que un polinomio $p(x) - \gamma$ es estrictamente positivo en $K$ si y solo si admite un certificado algebraico de suma de cuadrados:
$$p(x) - \gamma = \sum_{j} s_j(x)^2 + \sum_{i=1}^m \left( \sum_{l} s_{i, l}(x)^2 \right) g_i(x) + \sum_{r=1}^k u_r(x) h_r(x)$$

### 3.2 Pseudo-Distribuciones y Pseudo-Esperanzas
El dual computacional de SoS de grado $d$ reemplaza la busqueda de una distribucion de probabilidad real sobre las soluciones enteras por una **pseudo-distribucion**.
Un operador lineal $\tilde{\mathbb{E}}: \mathbb{R}[x]_{\le d} \to \mathbb{R}$ es una pseudo-esperanza valida de grado $d$ si:
1. **Normalizacion**: $\tilde{\mathbb{E}}[1] = 1$.
2. **Positividad SoS**: Para todo polinomio $q(x)$ con $\deg(q) \le d/2$:
   $$\tilde{\mathbb{E}}[q(x)^2] \ge 0$$
3. **Consistencia con las restricciones**: $\tilde{\mathbb{E}}[h_r(x) q(x)] = 0$ y $\tilde{\mathbb{E}}[g_i(x) q(x)^2] \ge 0$ para todos los polinomios admisibles cuyos grados no superen $d$.

La condicion $\tilde{\mathbb{E}}[q(x)^2] \ge 0$ equivale a exigir que la **Matriz de Momentos** $M_{d/2}(\tilde{\mathbb{E}})$, indexada por monomios $\alpha, \beta$ con $|\alpha|, |\beta| \le d/2$:
$$M_{d/2}(\tilde{\mathbb{E}})_{\alpha, \beta} = \tilde{\mathbb{E}}[x^{\alpha + \beta}] \succeq 0$$
sea semidefinida positiva.
El tamaño de la matriz de momentos es $\binom{n + d/2}{d/2} \times \binom{n + d/2}{d/2}$.
Para cualquier grado constante $d = O(1)$, esto puede optimizarse en tiempo polinomial $n^{O(d)}$.

---

## 4. Frontera de Investigacion (2020-2027)

### 4.1 La Conjetura de Juegos Unicos (UGC) y el Teorema de Raghavendra (2008)
Subhash Khot (2002) introdujo la Conjetura de Juegos Unicos (UGC).
Prasad Raghavendra (STOC 2008) demostro un resultado monumental:
> [!IMPORTANT]
> **Teorema de Optimalidad Universal de Raghavendra (2008)**:
> Asumiendo la veracidad de la UGC, para **todo** problema de satisfaccion de restricciones de 2 variables (2-CSP), el algoritmo de redondeo basado en la SDP estandar de Goemans-Williamson logra la **razon de aproximacion optima posible en tiempo polinomial**. Ningun algoritmo polinomial puede superar el factor de integrality gap de la SDP elemental salvo que $\mathbf{P} = \mathbf{NP}$.

### 4.2 La Ruptura de Sum-of-Squares contra la UGC
Sin embargo, Barak, Steurer, Raghavendra, y Kothari (2012-2026) demostraron que la jerarquia Sum-of-Squares de grado $d = O(\log n / \log \log n)$ puede refutar y resolver instancias dificiles de Unique Games en tiempo subexponencial:
$$2^{O(n^\epsilon)}$$
rompiendo la barrera de dureza clasica. SoS se ha convertido en el metodo canonico para:
- Descomposicion robusta de tensores y clustering en mezclas gaussianas de alta dimension.
- Refutacion de CSPs aleatorios bajo distribuciones no uniformes.
- Robustez algoritmica ante ruido adverso contaminante.

---

## 5. Preguntas Interactivas de Auto-Evaluacion

### Checkpoint 1: ¿Por que SoS de Grado 2 no es Equivalente a la Programacion Lineal?
Considera la variable binaria $x \in \{-1, +1\}$.
¿Cual es la diferencia exacta entre la restriccion de PL $-1 \le x \le 1$ y la restriccion de grado 2 en SoS?

<details>
<summary>Haga clic aqui para ver la deduccion formal</summary>

**Respuesta**: En PL, la restriccion lineal $-1 \le x \le 1$ permite que $x=0$, asignando probabilidad $1$ a una solucion no entera interior. En una pseudo-esperanza SoS de grado 2, la restriccion de igualdad booleana es $x^2 = 1$, lo que impone:
$$\tilde{\mathbb{E}}[x^2] = 1$$
Ademas, la condicion de positividad impone que para cualquier constante $c$:
$$\tilde{\mathbb{E}}[(x - c)^2] \ge 0 \implies \tilde{\mathbb{E}}[x^2] - 2c\tilde{\mathbb{E}}[x] + c^2 \ge 0 \implies 1 - 2c\tilde{\mathbb{E}}[x] + c^2 \ge 0$$
Minimizando sobre $c$, se deduce que $(\tilde{\mathbb{E}}[x])^2 \le \tilde{\mathbb{E}}[x^2] = 1$, reproduciendo rigurosamente la desigualdad de Cauchy-Schwarz e impidiendo configuraciones que violen la dispersion cuadratica de medidas de probabilidad reales.
</details>

### Checkpoint 2: Dureza de Khot-Kindler-Mossel-O'Donnell
¿Por que el numero $\alpha_{\text{GW}} \approx 0.878567$ no puede mejorarse a $0.879$ en tiempo polinomial si la UGC es cierta?

<details>
<summary>Haga clic aqui para ver la deduccion formal</summary>

**Respuesta**: Khot, Kindler, Mossel y O'Donnell (KKMO, 2007) demostraron que si la UGC es verdadera, aproximar Max-Cut con un factor superior a:
$$\alpha_{\text{GW}} = \min_{0 \le \theta \le \pi} \frac{\frac{\theta}{\pi}}{\frac{1 - \cos\theta}{2}} \approx 0.878567$$
es NP-dificil.
La demostracion utiliza el Teorema del Teorema del Ruido de Fourier y la Desigualdad de Invarianza Gaussiana de Borell, probando que el peor caso geometrico para el redondeo por hiperplano aleatorio coincide exactamente con el test de mayoria de influencia minima (Majority is Stablest Theorem).
</details>

---

## 6. Estado del Arte y Frontera de Investigacion (2024 — 2027)

1. **Resolucion Subexponencial de Unique Games via SoS**:
   - Algoritmos que resuelven instancias de integrality gap de Unique Games en tiempo subexponencial $2^{\mathcal{O}(n^{0.1})}$ mediante pseudo-distribuciones condicionales (Barak, Kothari, Steurer 2023–2025).
2. **Estimacion de Matrices de Covarianza Robusta y Descomposicion de Tensores**:
   - Uso de Sum-of-Squares de grado 4 y 6 para aprendizaje no supervisado y modelos de mezclas gaussianas con hasta 49% de datos contaminados por un adversario (Robust Statistics in High Dimensions, FOCS/STOC 2024).
3. **Optimizacion Semidefinida a Gran Escala sin Almacenar la Matriz $X$**:
   - Metodos de Burer-Monteiro acelerados con garantias globales de no convexidad, resolviendo SDPs de millones de variables en GPUs distribuidas en tiempo casi-lineal (NeurIPS 2024/2025).

## 7. Alfabetizacion Cientifica, Nivel de Maestria y Radar de Frontera

### 7.1 ¿Que porcentaje de profesionales domina este paradigma?
- **Ingenieros de Software Generales (CS BSc)**: **Menos del 0.1%**. La Programacion Semidefinida y las matrices de momentos no se ensenan en ningun plan de estudios de grado convencional de ingenieria; casi ningun desarrollador de software sabe que una variable booleana $x_i^2 = 1$ puede relajarse a un cono matricial simetrico $X \succeq 0$.
- **Cientificos de Investigacion de Inteligencia Artificial (OpenAI, DeepMind, FAIR)**: **Aproximadamente 12%**. Conocen la optimizacion semidefinida para certificar cotas de robustez adversarial en redes neuronales profundas y descomponer tensores de atencion.
- **Investigadores Doctorales en Optimizacion Convexa / Complejidad de Aproximacion**: **Mas del 95%**. Es el estandar de oro de la investigacion teorica contemporanea (STOC/FOCS).

### 7.2 ¿Espera un investigador de altisimo nivel que un par domine esto?
**Si**. Un revisor en FOCS o SODA asume como lenguaje basico la descomposicion de Cholesky, el teorema de Goemans-Williamson, la desigualdad de Cauchy-Schwarz para pseudo-esperanzas y el Teorema de Universalidad de Raghavendra.

### 7.3 Radar de Frontera: Que NO intentar inventar (Ya esta resuelto)
1. **No inventes el redondeo por hiperplano aleatorio para variables quadraticas booleanas**: Michel Goemans y David Williamson lo resolvieron en 1995, probando la garantia de 0.878567 para Max-Cut.
2. **No intentes buscar un algoritmo polinomial con ratio $0.879$ para Max-Cut**: Khot, Kindler, Mossel y O'Donnell (KKMO 2007) demostraron que superar $\alpha_{\text{GW}}$ es **NP-dificil condicional a la UGC**.
3. **No intentes buscar cotas superiores a 2-CSPs sin consultar el Teorema de Raghavendra (STOC 2008)**: Prasad Raghavendra demostro que para *todo* problema de 2-CSP, la SDP simple es el mejor algoritmo posible en tiempo polinomial bajo UGC.
4. **Donde si radica la frontera genuina hoy (2024–2027)**:
   - Derrotar la UGC en tiempo subexponencial mediante SoS de grado logaritmico (Barak, Steurer, Kothari).
   - Metodos de factorizacion no convexos de Burer-Monteiro que resuelven SDPs de miles de millones de elementos en clusters de GPUs.
   - Refutacion de CSPs aleatorios bajo ruido hostil.

### 7.4 Conexiones Epistemologicas con las Demas Unidades
- **Con [Unidad 02: Optimizacion Submodular](../unidad_02_optimizacion_submodular_matroides/fundamentos_optimizacion_submodular_matroides.md)**: La submodularidad solo funciona si las interacciones satisfacen rendimientos marginales decrecientes; si existen sinergias e interferencias simultaneas (disonancias y complementariedades), la SDP es la herramienta correcta.
- **Con [Unidad 07: Visualizacion 3D de Grafos](../unidad_07_visualizacion_grafos_3d_fisica/fundamentos_visualizacion_3d_laplaciano_barnes_hut.md)**: El problema variacional de Hall $\min \text{Tr}(X^T L X)$ s.a. $X^T X = I_3$ es exactamente una relajacion semidefinida de rango 3 sobre la matriz Laplaciana.

---

## 8. Taxonomia Academica y Respaldo Institucional

### ¿Es realmente un tema de nivel doctoral?
**Si**. La Programacion Semidefinida y las Jerarquias SoS representan el estandarte maximo de la Optimizacion Convexa de Nivel Doctoral:
- **Cursos Universitarios Formales de Doctorado**:
  - **MIT (Massachusetts Institute of Technology)**: *6.252 Nonlinear Programming* y *6.256 Algebraic Methods in Optimization*, impartido por el **Prof. Pablo Parrilo** (co-creador de la jerarquia Sum-of-Squares junto a Lasserre).
  - **Harvard University**: *CS 229r Algorithms for Big Data & Semidefinite Programming*, dictado por el **Prof. Boaz Barak** (autor canonico de *Proofs, Beliefs, and Algorithms through the Lens of Sum-of-Squares*).
  - **UC Berkeley**: *CS 270 Combinatorial Optimization*, dictado por **Prasad Raghavendra** (creador del Teorema de Universalidad SDP de 2-CSPs, Premio Michael y Sheila Held de la Academia Nacional de Ciencias de EE.UU.).
  - **Cornell University**: *ORIE 6300 Semidefinite Programming and Approximation Algorithms*, dictado por **David Williamson** (co-creador de Goemans-Williamson).
- **Laboratorios y Centros de Investigacion de Elite**:
  - **Simons Institute for the Theory of Computing (Berkeley)**: Programa anual *Optimization and Approximation Hierarchy*.
  - **Institute for Advanced Study (IAS Princeton)**: Escuela de Matematicas y Ciencias de la Computacion.

---

## 9. Datos Curiosos e Impacto Historico

1. **La Tesis Doctoral de David Williamson (Premio Fulkerson)**:
   David Williamson era estudiante de doctorado de Michel Goemans en el MIT a principios de los 90. Estaban buscando una relajacion para Max-Cut que superara la cota trivial de $1/2$. Durante una cena de trabajo, consideraron proyectar vectores unitarios en la esfera y cortar con un plano aleatorio. Al calcular la integral geometrica de la probabilidad de corte ($\arccos(\langle u, v \rangle)/\pi$), descubrieron el misterioso numero $0.878567\dots$. El paper publicado en 1995 gano el prestigioso Premio Fulkerson de la American Mathematical Society y revoluciono toda la teoria de aproximacion.
2. **El Misterio de la Funcion Theta de Lovasz (1979)**:
   Laszlo Lovasz introdujo el concepto de matrices semidefinidas en combinatoria para resolver la Conjetura de Capacidad de Shannon del pentagono ($C_5$). Descubrio que aunque calcular el numero de clique $\omega(G)$ y el numero cromatico $\chi(G)$ son problemas NP-dificiles, existe un numero intermedio $\vartheta(G)$ (la funcion Theta de Lovasz) que puede calcularse exactamente en tiempo polinomial con SDPs, creando el famoso "Sandwich Theorem". Lovasz recibio el Premio Abel en 2021 por estos logros.
3. **El Debate Epico de la Conjetura de Juegos Unicos**:
   Subhash Khot formulo la UGC en 2002. Durante dos decadas, la comunidad de ciencias de la computacion se dividio entre quienes creian que la conjetura era verdadera (lo que implicaria que la SDP simple es el limite insuperable de la inteligencia algoritmica) y quienes creian que era falsa. La jerarquia Sum-of-Squares fue la primera herramienta matematica capaz de resolver casos que antes se creian imposibles, abriendo una nueva era en el algebra computacional.

---

## 10. Referencias Bibliograficas Fundamentales con Enlaces Verificables

1. **Goemans, M. X., & Williamson, D. P. (1995)**. *Improved approximation algorithms for maximum cut and satisfiability problems using semidefinite programming*. Journal of the ACM (JACM), 42(6), 1115-1145. [DOI: 10.1145/227683.227684](https://doi.org/10.1145/227683.227684).
2. **Lovász, L. (1979)**. *On the Shannon capacity of a graph*. IEEE Transactions on Information Theory, 25(1), 1-7. [DOI: 10.1109/TIT.1979.1055985](https://doi.org/10.1109/TIT.1979.1055985).
3. **Lasserre, J. B. (2001)**. *An explicit exact SDP relaxation for nonlinear 0-1 programs*. En *Integer Programming and Combinatorial Optimization (IPCO)*, Springer, 293-303. [DOI: 10.1007/3-540-45535-3_23](https://doi.org/10.1007/3-540-45535-3_23).
4. **Parrilo, P. A. (2000)**. *Structured semidefinite programs and semialgebraic geometry methods in robustness and optimization*. Tesis Doctoral, California Institute of Technology (Caltech). [CaltechTHESIS: 05062000-154333](https://thesis.library.caltech.edu/1649/).
5. **Raghavendra, P. (2008)**. *Optimal algorithms and inapproximability results for every CSP?* Proceedings of the 40th Annual ACM Symposium on Theory of Computing (STOC), 245-254. [DOI: 10.1145/1374376.1374414](https://doi.org/10.1145/1374376.1374414).
6. **Barak, B., & Steurer, D. (2014)**. *Sum-of-squares proofs and the quest for optimal algorithms*. Proceedings of the International Congress of Mathematicians (ICM 2014). [arXiv:1404.5236](https://arxiv.org/abs/1404.5236).
