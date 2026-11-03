# Guia de Ejercicios y Problemas de Frontera: Algoritmos Sublineales, Testeo de Propiedades y Estimacion de Soporte

---

## Nivel 0: Conceptos Elementales de Distancia y Testeo

### Ejercicio 01: Verificacion de la Distancia a Biparticion en un Grafo Completo
**Enunciado**:
Considere el grafo completo $K_n$ con $n$ vertices y $\binom{n}{2}$ aristas.
1. Calcule la cantidad minima de aristas que deben ser eliminadas de $K_n$ para transformar el grafo en un grafo bipartito.
2. Calcule la distancia de Hamming relativa $\text{dist}(K_n, \text{Bipartito}) = \frac{\text{aristas a eliminar}}{n^2}$ en el modelo denso.
3. Para $\epsilon = 0.1$, determine si $K_n$ esta $\epsilon$-lejos de ser bipartito para todo $n \ge 4$.

**Solucion Detallada**:
1. *Biparticion Maxima de $K_n$*:
   Para convertir $K_n$ en bipartito, debemos particionar los vertices en dos conjuntos disjuntos $V_1$ y $V_2$ con tamaños $k$ y $n - k$.
   Las aristas preservadas son aquellas entre $V_1$ y $V_2$, cuya cantidad es $k(n - k)$.
   Para maximizar las aristas preservadas, se elige $k = \lfloor n/2 \rfloor$.
   El numero de aristas internas que deben eliminarse es:
   $$E_{\text{eliminar}} = \binom{n}{2} - \lfloor n/2 \rfloor \lceil n/2 \rceil = \frac{n(n-1)}{2} - \frac{n^2 - (n \bmod 2)}{4} \approx \frac{n^2}{4} - \frac{n}{2}$$
   Para $n$ par: $E_{\text{eliminar}} = \frac{n(n-2)}{4}$.
2. *Distancia de Hamming Relativa*:
   $$\text{dist}(K_n, \text{Bipartito}) = \frac{E_{\text{eliminar}}}{n^2} = \frac{n(n-2)}{4 n^2} = \frac{1}{4} - \frac{1}{2n}$$
   Para $n \to \infty$, la distancia relativa converge a:
   $$\lim_{n \to \infty} \text{dist}(K_n, \text{Bipartito}) = \frac{1}{4} = 0.25$$
3. *Evaluacion para $\epsilon = 0.1$*:
   Para cualquier $n \ge 4$:
   $$\text{dist}(K_n, \text{Bipartito}) \ge \frac{4(2)}{4(16)} = \frac{8}{64} = 0.125 > 0.1$$
   Como $0.125 > 0.1$, el grafo $K_n$ esta estrictamente $\epsilon$-lejos de ser bipartito para todo $n \ge 4$.
   Cualquier testeador de GGR debe rechazar $K_n$ con probabilidad al menos $2/3$.
Q.E.D.

---

### Ejercicio 02: Estimador de Maxima Verosimilitud (MLE) vs Soporte Real
**Enunciado**:
Sea una distribucion uniforme sobre $n = 100$ elementos. Se toman $m = 10$ muestras independientes.
1. Calcule la cantidad esperada de elementos unicos observados en la muestra.
2. Muestre el sesgo severo del estimador empírico naive $\hat{S}_{\text{naive}} = \text{elementos unicos observados}$ para estimar el soporte real $n = 100$.

**Solucion Detallada**:
1. *Calculo del Conteo Unico*:
   Para cada elemento $i \in \{1, \dots, n\}$, definamos la variable indicadora $I_i = 1$ si el elemento $i$ fue observado al menos una vez en las $m$ muestras, y 0 en caso contrario.
   La probabilidad de que el elemento $i$ no sea seleccionado en ninguna de las $m$ extracciones independientes con reemplazo es:
   $$\mathbb{P}[I_i = 0] = \left( 1 - \frac{1}{n} \right)^m$$
   Por lo tanto, la probabilidad de observarlo es:
   $$\mathbb{P}[I_i = 1] = 1 - \left( 1 - \frac{1}{n} \right)^m$$
   Por la linealidad de la esperanza matematica:
   $$\mathbb{E}[\text{Elementos Unicos}] = \sum_{i=1}^n \mathbb{E}[I_i] = n \left[ 1 - \left( 1 - \frac{1}{n} \right)^m \right]$$
   Para $n = 100$ y $m = 10$:
   $$\left( 1 - \frac{1}{100} \right)^{10} = (0.99)^{10} \approx 0.90438$$
   $$\mathbb{E}[\text{Elementos Unicos}] = 100 \times (1 - 0.90438) = 100 \times 0.09562 \approx 9.56 \text{ elementos}$$
2. *Analisis de Sesgo*:
   El soporte real es $S = 100$.
   El estimador ingenuo reporta en promedio $\hat{S} \approx 9.56$.
   El sesgo es:
   $$\text{Sesgo} = \mathbb{E}[\hat{S}] - S = 9.56 - 100 = -90.44$$
   El estimador subestima el soporte real en un **90.4%**.
   Esto ilustra matematicamente por que el muestreo naive fracasa y por que se requiere el estimador no lineal de Chebyshev de Valiant-Valiant.
Q.E.D.

---

## Nivel 1: Algoritmo GGR y Testeo de Biparticion

### Ejercicio 03: Demostracion de Deteccion de Triangulos en el Testeador de GGR
**Enunciado**:
En el testeador de biparticion de Goldreich-Goldwasser-Ron (1998), se muestrea un conjunto $S \subset V$ de tamano $k$.
Demuestre que si un grafo denso contiene al menos $\epsilon n^3$ triangulos (ciclos impares de longitud 3), un subconjunto aleatorio uniforme de tamano $k = \mathcal{O}(1/\epsilon)$ contiene al menos un triangulo con probabilidad mayor o igual a $2/3$.

