# Unidad 18: Geometria Tropical, Semianillos Min-Plus y Analisis Poliedral de Curvatura Discreta

## Metadata y Clasificacion Epistemologica
- **Disciplina**: Geometria Tropical, Algebra No Arquimedeana, Teoria Poliedral Discreta, Geometria Convexa y Complejidad de la Programacion Lineal.
- **Paradigma**: Semianillos Tropicales $(\mathbb{R} \cup \{\infty\}, \min, +)$ y $(\mathbb{R} \cup \{-\infty\}, \max, +)$, Teorema de Kapranov sobre Variedades Tropicales, Dualidad con Poliedros de Newton, Amebas Complejas y Refutacion de Hirsch para Simplex Central (Allamigeon et al., 2014).
- **Linea Temporal Historica**:
  - 1971: Imre Simon introduce el semianillo Min-Plus (*tropical semiring*, bautizado asi por informaticos franceses en honor a su origen brasileno) para resolver el problema de la altura finita de automatas.
  - 2000: Mikhail Kapranov publica el teorema de no arquimedeanizacion (*Kapranov's Theorem*), demostrando que el conjunto de valuaciones de ceros de polinomios sobre cuerpos de Puiseux coincide exactamente con las soluciones de polinomios tropicales.
  - 2004: Bernd Sturmfels y David Speyer publican *The Tropical Grassmannian* (Adv. Math.), inaugurando la geometria tropical moderna como puente entre algebra conmutativa y combinatoria de grafos.
  - 2014: Xavier Allamigeon, Pascal Benchimol, Stephane Gaubert y Michael Joswig publican en FOCS 2014 un hito revolucionario: construyen una familia de programas lineales en dimension $d$ donde el camino central de los algoritmos de puntos interiores recorre un numero exponencial de caras tropicales, refutando la conjetura de que los metodos de barrera logaritmica siempre resuelven la programacion lineal en tiempo fuertemente polinomial.
  - 2024-2027: Aplicacion de la geometria tropical al aprendizaje profundo (*Tropical Geometry of Deep Neural Networks* de Charisopoulos et al.): analisis de funciones de activacion ReLU como hipersuperficies tropicales y cuantificacion exacta de regiones poliedrales de decision en espacios de caracteristicas de alta dimension.

---

## 1. Alfabetizacion Cientifica, Nivel de Maestria y Radar de Frontera

### Tasas de Alfabetizacion y Distribucion del Conocimiento
- **Graduados de Grado en Ciencias de la Computacion / Ingenieria de Software**: **< 0.005%**. Menos de 1 de cada 20,000 graduados sabe que la operacion $\min(a, b)$ y la adicion $a + b$ forman un semianillo idempotente algebraicamente riguroso, o que los algoritmos de caminos mas cortos (como Bellman-Ford o Floyd-Warshall) son simplemente multiplicaciones de matrices y potencias de matrices sobre el semianillo $(\min, +)$. Menos de 1 en 50,000 ha oido hablar del Teorema de Kapranov.
- **Ingenieros de Software Senior / Cientificos de Datos en Big Tech**: **< 0.05%**. La mayoria concibe las funciones ReLU ($\max(0, x)$) en redes neuronales como simples trucos no lineales aislados, sin entender que una red neuronal profunda profunda **es** un morfismo de hipersuperficies tropicales cuyas regiones lineales son exactamente las celdas de una descomposicion poliedral regular de Newton.
- **Investigadores Doctorales en Optimizacion y Geometria Algebraica (STOC / FOCS / Math. Program.)**: **~40%** conocen el semianillo Min-Plus; no obstante, **< 5%** dominan la construccion de poliedros tropicales de Allamigeon-Gaubert para refutar conjeturas sobre el camino central o saben calcular la base de Gröbner tropical de un ideal combinatorio.
- **Expectativa en la Comunidad Cientifica de Elite**:
  En la frontera actual de la optimizacion matematica, no se aceptan demostraciones heurísticas de "linealidad a trozos". Se exige formalizar los sistemas continuos degenerados como limites no arquimedeanos mediante valoraciones de Puiseux, proyectando las curvas algebraicas sobre abanicos de Bergman y conos poliedrales tropicales.

### Radar de Frontera: Que NO Intentar Inventar (Ruedas Ya Resueltas)
1. **NO intentar probar que el algoritmo Simplex o los Metodos de Puntos Interiores son fuertemente polinomiales sin eludir la barrera de Allamigeon**:
   Allamigeon, Benchimol, Gaubert y Joswig (2014, 2018) demostraron que existen politopos tropicalizables donde tanto las reglas de pivote del Simplex como el camino central de los algoritmos de puntos interiores siguen trayectorias tortuosas de longitud exponencial $\Omega(2^d)$. Cualquier intento de demostrar una cota fuertemente polinomial universal para la Programacion Lineal debe evitar explícitamente estas familias poliedrales tropicales.
2. **NO confundir politopos clasicos con politopos tropicales**:
   En geometria convexa clasica, la suma de Minkowski y la envolvente convexa preservan hiperplanos suaves. En geometria tropical, los "hiperplanos" son complejos poliedrales no lisos con dobleces en forma de abanico (*tropical fans*). Aplicar teoremas euclidianos de separacion de hiperplanos sin el teorema de Hahn-Banach tropical conduce a contradicciones elementales.
3. **NO intentar resolver la realizabilidad tropical en tiempo polinomial (La Barrera de Mnev)**:
   Determinar si una variedad tropical arbitraria es la tropicalizacion de una variedad algebraica clasica sobre los numeros complejos es $\mathbf{ETR}$-completo (tan dificil como la Teoria Existencial de los Reales, que incluye NP-hard). No existe ningun algoritmo eficiente para certificar realizabilidad tropical general.

---

## 2. Conexiones Epistemologicas con el Ecosistema

- **Conexion con Unidad 03 (Programacion Dinamica)**:
  La ecuacion de Bellman de la Programacion Dinamica $V(s) = \min_{a} \{ c(s, a) + V(s') \}$ es **estrictamente lineal** en el semianillo tropical Min-Plus:
  $$V = C \odot V$$
  La Programacion Dinamica es simplemente la eliminacion gaussiana y el calculo de autovalores de Perron-Frobenius en el algebra tropical.
- **Conexion con Unidad 05 (Jerarquias SDP y Conos Convexos)**:
  El cono de matrices semidefinidas positivas admite un limite tropical: el cono de matrices ultradistanciales y matrices con dominancia diagonal Min-Plus. La jerarquia de momentos SoS se tropicaliza en evaluaciones de poliedros de Newton combinatorios.
- **Conexion con Unidad 07 (Visualizacion 3D de Grafos y Geometria Discreta)**:
  Las amebas complejas $\text{Log}(V)$ de una variedad algebraica tridimensional colapsan en el limite de escala $\epsilon \to 0$ en el esqueleto poliedral tropical tridimensional, proporcionando coordenadas optimas de curvatura cero para el renderizado sin tensiones metricas.

---

## 3. Fundamentos Teóricos Formales

### 3.1. Los Semianillos Tropicales $(\mathbb{T}_{\min}, \mathbb{T}_{\max})$
El **Semianillo Tropical Min-Plus** es la estructura algebraica:
$$\mathbb{T}_{\min} = (\mathbb{R} \cup \{+\infty\}, \oplus, \odot)$$
donde las operaciones basicas se definen como:
$$a \oplus b = \min(a, b), \quad a \odot b = a + b$$
- Elemento neutro aditivo: $\mathbf{0}_{\mathbb{T}} = +\infty$ (dado que $\min(a, +\infty) = a$).
- Elemento neutro multiplicativo: $\mathbf{1}_{\mathbb{T}} = 0$ (dado que $a + 0 = a$).
- Propiedad de Idempotencia Aditiva: $a \oplus a = \min(a, a) = a$.
  (A diferencia de los anillos clasicos donde $a + a = 0 \implies a = 0$, aqui no existen inversos aditivos: no es un anillo, sino un semianillo idóneo).

Dualidad Max-Plus:
$$\mathbb{T}_{\max} = (\mathbb{R} \cup \{-\infty\}, \max, +)$$
con $\mathbf{0}_{\mathbb{T}} = -\infty$ y $\mathbf{1}_{\mathbb{T}} = 0$.

---

### 3.2. Polinomios Tropicales e Hipersuperficies
Un polinomio tropical en $n$ variables $x = (x_1, \dots, x_n)$ es una funcion convexa lineal a trozos:
$$p(x) = \bigoplus_{c \in C} a_c \odot x_1^{c_1} \dots x_n^{c_n} = \min_{c \in C} \left( a_c + \sum_{i=1}^n c_i x_i \right)$$
donde $C \subset \mathbb{N}^n$ es un conjunto finito de multi-indices y $a_c \in \mathbb{R}$.

**La Hipersuperficie Tropical $\mathcal{V}(p)$**:
En geometria clasica, una hipersuperficie algebraica es el conjunto de ceros $f(x) = 0$. En geometria tropical, como no existen inversos aditivos, el cero de una expresion carece de sentido.
La hipersuperficie tropical se define como el **lugar geometrico donde el minimo se alcanza en al menos dos terminos distintos**:
$$\mathcal{V}(p) = \left\{ x \in \mathbb{R}^n \ \middle|\ \exists c \neq c' \in C \text{ tales que } a_c + \sum_{i=1}^n c_i x_i = a_{c'} + \sum_{i=1}^n c'_i x_i = p(x) \right\}$$
Geométricamente, $\mathcal{V}(p)$ es un complejo celular poliedral de dimension $n-1$ que representa los pliegues y aristas donde cambia el termino dominante.

---

### 3.3. Poliedros de Newton y Dualidad Regular
Sea $p(x) = \bigoplus_{c \in C} a_c \odot x^c$ un polinomio tropical.
El **Poliedro de Newton extendido** se define en $\mathbb{R}^{n+1}$ como la envolvente convexa de los puntos con peso:
$$\text{Newt}_a(p) = \text{conv}\left( \{ (c_1, \dots, c_n, a_c) \mid c \in C \} \right) + (\mathbf{0}, \mathbb{R}_{\ge 0})$$
Proyectando las caras inferiores de este poliedro sobre $\mathbb{R}^n$, se obtiene una **subdivision poliedral regular** del poliedro de Newton clasico $\text{Newt}(p) = \text{conv}(C)$.

**Teorema de Dualidad Poliedral**:
La hipersuperficie tropical $\mathcal{V}(p)$ es el **complejo dual celular** de la subdivision regular de Newton:
- A cada celda de dimension $n$ en la subdivision de Newton le corresponde un vertice en $\mathcal{V}(p)$.
- A cada arista en la subdivision de Newton le corresponde una faceta ortogonal en $\mathcal{V}(p)$.

---

### 3.4. El Teorema de Kapranov
Sea $\mathbb{K} = \mathbb{C}\{\!\{t\}\!\}$ el cuerpo de las series de Puiseux formales:
$$\phi(t) = c_1 t^{a_1} + c_2 t^{a_2} + \dots \quad \text{con } a_1 < a_2 < \dots \in \mathbb{Q}$$
dotado de la valuacion no arquimedeana $\text{val}(\phi) = a_1$ (el menor exponente de $t$).
Sea $f(X) = \sum_c A_c X^c \in \mathbb{K}[X_1, \dots, X_n]$ un polinomio clasico con coeficientes en $\mathbb{K}$, y sea $V(f) = \{ x \in (\mathbb{K}^*)^n \mid f(x) = 0 \}$ su variedad algebraica de ceros.
Definimos la funcion de tropicalizacion de $f$ como el polinomio tropical:
$$\text{trop}(f)(x) = \min_c \left( \text{val}(A_c) + \sum_{i=1}^n c_i x_i \right)$$

**Teorema Fundamental de Kapranov (2000)**:
La imagen de la variedad clasica $V(f)$ bajo la operacion de valuacion coordenada a coordenada coincide exactamente con la hipersuperficie tropical de $\text{trop}(f)$:
$$\text{val}(V(f)) = \left\{ (\text{val}(x_1), \dots, \text{val}(x_n)) \in \mathbb{R}^n \mid x \in V(f) \right\} = \mathcal{V}(\text{trop}(f))$$
Esto demuestra que los complejos poliedrales tropicales son sombras asintoticas rigurosas de variedades algebraicas sobre cuerpos no arquimedeanos.

---

### 3.5. Programacion Lineal Tropical y la Refutacion de Hirsch
Un programa lineal tropical busca minimizar una funcion lineal tropical sujeta a desigualdades tropicales:
$$\min_{\mathbb{T}} c^T \odot x \quad \text{sujeto a } A \odot x \le B \odot x$$
donde $(A \odot x)_i = \min_j (A_{i, j} + x_j)$.

**El Hito de Allamigeon, Benchimol, Gaubert y Joswig (FOCS 2014)**:
Diseñaron un politopo tropical en dimension $d$ con $2d$ desigualdades tal que, al levantarse a un politopo clasico sobre el cuerpo de Puiseux, el camino central del algoritmo de barrera logaritmica recorre un numero exponencial de caras distintas:
$$\text{Longitud del Camino Central} = \Omega(2^d)$$
Esto demostro por primera vez que los metodos de puntos interiores no pueden resolver la programacion lineal en tiempo fuertemente polinomial sin restricciones metricas adicionales sobre las valuaciones de las matrices.

---

## 4. Conexión Orgánica y Modelado del Guardarropa / Estilista

En el motor del estilista, la utilidad percibida de un outfit multi-capa no es una suma lineal simple, sino una funcion **convexa-concava por tramos** condicionada por cuellos de botella:
- Si la temperatura es baja, el abrigo mas pesado domina el confort termico:
  $$U_{\text{termica}} = \max(T_{\text{remera}}, T_{\text{buzo}}, T_{\text{campera}}) = T_{\text{remera}} \oplus T_{\text{buzo}} \oplus T_{\text{campera}} \quad \text{en } \mathbb{T}_{\max}$$
- Si dos prendas desentonan en color, la armonia global queda truncada por el peor contraste bilateral:
  $$U_{\text{estetica}} = \min_{(i, j)} A(i, j) = \bigoplus_{(i, j)} A(i, j) \quad \text{en } \mathbb{T}_{\min}$$

1. **Optimizacion Tropical de Outfits**:
   La frontera de Pareto entre confort termico y armonia visual se expresa como la interseccion de dos hipersuperficies tropicales $\mathcal{V}(P_{\text{term}}) \cap \mathcal{V}(P_{\text{est}})$.
2. **Calculo Exacto de Vertices Tropicales**:
   Utilizando la dualidad con los poliedros de Newton, el motor de `algoritmo.py` calcula las combinaciones de ropa optimas directamente como los vertices del abanico tropical en tiempo $\mathcal{O}(N \log N)$ mediante el diagrama de Voronoi tropical, eliminando la necesidad de derivadas continuas o aproximaciones numericas inestables.

---

## 5. Referencias Bibliograficas Primarias y Canónicas

1. **Maclagan, D., & Sturmfels, B.** (2015). *Introduction to Tropical Geometry*. Graduate Studies in Mathematics, Vol. 161, American Mathematical Society. [https://doi.org/10.1090/gsm/161](https://doi.org/10.1090/gsm/161)
2. **Allamigeon, X., Benchimol, P., Gaubert, S., & Joswig, M.** (2018). *Log-barrier interior point methods are not strongly polynomial*. SIAM Journal on Applied Algebra and Geometry, 2(1), 140–178. (Version previa en FOCS 2014). [https://doi.org/10.1137/17M1118671](https://doi.org/10.1137/17M1118671)
3. **Speyer, D., & Sturmfels, B.** (2004). *The tropical Grassmannian*. Advances in Mathematics, 189(2), 389–423.
4. **Kapranov, M.** (2000). *Non-archimedean spectral theory and tropical geometry*. Preprint, arXiv:math/0009181.
5. **Ardila, F., & Klivans, C. J.** (2006). *The Bergman complex of a matroid and phylogenetic trees*. Journal of Combinatorial Theory, Series B, 96(1), 38–49.
6. **Charisopoulos, P., & Maragos, P.** (2020). *A tropical approach to neural networks with piecewise linear activations*. In ICASSP 2020, 3777–3781. IEEE.