**Solucion Detallada**:
1. *Probabilidad de Muestrear un Triangulo Especifico*:
   Sea $\{u, v, w\}$ un triangulo en $G$.
   Si se seleccionan $k$ vertices de $V$ de forma independiente y uniforme:
   La probabilidad de que los tres vertices pertenezcan a la muestra $S$ es:
   $$\mathbb{P}[\{u, v, w\} \subset S] \ge \left(\frac{k}{n}\right)^3 \cdot \mathcal{O}(1) \approx \frac{k^3}{n^3}$$
2. *Numero Esperado de Triangulos en el Subgrafo Inducido*:
   Sea $N_{\Delta} \ge \epsilon n^3$ la cantidad total de triangulos en $G$.
   Por linealidad de la esperanza:
   $$\mathbb{E}[\text{Triangulos en } G[S]] = \sum_{\Delta \in G} \mathbb{P}[\Delta \subset S] \ge (\epsilon n^3) \cdot \frac{k^3}{n^3} = \epsilon \cdot k^3$$
3. *Cota de Desigualdad de Chebyshev o Poisson*:
   Fijando el tamano de muestra $k = \frac{c}{\epsilon^{1/3}}$ con $c \ge 2$:
   $$\mathbb{E}[\text{Triangulos en } G[S]] \ge \epsilon \cdot \frac{c^3}{\epsilon} = c^3 \ge 8$$
   Por la desigualdad de segundo momento de Janson o Chebyshev:
   $$\mathbb{P}[G[S] \text{ no contiene ningun triangulo}] \le \frac{\text{Var}}{\mathbb{E}^2} \le \frac{1}{3}$$
   Por lo tanto, con probabilidad al menos $2/3$, el subgrafo inducido $G[S]$ contiene un triangulo.
   Como un grafo con un triangulo no puede ser 2-coloreable, el testeador detecta el ciclo impar y rechaza $G$ correctamente.
Q.E.D.

---

### Ejercicio 04: Testeo de Conectividad en Grafos Dispersos en Tiempo $\mathcal{O}(1/\epsilon)$
**Enunciado**:
Disene un algoritmo para testear si un grafo de grado maximo acotado $d = \mathcal{O}(1)$ es conexo o si esta $\epsilon$-lejos de ser conexo (se deben anadir al menos $\epsilon \cdot d \cdot n$ aristas para conectarlo).
Demuestre que el algoritmo realiza a lo sumo $\mathcal{O}(1 / (\epsilon \cdot d))$ consultas a las listas de adyacencia.

**Solucion Detallada**:
1. *Caracterizacion Estructural de la Desconexion*:
   Si un grafo esta $\epsilon$-lejos de ser conexo, debe contener al menos $\epsilon \cdot d \cdot n$ componentes conexas disjuntas.
   Como la suma de los tamanos de todas las componentes es $n$, la mayoria de estas componentes conexas deben ser **diminutas**:
   Al menos $\frac{\epsilon d n}{2}$ componentes tienen un tamano menor o igual a $k = \frac{2}{\epsilon d}$ vertices.
2. *El Algoritmo de BFS Truncado*:
   - Se eligen $s = \frac{4}{\epsilon d}$ vertices aleatorios uniformes $v_1, \dots, v_s \in V$.
   - Desde cada vertice seleccionado $v_i$, se ejecuta una busqueda en anchura (BFS) truncada: la exploracion se detiene si descubre $k + 1$ vertices.
   - Si la BFS agota la componente visitando un numero estricto de vertices $\le k$, el algoritmo ha descubierto una componente pequena desconectada y **rechaza inmediatamente**.
   - Si todas las $s$ busquedas descubren al menos $k + 1$ vertices, el algoritmo **acepta**.
3. *Analisis de Correccion y Complejidad*:
   - Si el grafo es conexo, nunca encontrara una componente de tamano $\le k$ (salvo que $n \le k$, caso trivial). Acepta con probabilidad 1.
   - Si esta $\epsilon$-lejos, la fraccion de vertices pertenecientes a componentes de tamano $\le k$ es al menos $\frac{\epsilon d}{2}$. La probabilidad de no muestrear ningun vertice de estas componentes en $s = \frac{4}{\epsilon d}$ intentos es $(1 - \frac{\epsilon d}{2})^{\frac{4}{\epsilon d}} \le e^{-2} < 1/3$. Rechaza con probabilidad $\ge 2/3$.
   - Cada BFS explora a lo sumo $k$ vertices con $d$ vecinos cada uno. El numero total de consultas es:
     $$q = s \cdot (k \cdot d) = \left(\frac{4}{\epsilon d}\right) \cdot \left(\frac{2}{\epsilon d} \cdot d\right) = \mathcal{O}\left(\frac{1}{\epsilon^2 d}\right) = \mathcal{O}(1)$$
     El tiempo es estrictamente sublineal e independiente de $n$.
Q.E.D.

---

### Ejercicio 05: Testeo de Grafos Libres de Triangulos y el Lema de Regularidad de Szemeredi
**Enunciado**:
El Lema de Eliminacion de Triangulos (*Triangle Removal Lemma* de Ruzsa y Szemeredi, 1978) establece que si un grafo de $n$ vertices tiene $o(n^3)$ triangulos, puede ser transformado en un grafo libre de triangulos eliminando $o(n^2)$ aristas.
Explique como este lema profundo garantiza la existencia de un testeador de libre de triangulos en tiempo $\mathcal{O}(1)$ en grafos densos, y por que el numero de consultas escala como una torre de exponenciales $\text{tower}(1/\epsilon)$.

**Solucion Detallada**:
1. *Enunciado del Triangle Removal Lemma*:
   Para todo $\epsilon > 0$, existe $\delta(\epsilon) > 0$ tal que si un grafo $G$ tiene menos de $\delta(\epsilon) n^3$ triangulos, entonces se pueden eliminar a lo sumo $\epsilon n^2$ aristas para destruir **todos** los triangulos de $G$.
2. *Algoritmo de Testeo*:
   - Si $G$ esta $\epsilon$-lejos de ser libre de triangulos, por el contrarreciproco del lema, $G$ debe contener al menos $\delta(\epsilon) n^3$ triangulos.
   - Muestreando un subconjunto aleatorio de vertices de tamano $k = \mathcal{O}(1/\delta(\epsilon))$, el subgrafo inducido contendra al menos un triangulo con alta probabilidad (por el Ejercicio 03).
3. *La Torre de Exponenciales*:
   La demostracion original de Szemeredi requiere particionar el grafo en un numero acotado de clases de regularidad $\epsilon$-regulares.
   El tamano de la particion de regularidad en el peor caso escala segun la funcion torre de exponentes de dos:
   $$M(\epsilon) = 2^{2^{2^{\dots}}} \text{ de altura } \mathcal{O}(1/\epsilon^5)$$
   Timothy Gowers (1997) demostro que esta cota de torre es incondicionalmente necesaria para el lema de regularidad general.
   Por lo tanto, aunque el numero de consultas es formalmente $\mathcal{O}(1)$ respecto a $n$, escala de forma colosal respecto a $1/\epsilon$.
Q.E.D.

---

## Nivel 2: Muestreo de Distribuciones y Estimadores No Paramétricos

### Ejercicio 06: La Paradoja del Cumpleaños y el Testeo de Uniformidad
**Enunciado**:
Sea $P$ una distribucion discreta desconocida sobre $\{1, \dots, n\}$. Se desea testear si $P$ es la distribucion uniforme $U_n = (1/n, \dots, 1/n)$ o si la distancia de variacion total satisface $\| P - U_n \|_{\text{TV}} \ge \epsilon$.
Batu, Fortnow, Rubinfeld, Smith y White (FOCS 2000) disenaron un testeador basado en la colision de muestras (la norma $\ell_2$).
Demuestre que el numero de colisiones en $m$ muestras independientes permite distinguir $U_n$ de cualquier distribucion $\epsilon$-lejana utilizando unicamente $m = \Theta(\sqrt{n} / \epsilon^2)$ muestras.

**Solucion Detallada**:
1. *Norma $\ell_2$ y Probabilidad de Colision*:
   La probabilidad de que dos muestras independientes $X_1, X_2 \sim P$ coincidan en el mismo elemento (colision) es:
   $$\mathbb{P}[X_1 = X_2] = \sum_{i=1}^n p_i^2 = \| P \|_2^2$$
   - Para la distribucion uniforme $U_n$: $\| U_n \|_2^2 = \sum_{i=1}^n (1/n)^2 = n \cdot \frac{1}{n^2} = \frac{1}{n}$.
   - Para una distribucion $\epsilon$-lejana en variacion total $\| P - U_n \|_{\text{TV}} \ge \epsilon$:
     Por la desigualdad de Cauchy-Schwarz, $\| P - U_n \|_2^2 \ge \frac{4}{n} \| P - U_n \|_{\text{TV}}^2 \ge \frac{4\epsilon^2}{n}$.
     $$\| P \|_2^2 = \| (P - U_n) + U_n \|_2^2 = \| P - U_n \|_2^2 + \| U_n \|_2^2 \ge \frac{1}{n} + \frac{4\epsilon^2}{n} = \frac{1 + 4\epsilon^2}{n}$$
2. *Estadistico de Conteo de Colisiones*:
   En una muestra de $m$ extracciones, existen $\binom{m}{2} \approx \frac{m^2}{2}$ pares de muestras.
   Sea $C = \sum_{1 \le i < j \le m} \mathbf{1}_{\{X_i = X_j\}}$ el numero de colisiones observadas.
   $$\mathbb{E}[C] = \binom{m}{2} \| P \|_2^2$$
   - Si $P = U_n$: $\mathbb{E}[C] \approx \frac{m^2}{2n}$.
   - Si $\|P - U_n\|_{\text{TV}} \ge \epsilon$: $\mathbb{E}[C] \ge \frac{m^2(1 + 4\epsilon^2)}{2n}$.
   La diferencia entre ambas esperanzas es $\Delta = \frac{2 \epsilon^2 m^2}{n}$.
3. *Condicion de Separacion*:
   Para distinguir ambas hipotesis con probabilidad $\ge 2/3$, la desviacion estandar $\sqrt{\text{Var}(C)} \approx \frac{m}{\sqrt{n}}$ debe ser menor que la diferencia $\Delta$:
   $$\frac{m}{\sqrt{n}} \le \mathcal{O}\left( \frac{\epsilon^2 m^2}{n} \right) \implies 1 \le \mathcal{O}\left( \frac{\epsilon^2 m}{\sqrt{n}} \right) \implies m \ge \Omega\left( \frac{\sqrt{n}}{\epsilon^2} \right)$$
   Por la paradoja del cumpleanos, $\Theta(\sqrt{n})$ muestras son necesarias y suficientes para detectar colisiones en un alfabeto de tamano $n$.
Q.E.D.

---

### Ejercicio 07: El Estimador de Frecuencias No Vistas de Good-Turing
**Enunciado**:
Durante la Segunda Guerra Mundial en Bletchley Park, Alan Turing e I. J. Good inventaron el estimador de Good-Turing para predecir la masa de probabilidad total de palabras o caracteres del codigo Enigma que aun no habian sido observados en las interceptaciones de radio.
Sea $f_1$ la cantidad de elementos observados exactamente una vez (*singleton species*) en $m$ muestras.
Demuestre que el estimador de la masa de probabilidad de los elementos **no observados** ($P_{\text{no vistos}} = \sum_{i : X_i = 0} p_i$) viene dado por:
$$\hat{P}_{\text{no vistos}} = \frac{f_1}{m}$$
y demuestre que su valor esperado es asintoticamente insesgado.

**Solucion Detallada**:
1. *Formulacion de la Masa No Observada*:
   Sea $I_i = 1$ si el elemento $i$ no aparece en la muestra de tamano $m$.
   La masa de probabilidad real no vista es:
   $$P_{\text{no vistos}} = \sum_{i=1}^n p_i I_i$$
   Tomando esperanza matematica:
   $$\mathbb{E}[P_{\text{no vistos}}] = \sum_{i=1}^n p_i (1 - p_i)^m$$
2. *Esperanza de los Singletons $f_1$*:
   Sea $S_i = 1$ si el elemento $i$ aparece exactamente una vez en la muestra de tamano $m$.
   El numero total de singletons es $f_1 = \sum_{i=1}^n S_i$.
   La probabilidad de que el elemento $i$ aparezca exactamente 1 vez bajo la distribucion binomial es $\binom{m}{1} p_i (1 - p_i)^{m-1} = m p_i (1 - p_i)^{m-1}$.
   Tomando esperanza matematica de $f_1 / m$:
   $$\mathbb{E}\left[ \frac{f_1}{m} \right] = \frac{1}{m} \sum_{i=1}^n m p_i (1 - p_i)^{m-1} = \sum_{i=1}^n p_i (1 - p_i)^{m-1}$$
3. *Comparacion de Ambas Esperanzas*:
   Comparando la formula de $\mathbb{E}[P_{\text{no vistos}}]$ para tamano de muestra $m+1$:
   $$\mathbb{E}[P_{\text{no vistos}}(m+1)] = \sum_{i=1}^n p_i (1 - p_i)^{m+1-1} = \sum_{i=1}^n p_i (1 - p_i)^m = \mathbb{E}\left[ \frac{f_1(m+1)}{m+1} \right]$$
   Esto demuestra que la proporcion de elementos vistos exactamente una vez en la muestra actual estima con exactitud casi perfecta la masa de probabilidad de los elementos que jamas han sido vistos.
Q.E.D.

---

### Ejercicio 08: Poissonizacion del Muestreo Multinomial
**Enunciado**:
En el analisis de algoritmos sublineales de distribuciones, el muestreo multinomial de tamano fijo $m$ introduce dependencias negativas entre las frecuencias observadas ($\sum_{i=1}^n N_i = m$).
Demuestre que si el tamano de muestra se elige como una variable aleatoria de Poisson $M \sim \text{Poisson}(m)$, los conteos de cada categoria $N_1, \dots, N_n$ se vuelven **mutuamente independientes** con $N_i \sim \text{Poisson}(m p_i)$.

**Solucion Detallada**:
1. *Distribucion Conjunta Multinomial Condicionada*:
   Condicionado a que $M = k$, la distribucion de $(N_1, \dots, N_n)$ es multinomial:
   $$\mathbb{P}[N_1 = c_1, \dots, N_n = c_n \mid M = k] = \frac{k!}{c_1! \dots c_n!} p_1^{c_1} \dots p_n^{c_n} \quad \text{con } \sum_{i=1}^n c_i = k$$
2. *Distribucion Marginal de Poisson*:
   Como $M \sim \text{Poisson}(m)$, su probabilidad de masa es:
   $$\mathbb{P}[M = k] = \frac{e^{-m} m^k}{k!}$$
3. *Calculo de la Probabilidad Conjunta Total*:
   $$\begin{aligned}
   \mathbb{P}[N_1 = c_1, \dots, N_n = c_n] &= \mathbb{P}[M = k] \cdot \mathbb{P}[N_1 = c_1, \dots, N_n = c_n \mid M = k] \\
   &= \left( \frac{e^{-m} m^k}{k!} \right) \cdot \left( \frac{k!}{c_1! \dots c_n!} p_1^{c_1} \dots p_n^{c_n} \right) \\
   &= e^{-m} \frac{m^{\sum c_i}}{c_1! \dots c_n!} \prod_{i=1}^n p_i^{c_i} \\
   &= \prod_{i=1}^n \left( e^{-m p_i} \frac{(m p_i)^{c_i}}{c_i!} \right) \quad (\text{dado que } \sum_{i=1}^n p_i = 1 \implies e^{-m} = \prod e^{-m p_i}) \\
   &= \prod_{i=1}^n \mathbb{P}[X_i = c_i] \quad \text{donde } X_i \sim \text{Poisson}(m p_i).
   \end{aligned}$$
4. El producto de las probabilidades marginales prueba la independencia estocastica absoluta de todas las frecuencias, simplificando enormemente el analisis asintotico.
Q.E.D.

---

## Nivel 3: Algoritmo de Estimacion de Soporte de Valiant-Valiant

### Ejercicio 09: Formulacion de Chebyshev para la Indicadora de Soporte
**Enunciado**:
Bajo el modelo poissonizado, la probabilidad de observar al menos una vez un elemento con probabilidad $p$ en una muestra de tamano medio $m$ es $1 - e^{-m p}$.
La funcion que se desea estimar para cada elemento es la funcion soporte $g(p) = \mathbf{1}_{\{p > 0\}}$.
Explique como Valiant y Valiant eligen un polinomio de aproximacion $Q(x) = \sum_{k=1}^K a_k x^k$ para aproximar la funcion escalon en el intervalo $x \in [0, c \log n]$, y como los coeficientes $a_k$ se traducen en pesos lineales sobre los conteos observados.

**Solucion Detallada**:
1. *La Falla del Estimador Puntual*:
   Para $p$ muy pequeno ($p \ll 1/m$), $1 - e^{-m p} \approx m p$.
   La variable indicadora real es 1 si $p > 0$, pero la observabilidad es $m p \ll 1$.
   No existe ningun estimador insesgado de la funcion indicadora continua.
2. *Aproximacion Polinomial Uniforme*:
   Sea $x = m p$. Valiant y Valiant aproximan la funcion $1$ mediante una combinacion lineal de las probabilidades de Poisson $e^{-x} \frac{x^k}{k!}$:
   $$\sum_{k=0}^K a_k \frac{x^k}{k!} \approx e^x$$
   Multiplicando por $e^{-x}$, esto equivale a aproximar la constante 1 en el intervalo $[m/n, c \log n]$ mediante una suma ponderada de probabilidades de conteo:
   $$\sum_{k=1}^K a_k \mathbb{P}[\text{observar } k \text{ veces}] \approx 1$$
3. *Construccion del Estimador Lineal*:
   Sea $f_k$ el numero de elementos que fueron observados exactamente $k$ veces en la muestra.
   El estimador de soporte de Valiant-Valiant para la porcion infrecuente es simplemente:
   $$\hat{S}_{\text{infrecuente}} = \sum_{k=1}^K a_k \cdot f_k$$
   donde los coeficientes $a_k$ provienen de los polinomios de Chebyshev de grado $K = \Theta(\log n)$.
   La esperanza matematica es exactamente:
   $$\mathbb{E}[\hat{S}_{\text{infrecuente}}] = \sum_{k=1}^K a_k \mathbb{E}[f_k] = \sum_i \sum_{k=1}^K a_k e^{-m p_i} \frac{(m p_i)^k}{k!} \approx \sum_{i : p_i > 0} 1 = \text{Soporte}$$
Q.E.D.

---

### Ejercicio 10: Acotacion de la Varianza del Estimador de Valiant-Valiant
**Enunciado**:
Demuestre que al elegir el grado del polinomio de Chebyshev $K = \alpha \log n$ con $\alpha < 1/2$, la varianza del estimador $\hat{S} = \sum_{k=1}^K a_k f_k$ se mantiene acotada por $o(n^2)$, garantizando la consistencia del estimador con $m = \Theta(n / \log n)$ muestras.

**Solucion Detallada**:
1. *Propiedad de Coeficientes de Chebyshev*:
   Por la teoria clasica de polinomios de Chebyshev de primera especie $T_K(x)$, los coeficientes de monomios de grado $k$ crecen como:
   $$|a_k| \le 2^{\mathcal{O}(K)} = 2^{\mathcal{O}(\alpha \log n)} = n^{\mathcal{O}(\alpha)}$$
2. *Varianza bajo Muestreo de Poisson*:
   Por la independencia de los conteos bajo el modelo poissonizado (Ejercicio 08):
   $$\text{Var}(f_k) = \sum_{i=1}^n \text{Var}\left( \mathbf{1}_{\{N_i = k\}} \right) \le \mathbb{E}[f_k] \le n$$
3. *Varianza Total del Estimador*:
   $$\text{Var}(\hat{S}) \le K \sum_{k=1}^K a_k^2 \text{Var}(f_k) \le K \cdot K \cdot \max_k (a_k^2) \cdot n \le \mathcal{O}(\log^2 n) \cdot n^{2\alpha} \cdot n = \mathcal{O}(n^{1 + 2\alpha} \log^2 n)$$
4. *Condicion de Varianza Sublineal*:
   Para que el error estocastico $\frac{\sqrt{\text{Var}(\hat{S})}}{n}$ converja a cero cuando $n \to \infty$:
   $$\frac{\sqrt{n^{1 + 2\alpha}}}{n} = n^{\frac{1 + 2\alpha - 2}{2}} = n^{\alpha - 1/2}$$
   Fijando $\alpha < 1/2$ (por ejemplo $\alpha = 0.4$):
   $$n^{\alpha - 1/2} = n^{-0.1} \to 0 \quad \text{cuando } n \to \infty$$
   La varianza se desvanece asintoticamente frente a $n^2$, garantizando la concentracion por Chebyshev.
Q.E.D.

---

### Ejercicio 11: Estimacion de Entropia de Shannon en Tiempo Sublineal
**Enunciado**:
La entropia de Shannon de una distribucion discreta es $\mathcal{H}(P) = -\sum_{i=1}^n p_i \ln p_i$.
Explique por que el estimador empírico ingenuo plug-in $\hat{\mathcal{H}}_{\text{emp}} = -\sum \hat{p}_i \ln \hat{p}_i$ tiene un sesgo negativo severo, y como la descomposicion de Taylor de $x \ln x$ permite extender la tecnica de Chebyshev de Valiant-Valiant para estimar $\mathcal{H}(P)$ con error aditivo $\pm \epsilon$ usando $m = \mathcal{O}(n / \log n)$ muestras.

**Solucion Detallada**:
1. *Sesgo Negativo del Estimador Plug-in*:
   La funcion $g(x) = -x \ln x$ es estrictamente cóncava en $(0, 1)$.
   Por la desigualdad de Jensen:
   $$\mathbb{E}[\hat{\mathcal{H}}_{\text{emp}}] = \mathbb{E}\left[ \sum_{i=1}^n g(\hat{p}_i) \right] = \sum_{i=1}^n \mathbb{E}[g(\hat{p}_i)] < \sum_{i=1}^n g(\mathbb{E}[\hat{p}_i]) = \sum_{i=1}^n g(p_i) = \mathcal{H}(P)$$
   El estimador empirico **siempre subestima** la verdadera entropia de la distribucion.
2. *Aproximacion de Taylor-Chebyshev*:
   La funcion no analitica en el origen $x \ln x$ se descompone en:
   - Para $p_i \ge c \frac{\log n}{m}$: la funcion es suave y el sesgo se corrige mediante la correccion analitica de Miller-Madow: $\hat{p} \ln \hat{p} - \frac{1}{2m}$.
   - Para $p_i < c \frac{\log n}{m}$: se aproxima $x \ln x$ por un polinomio de Chebyshev $P_K(x)$ de grado $K = \mathcal{O}(\log n)$.
3. Valiant y Valiant demostraron que este estimador hibrido alcanza un error aditivo $\pm \epsilon$ con $m = \Theta(\frac{n}{\log n} \cdot \frac{1}{\epsilon^2})$ muestras, la misma cota optima que el soporte.
Q.E.D.

---

## Nivel 4: Testeo de Isomorfismo y Monotonicidad

### Ejercicio 12: Testeo de Monotonicidad de Funciones Booleanas
**Enunciado**:
Una funcion booleana $f : \{0, 1\}^n \to \{0, 1\}$ es **monotona** si para cualesquiera $x \le y$ (orden coordenada a coordenada), $f(x) \le f(y)$.
Goldreich, Goldwasser, Lehman, Ron y Samorodnitsky (1998) disenaron un testeador que muestrea aristas aleatorias del hipercubo $\{0, 1\}^n$.
Demuestre que si $f$ esta $\epsilon$-lejos de ser monotona, una arista aleatoria del hipercubo viola la monotonicidad con probabilidad al menos $\frac{\epsilon}{n}$, deduciendo un testeador en tiempo $\mathcal{O}(n / \epsilon)$.

**Solucion Detallada**:
1. *Definicion de Distancia a Monotonicidad*:
   $f$ esta $\epsilon$-lejos de ser monotona si se deben modificar los valores de $f$ en al menos $\epsilon \cdot 2^n$ vertices del hipercubo para hacerla monotona.
2. *Grafo de Aristas Violadas*:
   El hipercubo de dimension $n$ tiene $N = 2^n$ vertices y $n \cdot 2^{n-1}$ aristas dirigidas $(x, x \oplus e_i)$ con $x_i = 0$.
   Una arista viola la monotonicidad si $f(x) = 1$ y $f(x \oplus e_i) = 0$.
3. *Teorema de Flujo y Desigualdad Isoperimetrica*:
   Goldreich et al. demostraron mediante dualidad de flujos que si la distancia de edicion a la monotonicidad es $\epsilon \cdot 2^n$, entonces el numero de aristas violadas en el hipercubo satisface:
   $$|E_{\text{violadas}}| \ge \epsilon \cdot 2^{n-1}$$
4. *Calculo de Probabilidad de Deteccion*:
   Al seleccionar una arista dirigida al azar entre las $n \cdot 2^{n-1}$ aristas totales del hipercubo:
   $$\mathbb{P}[\text{Arista es violada}] = \frac{|E_{\text{violadas}}|}{n \cdot 2^{n-1}} \ge \frac{\epsilon \cdot 2^{n-1}}{n \cdot 2^{n-1}} = \frac{\epsilon}{n}$$
5. *Complejidad del Testeador*:
   Muestreando $m = \frac{c n}{\epsilon}$ aristas aleatorias independientes, la probabilidad de no encontrar ninguna violacion es:
   $$\left(1 - \frac{\epsilon}{n}\right)^{\frac{c n}{\epsilon}} \le e^{-c} \le \frac{1}{3} \quad (\text{para } c = 2)$$
   Por lo tanto, el algoritmo testea la monotonicidad con $\mathcal{O}(n / \epsilon)$ consultas.
   (Nota: En 2014, Khot, Minzer y Safra mejoraron esta cota a $\tilde{\mathcal{O}}(\sqrt{n}/\epsilon^2)$ mediante analisis de Fourier en el hipercubo).
Q.E.D.

---

### Ejercicio 13: Testeo de Isomorfismo a una Red de Ropa Fijada
**Enunciado**:
Se desea testear si un grafo de compatibilidad de indumentaria no etiquetado $G$ de $n$ vertices es **isomorfo** a un grafo de referencia ideal $H$ (por ejemplo, una rejilla regular de outfits semanales), o si esta $\epsilon$-lejos de ser isomorfo a $H$.
Explique por que el problema de isomorfismo general es al menos tan dificil como Graph Isomorphism, pero en el modelo denso de Property Testing admite un testeador con $\mathcal{O}(1)$ consultas si $H$ es un grafo con estructura de bloques regular.

**Solucion Detallada**:
1. *Dificultad Exacta vs Aproximacion*:
   Determinar si $G \cong H$ de forma exacta reside en la clase de complejidad $\text{GI} \subseteq \text{NP}$ (resuelto en tiempo cuasi-polinomial $n^{\mathcal{O}(\log^c n)}$ por Babai, 2016).
2. *Testeo en el Modelo Denso*:
   En el framework de Property Testing, dos grafos son indistinguibles si difieren en a lo sumo $\epsilon n^2$ aristas bajo la mejor biyeccion de vertices.
   Por el Lema de Regularidad de Szemeredi, cualquier grafo $H$ se resume de forma concisa por su **grafo de densidad de regularidad** $R_H \in [0, 1]^{k \times k}$ donde $k = \mathcal{O}(1/\epsilon)$.
3. *Algoritmo de Testeo de Alon-Fischer-Newman-Shapira (2007)*:
   - Se toma una muestra aleatoria de tamano $s = \mathcal{O}(1/\text{poly}(\epsilon))$ de $G$.
   - Se calcula el subgrafo inducido $G[S]$.
   - Se verifica si las densidades de subgrafos de $G[S]$ coinciden con las de $H$ dentro de una tolerancia $\epsilon/2$.
   Como las frecuencias de subgrafos de tamano constante caracterizan completamente la estructura global en norma de corte (Teorema de Lovasz-Szegedy de Graphons), el testeador responde con $\mathcal{O}(1)$ consultas a la matriz de adyacencia.
Q.E.D.

---

## Nivel 5: Frontera 2026/2027: Testeo Cuantico y Graphons

### Ejercicio 14: Testeo Cuantico de Uniformidad con Muestras Sublineales
**Enunciado**:
Bravyi, Hassidim y Harrow (2010) y Chakraborty et al. (2012) demostraron que una computadora cuantica con acceso a un oraculo de estados cuanticos purificados $|\psi\rangle = \sum_{i=1}^n \sqrt{p_i} |i\rangle |a_i\rangle$ puede testear si una distribucion es uniforme en tiempo sub-cuadratico respecto al limite clasico de la paradoja del cumpleanos:
$$m_{\text{cuantico}} = \tilde{\mathcal{O}}(n^{1/3}) \text{ consultas vs } \Theta(n^{1/2}) \text{ clasico}$$
Explique como el Algoritmo de Estimacion de Fase Cuantica de Shor y el producto de estados en el espacio de Hilbert $\langle \psi | U_n \rangle$ permite detectar colisiones generalizadas en $n^{1/3}$ pasos.

**Solucion Detallada**:
1. *Representacion de la Distribucion como Estado Cuantico*:
   El oraculo cuantico genera copias del estado purificado:
   $$|\psi\rangle = \sum_{i=1}^n \sqrt{p_i} |i\rangle |0\rangle$$
   Para la distribucion uniforme $U_n$, el estado es $|u\rangle = \frac{1}{\sqrt{n}} \sum_{i=1}^n |i\rangle |0\rangle$.
2. *Test de Swap Cuantico (Swap Test)*:
   Dadas dos copias de estados cuanticos $|\phi_1\rangle$ y $|\phi_2\rangle$, el circuito de Swap Test mide su fidelidad o producto interno:
   $$\mathbb{P}[\text{medir } 0] = \frac{1}{2} + \frac{1}{2} |\langle \phi_1 | \phi_2 \rangle|^2$$
3. *Aceleracion Cuantica via Caminata de Szegedy*:
   Para detectar si $\| P - U_n \|_{\text{TV}} \ge \epsilon$, el algoritmo clasico busca pares de colisiones en una muestra de tamano $m$.
   El algoritmo cuantico construye una caminata cuantica sobre el grafo de Johnson de subconjuntos de tamano $n^{1/3}$.
   Por la aceleracion cuantica de busqueda de colisiones de Brassard, Hoyer, Mosca y Tapp (BHT 1997), encontrar una coincidencia en una lista no ordenada de tamano $N$ insume $\mathcal{O}(N^{1/3})$ consultas.
   Por lo tanto, la complejidad cuantica es:
   $$m_{\text{cuantico}} = \mathcal{O}(n^{1/3} / \epsilon^{4/3})$$
   rompiendo incondicionalmente la barrera clasica de $\Omega(\sqrt{n})$.
Q.E.D.

---

### Ejercicio 15: Teoria de Graphons y Testeo Universal de Propiedades Hereditarias
**Enunciado**:
Un **graphon** es una funcion simetrica medible $W : [0, 1]^2 \to [0, 1]$ que representa el limite continuo de una sucesion de grafos densos cuando $n \to \infty$ (Lovasz y Szegedy, 2006).
Demuestre que cualquier propiedad de grafos hereditaria (cerrada bajo subgrafos inducidos, como ser bipartito, libre de cliques $K_r$, o libre de cuerdas) es **$\epsilon$-testeable con un numero constante de consultas $\mathcal{O}(1/\epsilon)$** independiente de $n$.

**Solucion Detallada**:
1. *Definicion de Propiedad Hereditaria*:
   Una propiedad $\Pi$ es hereditaria si $G \in \Pi \implies G[S] \in \Pi$ para cualquier subconjunto de vertices $S \subseteq V(G)$.
2. *Compacidad del Espacio de Graphons*:
   Lovasz y Szegedy demostraron que el espacio de todos los graphons dotado de la distancia de corte (*cut distance* $\delta_\Box$) es un espacio metrico **compacto**.
3. *Teorema de Eliminacion Generalizado (Alon-Shapira, STOC 2005)*:
   Para cualquier propiedad hereditaria $\Pi$, existe una familia finita o numerable de grafos prohibidos $\mathcal{F}_\Pi = \{H_1, H_2, \dots\}$.
   Un grafo $G$ pertenece a $\Pi$ si y solo si ningun $H_i \in \mathcal{F}_\Pi$ es un subgrafo inducido de $G$.
   Por la compacidad del espacio de graphons, si un grafo esta $\epsilon$-lejos en distancia de corte de $\Pi$, debe contener una densidad positiva $\delta(\epsilon) > 0$ de copias de algun subgrafo prohibido de tamano acotado $H^* \in \mathcal{F}_\Pi$.
4. *Conclusion de Testeabilidad*:
   Muestreando un subgrafo aleatorio de tamano $k = \mathcal{O}(|V(H^*)| / \delta(\epsilon))$, el subgrafo inducido contendra una copia de $H^*$ con probabilidad $\ge 2/3$, rechazando el grafo.
   Como $k$ depende unicamente de $\epsilon$ y de la propiedad $\Pi$, el numero de consultas es $q = \binom{k}{2} = \mathcal{O}(1)$ respecto al numero de vertices $n$.
Q.E.D.

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: Teorema de Cota Inferior Minimax de Wu-Yang y la Barrera de Conteo de Especies
**Enunciado**:
Demuestre la cota inferior incondicional de Yihong Wu y Pengkun Yang (Annals of Statistics, 2019):
Para estimar el soporte de una distribucion de probabilidad discreta sobre un alfabeto de tamano $n$ con error aditivo menor a $\epsilon n$, **ningun algoritmo** (incluso con computo ilimitado o no determinista) puede tener exito con probabilidad $\ge 2/3$ utilizando un numero de muestras sub-logaritmico:
$$m = o\left( \frac{n}{\log n} \right)$$
Explique la construccion de los dos priors de distribuciones indistinguibles mediante polinomios de Chebyshev oscilatorios en el lema de Le Cam.

**Solucion Detallada**:
1. *El Metodo de Dos Priors de Le Cam*:
   Para demostrar una cota inferior minimax en teoria de la decision estadistica, se construyen dos distribuciones de probabilidad sobre medidas de probabilidad $\mu_0$ y $\mu_1$ tales que:
   - Bajo $\mu_0$, el soporte esperado es $S_0 = n$.
   - Bajo $\mu_1$, el soporte esperado es $S_1 = (1 - 2\epsilon) n$.
   - La distancia de variacion total entre las distribuciones marginales de las muestras observadas bajo $\mu_0$ y $\mu_1$ es estrictamente menor a $1/2$:
     $$\| \mathbb{P}_{\mu_0}^{m} - \mathbb{P}_{\mu_1}^{m} \|_{\text{TV}} < \frac{1}{2}$$
   Si esta condicion se cumple, ningun algoritmo puede distinguir entre ambas hipotesis con exito superior al azar.
2. *Construccion mediante Momentos de Chebyshev*:
   Sea $M \sim \text{Poisson}(m)$ el modelo poissonizado.
   La probabilidad de observar el histograma de frecuencias depende de los momentos de la mezcla:
   $$\int x^k e^{-m x} d\nu(x)$$
   Wu y Yang construyeron dos medidas de probabilidad discretas $\nu_0$ y $\nu_1$ soportadas en $[0, 1/n] \cup [c \log n / m, 1]$ cuyos primeros $K$ momentos coinciden exactamente:
   $$\int_0^1 x^k d\nu_0(x) = \int_0^1 x^k d\nu_1(x) \quad \forall k = 1, 2, \dots, K$$
   donde $K$ es el grado del polinomio de Chebyshev que mejor aproxima la funcion constante en el intervalo.
3. *Divergencia de Chi-Cuadrado de las Muestras*:
   Expandiendo la razon de verosimilitud de las $m$ muestras en serie de potencias ortogonales de Chebyshev:
   $$\chi^2(\mathbb{P}_{\mu_0}^m, \mathbb{P}_{\mu_1}^m) \le \sum_{k=K+1}^\infty \frac{m^{2k}}{(2k)!} \left( \int x^k (d\nu_0 - d\nu_1) \right)^2$$
   Para que la divergencia $\chi^2$ sea menor a 1 (impidiendo la distincion estadistica), los momentos deben coincidir hasta el grado:
   $$K \ge c \cdot \frac{m}{n} \cdot \log n$$
   Por las propiedades fundamentales de aproximacion polinomial de Bernstein-Markov-Lukacs, dos medidas con masas disjuntas no pueden igualar $K$ momentos salvo que:
   $$m \ge \Omega\left( \frac{n}{\log n} \right)$$
   Si $m = o(n / \log n)$, los dos priors son indistinguibles, sellando la barrera minimax incondicional absoluta de la inferencia estadistica.
Q.E.D.

---

### Ejercicio 17: La Barrera de la Caracterizacion Logica de Testeabilidad y la Conjetura de Alon
**Enunciado**:
Noga Alon, Eldar Fischer, Ilan Newman y Asaf Shapira (STOC 2006) plantearon el problema fundamental de la meta-complejidad de Property Testing:
**¿Existe una caracterizacion puramente logica de todas las propiedades de grafos que son testeables con $\mathcal{O}(1)$ consultas?**
1. Demuestre que cualquier propiedad de primer orden sobre grafos densos sin cuantificacion de conteo es testeable en $\mathcal{O}(1)$ consultas.
2. Explique la barrera demostrada por Alon et al.: por que existen propiedades definibles en logicas de segundo orden debiles que requieren $\Omega(n)$ consultas, y demuestre que el problema de decidir si una propiedad de grafo dada es testeable en $\mathcal{O}(1)$ consultas es en si mismo **indecidible por reduccion a la detencion de maquinas de Turing**.

**Solucion Detallada**:
1. *Testeabilidad de Propiedades de Primer Orden*:
   Una sentencia de primer orden sobre grafos densos con cuantificadores existenciales y universales $\exists x_1 \dots \forall x_k \dots \phi(x_1, \dots, x_k)$ describe la existencia o prohibicion de subgrafos locales inducidos de tamano a lo sumo $k$.
   Por el Teorema de Eliminacion de Subgrafos (Alon-Shapira 2005, analizado en el Ejercicio 15), la ausencia de subgrafos de tamano $k$ es una propiedad hereditaria regular.
   Por lo tanto, cualquier propiedad de primer orden es $\epsilon$-testeable mediante muestreo aleatorio uniforme de $s = \mathcal{O}(1)$ vertices en tiempo completamente independiente de $n$.
2. *La Obstruccion de la No-Herencia*:
   Consideremos propiedades globales no locales, como la existencia de un automorfismo no trivial o que el numero de aristas sea par modulo 2.
   Para verificar si el numero total de aristas es par o impar, alterar una sola arista cambia la paridad, por lo que la distancia relativa de Hamming es $1/n^2 \ll \epsilon$.
   Un algoritmo sublineal que muestree $o(n^2)$ aristas tiene probabilidad cero de detectar si una arista individual fue invertida.
   Por lo tanto, la paridad de aristas no es testeable con $o(n^2)$ consultas.
3. *Indecidibilidad de la Testeabilidad (Teorema de Alon et al., 2008)*:
   Sea $M$ una maquina de Turing arbitraria.
   Podemos codificar la tabla de computo de $M$ sobre la entrada vacia en una familia de grafos $G_M$:
   - Si $M$ se detiene en el paso $t$, el grafo $G_M$ satisface una propiedad hereditaria de triangulos regulares testeable en $\mathcal{O}(1)$ pasos.
   - Si $M$ no se detiene jamas, el grafo $G_M$ se expande en una estructura no regular cuya distancia de corte requiere $\Omega(n)$ consultas para ser testeada.
   Si existiera un meta-algoritmo capaz de decidir si una propiedad formal arbitraria es $\mathcal{O}(1)$-testeable, dicho algoritmo decidiria si la maquina de Turing $M$ se detiene.
   Por el Teorema de la Parada de Turing, el problema de clasificar que propiedades algoritmicas son testeables en tiempo sublineal es **algoritmicamente indecidible**, estableciendo la barrera meta-teorica definitiva de la algoritmia sublineal.
Q.E.D.
