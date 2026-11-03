# Guia de Ejercicios: Algoritmos de Streaming, Bosquejos Lineales y Complejidad de Informacion

## Nivel 0: Calentamiento y Calculo Manual Directo

### Ejercicio 0
Dado un universo de $n = 4$ prendas con vector de frecuencias actual $f = (3, 1, 0, 2)^T$. Se define un vector de signos aleatorios $\xi = (+1, -1, -1, +1)^T$ generado por una familia 4-sabia.
1. Calcule el valor exacto del segundo momento $F_2(f) = \sum_{i=1}^4 f_i^2$.
2. Calcule el valor de la proyeccion escalar $X = \sum_{i=1}^4 \xi_i f_i$ y el estimador puntual AMS $Z = X^2$.
3. Indique el error absoluto de esta realizacion aleatoria individual.

#### Resolucion y Demostracion Analitica
1. **Calculo de $F_2(f)$**:
   $$F_2(f) = 3^2 + 1^2 + 0^2 + 2^2 = 9 + 1 + 0 + 4 = 14$$
2. **Calculo de $X$ y $Z$**:
   $$X = (+1)(3) + (-1)(1) + (-1)(0) + (+1)(2) = 3 - 1 + 0 + 2 = 4$$
   $$Z = X^2 = 4^2 = 16$$
3. **Error absoluto**:
   $$\text{Error} = |Z - F_2(f)| = |16 - 14| = 2$$
   El estimador difiere en solo 2 unidades del valor teorico real, confirmando que una sola realizacion produce una aproximacion razonable cuya esperanza coincide exactamente con 14.

---

## Nivel 1: Modelado Formal de Instancia Concreta

### Ejercicio 1
Modele formalmente el flujo de transacciones de uso y mantenimiento del guardarropa en el modelo de **Strict Turnstile**. Defina el espacio del universo $U$, el vector de estado $f_t$, las operaciones de insercion (uso de prenda) y eliminacion (descarte definitivo o envio a tintoreria externa prolongada), y demuestre que el vector satisface el invariante de factibilidad $f_t \ge \mathbf{0}$ para todo instante $t$.

#### Resolucion y Demostracion Analitica
Sea $U = \{1, 2, \dots, n\}$ el conjunto canonico de prendas indexadas. El vector de estado en el tiempo $t$ es $f_t \in \mathbb{Z}_{\ge 0}^n$.
Cada transaccion en el stream es un par $\sigma_t = (i_t, \Delta_t)$ con $i_t \in U$ y $\Delta_t \in \{+1, -1\}$:
- **Evento de Uso**: $\Delta_t = +1$. La prenda $i_t$ incrementa su contador acumulado de exposicion social:
  $$f_{t, i_t} = f_{t-1, i_t} + 1$$
- **Evento de Correccion / Salida**: $\Delta_t = -1$. Ocurre cuando se rectifica un registro erroneo o se descarta una observacion.
Para garantizar que el modelo sea **Strict Turnstile**, el sistema impone la precondicion fisica:
$$\Delta_t = -1 \implies f_{t-1, i_t} \ge 1$$
Demostramos por induccion matematica sobre el instante $t$:
- *Base*: En $t=0$, $f_0 = \mathbf{0} \ge \mathbf{0}$ por definicion inicial.
- *Paso Inductivo*: Supongamos $f_{t-1} \ge \mathbf{0}$. Si $\Delta_t = +1$, $f_{t, i_t} = f_{t-1, i_t} + 1 \ge 1 \ge 0$. Si $\Delta_t = -1$, por la precondicion fisica $f_{t-1, i_t} \ge 1$, luego $f_{t, i_t} = f_{t-1, i_t} - 1 \ge 0$. Para todo $j \ne i_t$, $f_{t, j} = f_{t-1, j} \ge 0$.
Por induccion, $f_t \ge \mathbf{0}$ para todo $t \ge 0$. El modelo es formalmente un Strict Turnstile.

---

## Nivel 2: Construccion Algoritmica e Invariantes Inductivos

### Ejercicio 2
Construya explicitamente una familia de variables aleatorias 4-sabias $\xi_1, \dots, \xi_n \in \{-1, +1\}$ utilizando un campo finito primo $\mathbb{F}_p$ con $p > n$. Demuestre que se requieren unicamente $4 \lceil \log_2 p \rceil$ bits de semilla aleatoria para su parametrizacion completa.

#### Resolucion y Demostracion Analitica
Sea $p$ un numero primo tal que $p > n$. Se seleccionan 4 coeficientes independientes y uniformemente distribuidos en $\mathbb{F}_p$:
$$a_0, a_1, a_2, a_3 \sim \text{Uniforme}(\mathbb{F}_p)$$
Esto requiere exactamente $4 \lceil \log_2 p \rceil$ bits aleatorios de semilla.
Para cada elemento $i \in \{1, 2, \dots, n\}$, se evalua el polinomio cubico en el campo $\mathbb{F}_p$:
$$P(i) = a_3 i^3 + a_2 i^2 + a_1 i + a_0 \pmod p$$
Sea $h: \mathbb{F}_p \to \{-1, +1\}$ la funcion de signo dada por el simbolo de paridad:
$$\xi_i = (-1)^{P(i) \bmod 2}$$
Alternativamente, si $p > 2$, se mapea $P(i) < (p-1)/2 \implies +1$, y $-1$ en caso contrario.
*Demostracion de 4-independencia*:
Sean $i_1, i_2, i_3, i_4 \in \{1, \dots, n\}$ cuatro indices distintos dos a dos. La asignacion de valores $(P(i_1), P(i_2), P(i_3), P(i_4)) = (y_1, y_2, y_3, y_4) \in \mathbb{F}_p^4$ corresponde a resolver el sistema lineal de Vandermonde:
$$\begin{pmatrix} 1 & i_1 & i_1^2 & i_1^3 \\ 1 & i_2 & i_2^2 & i_2^3 \\ 1 & i_3 & i_3^2 & i_3^3 \\ 1 & i_4 & i_4^2 & i_4^3 \end{pmatrix} \begin{pmatrix} a_0 \\ a_1 \\ a_2 \\ a_3 \end{pmatrix} = \begin{pmatrix} y_1 \\ y_2 \\ y_3 \\ y_4 \end{pmatrix} \pmod p$$
Dado que los $i_r$ son distintos y $\mathbb{F}_p$ es un campo, la matriz de Vandermonde tiene determinante:
$$\det(V) = \prod_{1 \le r < s \le 4} (i_s - i_r) \not\equiv 0 \pmod p$$
Por lo tanto, la matriz es invertible. Para cualquier tupla $(y_1, y_2, y_3, y_4)$, existe una solucion unica $(a_0, a_1, a_2, a_3) \in \mathbb{F}_p^4$. Como el vector de coeficientes se elije uniformemente con probabilidad $1/p^4$, cada vector de evaluaciones ocurre con probabilidad exacta $1/p^4$. Esto implica independencia mutua total para cualquier subconjunto de 4 variables. $\blacksquare$

### Ejercicio 3
Demuestre detalladamente que para el estimador AMS $Z = X^2$, si las variables $\xi_i$ fuesen unicamente 2-independientes (en lugar de 4-independientes), la esperanza $\mathbb{E}[Z]$ sigue siendo insesgada, pero es imposible garantizar analiticamente que $\text{Var}(Z) \le 2 F_2^2$.

#### Resolucion y Demostracion Analitica
Sea $X = \sum_{i=1}^n \xi_i f_i$.
1. **Insesgadez bajo 2-independencia**:
   $$\mathbb{E}[Z] = \mathbb{E}[X^2] = \sum_{i=1}^n f_i^2 \mathbb{E}[\xi_i^2] + \sum_{i \ne j} f_i f_j \mathbb{E}[\xi_i \xi_j]$$
   Dado que $\xi_i^2 = 1$ deterministamente, $\mathbb{E}[\xi_i^2] = 1$.
   Por 2-independencia, para $i \ne j$: $\mathbb{E}[\xi_i \xi_j] = \mathbb{E}[\xi_i] \mathbb{E}[\xi_j] = 0 \cdot 0 = 0$.
   Por lo tanto, $\mathbb{E}[Z] = \sum_{i=1}^n f_i^2 = F_2$, sin requerir mas de 2-independencia.
2. **Falla en el control de varianza**:
   $$\text{Var}(Z) = \mathbb{E}[X^4] - (\mathbb{E}[X^2])^2$$
   Al expandir $\mathbb{E}[X^4]$, aparecen terminos cruzados de 4 variables distintas:
   $$T_4 = \sum_{i < j < k < l} 24 f_i f_j f_k f_l \mathbb{E}[\xi_i \xi_j \xi_k \xi_l]$$
   Bajo 2-independencia, es completamente admisible construir familias donde $\xi_1, \xi_2, \xi_3$ sean independientes dos a dos, pero $\xi_4 = \xi_1 \xi_2 \xi_3$. En tal caso:
   $$\mathbb{E}[\xi_1 \xi_2 \xi_3 \xi_4] = \mathbb{E}[\xi_1^2 \xi_2^2 \xi_3^2] = \mathbb{E}[1] = 1 \ne 0$$
   Entonces el termino $T_4$ puede ser tan grande como $24 \sum f_i f_j f_k f_l \approx \Theta(F_1^4)$.
   Dado que $F_1^4$ puede ser $\Theta(n^2 F_2^2)$ cuando el vector es denso, la varianza puede alcanzar $\Theta(n^2 F_2^2)$, haciendo imposible acotar el error con $\mathcal{O}(1/\epsilon^2)$ muestras. La 4-independencia es estrictamente necesaria. $\blacksquare$

---

## Nivel 3: Diseno no Trivial, Analisis Asintotico y Aproximacion

### Ejercicio 4
Analice el algoritmo determinista de **Misra-Gries** para detectar elementos con frecuencia superior a $n/(k+1)$ en un stream de Cash Register de longitud $m$, utilizando un arreglo de $k$ contadores. Demuestre formalmente que para cualquier elemento $i$, su frecuencia estimada $\hat{f}_i$ satisface:
$$f_i - \frac{m}{k+1} \le \hat{f}_i \le f_i$$

#### Resolucion y Demostracion Analitica
El algoritmo de Misra-Gries mantiene un mapa asociativo $C$ de a lo sumo $k$ pares `(item, contador)`.
Al procesar cada elemento $x$ del stream:
1. Si $x \in C$, se incrementa su contador: $C[x] \leftarrow C[x] + 1$.
2. Si $x \notin C$ y $|C| < k$, se inserta $C[x] \leftarrow 1$.
3. Si $x \notin C$ y $|C| = k$, se decrementan todos los $k$ contadores en 1: $\forall y \in C, C[y] \leftarrow C[y] - 1$. Si algun contador llega a 0, se elimina de $C$.
Al final, si $i \in C$, $\hat{f}_i = C[i]$; si no, $\hat{f}_i = 0$.

*Demostracion de la cota superior $\hat{f}_i \le f_i$*:
Un contador solo se incrementa cuando aparece una copia exacta del item $i$ en el stream. Como los decrementos solo restan, es inmediato que $\hat{f}_i \le f_i$.

*Demostracion de la cota inferior $\hat{f}_i \ge f_i - \frac{m}{k+1}$*:
El contador de $i$ decrece (o no se registra cuando $i \notin C$) si y solo si se ejecuta el paso 3.
Cada vez que se ejecuta el paso 3, se descartan simultaneamente $k+1$ elementos distintos: el elemento entrante $x$ y los $k$ elementos presentes en la tabla $C$.
Sea $D$ el numero total de decrementos ejecutados a lo largo de todo el stream. Como cada decremento consume $k+1$ elementos del stream de longitud total $m$, se tiene:
$$D(k+1) \le m \implies D \le \frac{m}{k+1}$$
El numero de veces que la frecuencia del item $i$ pudo haber sido reducida o ignorada es a lo sumo el numero total de operaciones de decremento $D$. Por ende:
$$\hat{f}_i \ge f_i - D \ge f_i - \frac{m}{k+1} \quad \blacksquare$$

### Ejercicio 5
Sea un **Count-Min Sketch** con $d = \lceil \ln(1/\delta) \rceil$ filas y $w = \lceil e / \epsilon \rceil$ columnas, asociado a funciones hash 2-independientes $h_1, \dots, h_d: [n] \to [w]$. Demuestre mediante la desigualdad de Markov que para todo item $i$:
$$\mathbb{P}[\hat{f}_i > f_i + \epsilon \|f\|_1] \le \delta$$

#### Resolucion y Demostracion Analitica
El estimador de Count-Min es:
$$\hat{f}_i = \min_{j=1}^d C[j, h_j(i)]$$
En cualquier fila fija $j$, el valor del contador es:
$$C[j, h_j(i)] = f_i + \sum_{k \ne i} f_k \mathbb{I}[h_j(k) = h_j(i)]$$
Definimos la variable aleatoria de colision $I_{j, k} = \mathbb{I}[h_j(k) = h_j(i)]$. Dado que $h_j$ es 2-independiente y uniforme sobre $[w]$:
$$\mathbb{E}[I_{j, k}] = \mathbb{P}[h_j(k) = h_j(i)] = \frac{1}{w} \le \frac{\epsilon}{e}$$
Sea $X_j = \sum_{k \ne i} f_k I_{j, k}$. Como $f_k \ge 0$ en el modelo Cash Register:
$$\mathbb{E}[X_j] = \sum_{k \ne i} f_k \mathbb{E}[I_{j, k}] \le \frac{\epsilon}{e} \sum_{k \ne i} f_k \le \frac{\epsilon}{e} \|f\|_1$$
Notese que $X_j \ge 0$. Aplicando la desigualdad de Markov:
$$\mathbb{P}[X_j > \epsilon \|f\|_1] \le \frac{\mathbb{E}[X_j]}{\epsilon \|f\|_1} \le \frac{\frac{\epsilon}{e} \|f\|_1}{\epsilon \|f\|_1} = \frac{1}{e}$$
El estimador $\hat{f}_i$ excede $f_i + \epsilon \|f\|_1$ si y solo si en **todas** las $d$ filas independientes se produce una violacion:
$$\mathbb{P}[\hat{f}_i > f_i + \epsilon \|f\|_1] = \mathbb{P}\left[\bigcap_{j=1}^d (X_j > \epsilon \|f\|_1)\right] = \prod_{j=1}^d \mathbb{P}[X_j > \epsilon \|f\|_1] \le \left(\frac{1}{e}\right)^d$$
Substituyendo $d = \lceil \ln(1/\delta) \rceil$:
$$\left(\frac{1}{e}\right)^{\ln(1/\delta)} = \delta \quad \blacksquare$$

### Ejercicio 6
Demuestre que el algoritmo **Count-Sketch** (Charikar et al., 2002), al incorporar funciones de signo aleatorias $s_j: [n] \to \{-1, +1\}$ independientes ademas del hash de asignacion $h_j: [n] \to [w]$, produce un estimador insesgado en cada fila cuya varianza esta acotada por $\|f\|_2^2 / w$.

#### Resolucion y Demostracion Analitica
En la fila $j$, el estimador de la coordenada $i$ es:
$$Y_j(i) = s_j(i) \cdot C[j, h_j(i)]$$
donde $C[j, b] = \sum_{k=1}^n f_k s_j(k) \mathbb{I}[h_j(k) = b]$. Substituyendo $b = h_j(i)$:
$$Y_j(i) = s_j(i) \sum_{k=1}^n f_k s_j(k) \mathbb{I}[h_j(k) = h_j(i)] = f_k s_j(i)^2 + \sum_{k \ne i} f_k s_j(i) s_j(k) \mathbb{I}[h_j(k) = h_j(i)]$$
Como $s_j(i) \in \{-1, +1\}$, $s_j(i)^2 = 1$.
1. **Insesgadez**:
   $$\mathbb{E}[Y_j(i)] = f_i + \sum_{k \ne i} f_k \mathbb{E}[s_j(i) s_j(k)] \mathbb{E}[\mathbb{I}[h_j(k) = h_j(i)]]$$
   Por la 2-independencia de los signos, para $k \ne i$: $\mathbb{E}[s_j(i) s_j(k)] = 0$.
   Por lo tanto, $\mathbb{E}[Y_j(i)] = f_i$.
2. **Varianza**:
   $$\text{Var}(Y_j(i)) = \mathbb{E}[(Y_j(i) - f_i)^2] = \mathbb{E}\left[ \left(\sum_{k \ne i} f_k s_j(i) s_j(k) \mathbb{I}[h_j(k) = h_j(i)]\right)^2 \right]$$
   Expandiendo el cuadrado, los terminos cruzados $k \ne l$ contienen $\mathbb{E}[s_j(k) s_j(l)] = 0$. Sobreviven unicamente los terminos cuadrados:
   $$\text{Var}(Y_j(i)) = \sum_{k \ne i} f_k^2 \mathbb{E}[s_j(i)^2 s_j(k)^2] \mathbb{E}[\mathbb{I}[h_j(k) = h_j(i)]^2] = \sum_{k \ne i} f_k^2 \cdot 1 \cdot \frac{1}{w} \le \frac{\|f\|_2^2}{w} \quad \blacksquare$$

### Ejercicio 7
Explique el principio matematico de Piotr Indyk (FOCS 2000) para estimar la norma $\ell_1$ en el modelo General Turnstile utilizando variables aleatorias con distribucion estándar de Cauchy $\mathcal{C}(0, 1)$. Demuestre por que la propiedad de 1-estabilidad permite comprimir el stream.

#### Resolucion y Demostracion Analitica
Una distribucion de probabilidad $\mathcal{D}$ sobre $\mathbb{R}$ es **$p$-estable** ($p \in (0, 2]$) si para cualquier vector $f \in \mathbb{R}^n$ y variables aleatorias independientes $X_1, \dots, X_n \sim \mathcal{D}$, la combinacion lineal $\sum_{i=1}^n f_i X_i$ tiene la misma distribucion que:
$$\left( \sum_{i=1}^n |f_i|^p \right)^{1/p} X = \|f\|_p \cdot X$$
donde $X \sim \mathcal{D}$.
Para $p = 1$, la distribucion 1-estable es la distribucion de **Cauchy** con densidad:
$$p_X(x) = \frac{1}{\pi (1 + x^2)}$$
Su funcion caracteristica es $\phi_X(t) = \mathbb{E}[e^{itX}] = e^{-|t|}$.
Calculamos la funcion caracteristica de la combinacion lineal $Y = \sum_{i=1}^n f_i X_i$:
$$\phi_Y(t) = \prod_{i=1}^n \phi_{X_i}(f_i t) = \prod_{i=1}^n e^{-|f_i t|} = e^{-|t| \sum_{i=1}^n |f_i|} = e^{-|t| \|f\|_1}$$
Esto demuestra rigurosamente que $Y \sim \|f\|_1 \cdot X$, donde $X$ es una variable de Cauchy estandar.
*Mecanismo en Streaming*:
El algoritmo genera $m$ vectores de Cauchy aleatorios independientes $A_j \sim \mathcal{C}(0, 1)^n$. En cada paso del stream, mantiene el bosquejo escalar $s_j = \sum_{i=1}^n A_{j, i} f_i$.
Al finalizar, cada $s_j$ es una muestra de $\|f\|_1 \cdot \mathcal{C}(0, 1)$. El valor absoluto de una variable de Cauchy tiene mediana exactamente 1: $\mathbb{P}[|X| \le 1] = 1/2$.
Por ende, la mediana empirica de $|s_1|, \dots, |s_m|$ converge a $\|f\|_1$, permitiendo estimar la norma $\ell_1$ sin almacenar ninguna coordenada individual. $\blacksquare$

### Ejercicio 8
En el estimador de cardinalidad **HyperLogLog** (Flajolet et al., 2007), se dividen los elementos en $m = 2^b$ cubetas y se registra en cada cubeta $M[j]$ la maxima cantidad de ceros a la izquierda observada en el valor hash. Deduzca por que se utiliza la **media armonica** de los valores $2^{M[j]}$ en lugar de la media aritmetica o geometrica para neutralizar el impacto de valores atipicos extremos (*outliers*).

#### Resolucion y Demostracion Analitica
Cada registro $M[j]$ mide $M[j] = \max_{x \in S_j} \rho(\text{hash}(x))$, donde $\rho(y)$ es el numero de ceros a la izquierda mas 1.
La probabilidad de que una palabra binaria aleatoria tenga $k$ ceros a la izquierda es $2^{-k}$.
Por ende, la cantidad de elementos en la cubeta $j$ es del orden de $2^{M[j]}$.
Sin embargo, la variable aleatoria $2^{M[j]}$ tiene una distribucion con cola pesada hacia la derecha: con probabilidad pequena pero finita ($2^{-K}$), un unico elemento puede producir una secuencia inusualmente larga de ceros, haciendo que $M[j]$ sea muy grande ($M[j] = K \gg \log(n/m)$).
1. Si se utilizara la **media aritmetica** $\frac{1}{m} \sum_{j=1}^m 2^{M[j]}$, un solo outlier de valor $2^K$ dominaria la suma, multiplicando la estimacion global por un factor artificialmente gigantesco. La media aritmetica no es robusta contra colas geometricas.
2. La **media armonica** invierte las magnitudes antes de promediar:
   $$H = \frac{m}{\sum_{j=1}^m 2^{-M[j]}}$$
   Si una cubeta sufre un valor atipico $M[j] = K \gg 1$, su aporte a la suma de denominadores es $2^{-K} \approx 0$, lo que ejerce un impacto absolutamente despreciable sobre la suma global.
   Por el contrario, los valores dominantes en la media armonica son los valores pequenos de $M[j]$, los cuales no pueden ser generados por ruido aleatorio extremo si el conjunto es grande. Esto asegura una varianza relativa controlada de $\approx 1.04 / \sqrt{m}$. $\blacksquare$

---

## Nivel 4: Reducciones Sutiles, Potenciales Amortizados y Cotas Duales

### Ejercicio 9
Demuestre la existencia de la **Transformada Dispersa de Johnson-Lindenstrauss (Sparse JL)** de Daniel Kane y Jelani Nelson (STOC 2012): para cualquier conjunto de puntos $P \subset \mathbb{R}^n$ con $|P| = N$, existe una matriz de proyeccion $A \in \mathbb{R}^{m \times n}$ con $m = \mathcal{O}(\epsilon^{-2} \log N)$ tal que cada columna de $A$ tiene exactamente $s = \mathcal{O}(\epsilon^{-1} \log N)$ entradas no nulas, preservando distancias euclidianas con distorsion $(1 \pm \epsilon)$.

#### Resolucion y Demostracion Analitica
Sea $x = u - v$ para cualquier par $u, v \in P$, normalizado tal que $\|x\|_2 = 1$.
La matriz $A \in \mathbb{R}^{m \times n}$ se construye dividiendo sus $m$ filas en $s$ bloques de tamano $m/s$. Para cada columna $i \in [n]$ y cada bloque $r \in [s]$, se elige uniformemente una posicion $h_r(i) \in [(r-1)m/s + 1, rm/s]$ y un signo $\sigma_r(i) \in \{-1, +1\}$.
La entrada es $A_{j, i} = \frac{1}{\sqrt{s}} \sigma_r(i)$ si $j = h_r(i)$, y 0 en caso contrario. Cada columna tiene exactamente $s$ no ceros.
El vector proyectado es $y = A x$. Calculamos:
$$\|y\|_2^2 = \sum_{j=1}^m y_j^2 = \sum_{r=1}^s \sum_{j \in \text{bloque } r} \left( \frac{1}{\sqrt{s}} \sum_{i: h_r(i)=j} \sigma_r(i) x_i \right)^2$$
Expandiendo la expresion:
$$\|y\|_2^2 = \sum_{r=1}^s \frac{1}{s} \sum_{i=1}^n x_i^2 + \frac{1}{s} \sum_{r=1}^s \sum_{i \ne k} \sigma_r(i) \sigma_r(k) x_i x_k \mathbb{I}[h_r(i) = h_r(k)]$$
El primer termino es exactamente $\frac{1}{s} \cdot s \cdot \|x\|_2^2 = 1$.
El error de distorsion es la variable cuadrática:
$$Q = \frac{1}{s} \sum_{r=1}^s \sum_{i \ne k} \sigma_r(i) \sigma_r(k) x_i x_k \mathbb{I}[h_r(i) = h_r(k)]$$
Notese que $\mathbb{E}[Q] = 0$. Evaluamos la concentracion de $Q$ mediante la desigualdad de Hanson-Wright para formas cuadraticas en variables de sub-Gaussianas desacopladas. Kane y Nelson demostraron que eligiendo $s = \Theta(\epsilon^{-1} \log(1/\delta))$ y $m = \Theta(\epsilon^{-2} \log(1/\delta))$:
$$\mathbb{P}[|Q| > \epsilon] \le \delta$$
Fijando $\delta = 1/N^2$ y aplicando union bound sobre todos los $\binom{N}{2} \le N^2/2$ pares de puntos de $P$, la probabilidad de fallo es $< 1/2$.
Por el metodo probabilistico, existe una realizacion determinista de la matriz que cumple simultaneamente la dispersidad $s$ y la preservacion de distancias. $\blacksquare$

### Ejercicio 10
Disene un algoritmo para identificar en tiempo sublineal las coordenadas $\ell_2$-heavy hitters ($i$ tales que $f_i^2 \ge \epsilon^2 \|f\|_2^2$) en un stream Turnstile, combinando Count-Sketch con una jerarquia de arbol diadico de busqueda binaria sobre el dominio $[n]$. Demuestre que el tiempo de consulta por heavy hitter es $\mathcal{O}(\log n)$.

#### Resolucion y Demostracion Analitica
Sea el dominio $U = [n]$ con $n = 2^L$, correspondiente a las hojas de un arbol binario perfecto de altura $L = \log_2 n$.
Para cada nivel $l \in \{0, 1, \dots, L\}$, el dominio se particiona en $2^l$ intervalos diádicos de longitud $n / 2^l$:
$$I_{l, j} = \left[ (j-1)\frac{n}{2^l} + 1, j\frac{n}{2^l} \right], \quad j \in [2^l]$$
Se define el stream proyectado en el nivel $l$ como:
$$F_l(j) = \sum_{i \in I_{l, j}} f_i$$
En cada nivel $l$, el algoritmo mantiene una instancia independiente de Count-Sketch $CS_l$ configurado para garantizar error $\ell_2$ relativo con $\epsilon' = \epsilon / 2$.
*Actualizacion en el stream*:
Ante cada actualizacion $(i, \Delta)$, el algoritmo actualiza el correspondiente intervalo en cada uno de los $\log_2 n$ niveles. El costo de update es $\mathcal{O}(\log n \cdot d)$.
*Algoritmo de Recuperacion (Query)*:
1. En la raiz ($l=0$), se estima la norma global $\|f\|_2$.
2. En cada nivel sucesivo $l$, si un nodo padre $j$ en el nivel $l-1$ supero el umbral $\epsilon \|f\|_2$, se consultan unicamente sus dos hijos $2j-1$ y $2j$ en el sketch $CS_l$.
3. Como a lo sumo hay $1/\epsilon^2$ elementos $\ell_2$-pesados en cualquier nivel, el numero total de nodos visitados en cada nivel del arbol es a lo sumo $2 / \epsilon^2$.
4. El tiempo total para descender y encontrar todas las coordenadas hoja es:
   $$T_{\text{query}} = \mathcal{O}\left( \frac{1}{\epsilon^2} \log n \right)$$
El tiempo amortizado por heavy hitter individual es $\mathcal{O}(\log n)$ consultas a los sketches. $\blacksquare$

### Ejercicio 11
Demuestre por induccion matematica que el algoritmo de **Reservoir Sampling** de Jeffrey Vitter (1985) mantiene una muestra aleatoria uniforme de tamano exacto $k$ sobre un stream de longitud desconocida $N \ge k$, de modo que en cualquier instante $N$, todo subconjunto de $k$ elementos tiene probabilidad identica de ser el reservorio:
$$\mathbb{P}[R_N = S] = \frac{1}{\binom{N}{k}}$$

#### Resolucion y Demostracion Analitica
El algoritmo opera de la siguiente manera:
1. Inicializa $R_k = \{x_1, \dots, x_k\}$ con los primeros $k$ elementos del stream.
2. Para cada nuevo elemento entrante $x_t$ con $t > k$:
   - Genera un entero aleatorio $j \sim \text{Uniforme}(\{1, \dots, t\})$.
   - Si $j \le k$, reemplaza el elemento en la posicion $j$ del reservorio: $R_t[j] \leftarrow x_t$.
   - Si $j > k$, descarta $x_t$.

Demostramos por induccion sobre $N \ge k$:
- *Base ($N = k$)*:
  El reservorio contiene $\{x_1, \dots, x_k\}$. Hay $\binom{k}{k} = 1$ subconjunto posible. La probabilidad es $1 / 1 = 1 / \binom{k}{k}$. Se cumple.
- *Hipotesis Inductiva*:
  Para un stream de longitud $N-1$, todo subconjunto $S \subset \{x_1, \dots, x_{N-1}\}$ de tamano $k$ satisface:
  $$\mathbb{P}[R_{N-1} = S] = \frac{1}{\binom{N-1}{k}}$$
- *Paso Inductivo ($N$)*:
  Analizamos un subconjunto arbitrario $S^* \subset \{x_1, \dots, x_N\}$ con $|S^*| = k$. Se presentan dos casos disjuntos:
  1. **Caso 1: $x_N \notin S^*$**.
     Para que $R_N = S^*$, se debe haber cumplido $R_{N-1} = S^*$ y ademas el elemento $x_N$ no debe haber entrado al reservorio.
     La probabilidad de que $x_N$ no ingrese es $1 - \frac{k}{N} = \frac{N-k}{N}$.
     Por independencia del sorteo en el paso $N$:
     $$\mathbb{P}[R_N = S^*] = \mathbb{P}[R_{N-1} = S^*] \cdot \frac{N-k}{N} = \frac{1}{\binom{N-1}{k}} \cdot \frac{N-k}{N}$$
     Expandiendo el coeficiente binomial:
     $$\frac{k! (N-1-k)!}{(N-1)!} \cdot \frac{N-k}{N} = \frac{k! (N-k)!}{N!} = \frac{1}{\binom{N}{k}}$$
  2. **Caso 2: $x_N \in S^*$**.
     Sea $S^* = S' \cup \{x_N\}$, donde $S' \subset \{x_1, \dots, x_{N-1}\}$ con $|S'| = k-1$.
     Para que esto ocurra, el reservorio anterior $R_{N-1}$ debio haber sido de la forma $S' \cup \{y\}$ para algun $y \in \{x_1, \dots, x_{N-1}\} \setminus S'$, y dicho elemento especifico $y$ debio ser desalojado.
     Hay $(N-1) - (k-1) = N-k$ candidatos posibles para $y$. Para cada uno, la probabilidad inductiva es $1 / \binom{N-1}{k}$.
     El elemento $x_N$ entra con probabilidad $k/N$, y el elemento $y$ es expulsado con probabilidad condicionada $1/k$. La probabilidad conjunta de expulsar a $y$ es $\frac{k}{N} \cdot \frac{1}{k} = \frac{1}{N}$.
     Sumando sobre los $N-k$ candidatos mutuamente excluyentes:
     $$\mathbb{P}[R_N = S^*] = (N-k) \cdot \left( \frac{1}{\binom{N-1}{k}} \cdot \frac{1}{N} \right) = \frac{N-k}{N} \frac{1}{\binom{N-1}{k}} = \frac{1}{\binom{N}{k}}$$
En ambos casos, la probabilidad es exactamente $1 / \binom{N}{k}$. $\blacksquare$

---

## Nivel 5: Dificultad de Paper, Cotas de Imposibilidad y Gaps de Integralidad

### Ejercicio 12
En el modelo **Semi-Streaming** para grafos ($m$ aristas en un stream arbitrario, memoria de trabajo limitada a $\mathcal{O}(n \cdot \text{polylog } n)$ bits), disene un algoritmo de una sola pasada para determinar si el grafo es conexo y extraer un bosque generador (*spanning forest*). Demuestre que el algoritmo no omite ninguna componente conexa.

#### Resolucion y Demostracion Analitica
Sea $G = (V, E)$ el grafo con $|V| = n$ vertices.
El algoritmo mantiene en memoria una estructura de bosque $F = (V, E_F)$, inicializada con $E_F = \emptyset$. Como un bosque en $n$ vertices tiene a lo sumo $n-1$ aristas, almacenar $E_F$ requiere exactamente $\mathcal{O}(n \log n)$ bits de memoria, lo cual satisface la cota de semi-streaming.
*Algoritmo*:
Al llegar una arista $e_t = (u_t, v_t)$ del stream:
1. Se consulta en la estructura de conjuntos disjuntos (Union-Find) si $u_t$ y $v_t$ pertenecen a la misma componente conexa en el bosque actual $F$.
2. Si pertenecen a componentes distintas, se anade $e_t$ a $E_F$: $E_F \leftarrow E_F \cup \{e_t\}$, y se unen las componentes.
3. Si ya estan conectados en $F$, la arista $e_t$ se descarta.

*Demostracion de Correccion*:
Queremos demostrar que al finalizar el stream de todas las aristas $E$, dos vertices $u, v \in V$ estan conectados en $G$ si y solo si estan conectados en $F$.
- $(\Leftarrow)$ Como $E_F \subseteq E$, cualquier camino en $F$ es un camino valido en $G$.
- $(\Rightarrow)$ Supongamos por contradiccion que existe un par $u, v$ conectados en $G$ pero desconectados en $F$. Sea $P = (u = w_0, w_1, \dots, w_k = v)$ un camino simple que une $u$ con $v$ en $G$. Dado que $u$ y $v$ estan en distintas componentes en $F$, debe existir al menos una arista $(w_{i-1}, w_i)$ en el camino $P$ cuyos extremos pertenecen a distintas componentes en el bosque final $F$.
Sin embargo, cuando la arista $(w_{i-1}, w_i)$ aparecio en el stream en el tiempo $t$, sus extremos pertenecian a componentes disjuntas en el bosque $F_{t-1}$ (ya que $F_{t-1} \subseteq F$). Segun el paso 2 del algoritmo, dicha arista debio haber sido incorporada a $E_F$, lo que contradice que sus extremos esten en componentes distintas en $F$.
Por reduccion al absurdo, el bosque $F$ preserva exactamente todas las componentes conexas de $G$. $\blacksquare$

### Ejercicio 13
Demuestre formalmente que cualquier algoritmo determinista o aleatorizado (con probabilidad de exito $\ge 2/3$) que aproxime la norma $\ell_\infty(f) = \max_{i} |f_i|$ dentro de un factor multiplicativo $< 2$ en un stream de Cash Register requiere un espacio de memoria incondicional de $\Omega(n)$ bits, mediante una reduccion desde el problema de comunicacion **INDEX**.

#### Resolucion y Demostracion Analitica
En el problema de comunicacion de un solo sentido **$\text{INDEX}_n$**:
- Alice posee una cadena de bits binaria $x \in \{0, 1\}^n$.
- Bob posee un indice $j \in \{1, 2, \dots, n\}$.
- Alice envia un unico mensaje $M$ a Bob, y Bob debe determinar el bit $x_j$.
Por el Teorema Clásico de Teoria de la Informacion (Kushilevitz y Nisan, 1997), la complejidad de comunicacion aleatorizada con error acotado satisface $R_{1/3}^{\to}(\text{INDEX}_n) = \Omega(n)$ bits.

*Reduccion al Problema de Streaming $\ell_\infty$*:
Supongamos que existe un algoritmo de streaming $\mathcal{A}$ que utiliza $S(n)$ bits de memoria y aproxima $\|f\|_\infty$ con factor $< 2$.
1. **Fase de Alice**:
   Alice toma su cadena $x \in \{0, 1\}^n$. Para cada $i \in [n]$ tal que $x_i = 1$, Alice inserta una actualizacion $(i, +1)$ en el algoritmo de streaming $\mathcal{A}$.
   Al finalizar, el vector de frecuencias es $f^{(A)} = x$.
   Alice transmite a Bob el estado completo de la memoria de trabajo de $\mathcal{A}$, lo que consume exactamente $S(n)$ bits de comunicacion.
2. **Fase de Bob**:
   Bob inicializa su copia de $\mathcal{A}$ con el estado recibido de Alice.
   Bob inserta una actualizacion masiva sobre su indice de interes $j$: inserta $(j, +1)$.
   El vector de frecuencias resultante es $f = f^{(A)} + e_j$.
   Evaluamos la coordenada $j$:
   - Si $x_j = 0$, entonces $f_j = 0 + 1 = 1$. Para cualquier $k \ne j$, $f_k \in \{0, 1\}$. Por ende, $\|f\|_\infty = 1$.
   - Si $x_j = 1$, entonces $f_j = 1 + 1 = 2$. Por ende, $\|f\|_\infty = 2$.
Bob ejecuta la rutina de estimacion de $\mathcal{A}$. Sea $\hat{L}$ el valor devuelto con garantia de aproximacion factor $\alpha < 2$:
- Si $x_j = 0$, $\hat{L} \le \alpha \cdot 1 < 2$.
- Si $x_j = 1$, $\hat{L} \ge \frac{1}{\alpha} \cdot 2 > 1$.
Eligiendo un umbral de decision $\tau = \sqrt{2}$, Bob puede discernir sin ambiguedad si $x_j = 0$ o $x_j = 1$ con la misma probabilidad de exito que el algoritmo $\mathcal{A}$.
Por lo tanto, cualquier algoritmo de streaming para $\ell_\infty$ resuelve $\text{INDEX}_n$. Se concluye:
$$S(n) \ge R_{1/3}^{\to}(\text{INDEX}_n) = \Omega(n) \text{ bits} \quad \blacksquare$$

### Ejercicio 14
Demuestre el principio de **Streaming Adversarialmente Robusto** (Hassidim et al., STOC 2020): un algoritmo de bosquejo lineal clasico puede ser quebrado en $\mathcal{O}(m)$ consultas por un adversario adaptativo que elige las actualizaciones en funcion de las salidas previas. Demuestre como la adicion calibrada de ruido laplaciano (Privacidad Diferencial) al vector de salida restaura la robustez adversarial con sobrecarga de espacio polilogaritmica.

#### Resolucion y Demostracion Analitica
1. **Ataque de Reconstruccion Lineal del Adversario**:
   Sea $A \in \mathbb{R}^{m \times n}$ la matriz aleatoria oculta del bosquejo lineal.
   En cada paso $t$, el adversario adaptativo realiza una consulta $q_t \in \mathbb{R}^n$ y observa la salida del algoritmo $\hat{y}_t \approx A q_t$.
   Si el algoritmo es determinista respecto a su semilla inicial (o publica respuestas de alta precision sin perturbar), el adversario resuelve un sistema de ecuaciones lineales:
   $$\hat{y}_t = A q_t$$
   Eligiendo $q_t = e_t$ para $t \in \{1, 2, \dots, m\}$, el adversario recupera exactamente el subespacio nulo o las filas de la matriz $A$ en $\mathcal{O}(m)$ consultas. Una vez conocida la matriz $A$, el adversario sintetiza un vector de ataque $v \in \ker(A)$ tal que $\|v\|_2 \gg 0$ pero $A v = \mathbf{0}$, provocando un fallo catastrofico total en la estimacion.

2. **Mecanismo de Proteccion via Privacidad Diferencial**:
   Para restaurar la robustez, el algoritmo no debe exponer las proyecciones exactas $A f$.
   Se define el algoritmo como un mecanismo aleatorizado que publica estimaciones $\tilde{y}_t$ garantizando **$(\epsilon_{\text{DP}}, \delta_{\text{DP}})$-Privacidad Diferencial** con respecto a la semilla aleatoria del sketch.
   Segun el Teorema de Transferencia Generalizacion-Privacidad (Dwork et al., 2015), si la salida del algoritmo preserva privacidad diferencial respecto a la aleatoriedad interna, el adversario no puede obtener informacion mutua de Shannon sobre el kernel de $A$.
   Formalmente, la informacion mutua entre las observaciones del adversario $O_{1:T}$ y el kernel no observado de la matriz $A$ satisface:
   $$I(A; O_{1:T}) \le \mathcal{O}(\epsilon_{\text{DP}}^2 T)$$
   Calibrando la escala del ruido segun la sensibilidad de la consulta $\Delta_S$ mediante ruido de Laplace $\text{Lap}(\Delta_S / \epsilon_{\text{DP}})$, la varianza anadida al error es de orden $\mathcal{O}(\frac{1}{\epsilon_{\text{DP}}} \text{polylog } T)$, preservando las garantias de precision mientras se extiende la robustez adversarial a un numero exponencial de consultas $T = 2^{\Omega(m)}$. $\blacksquare$

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Cotas Inferiores Incondicionales

### Ejercicio 15
Demuestre la **Cota Inferior Incondicional de Bar-Yossef-Jayram-Kumar-Sivakumar (FOCS 2002)**: cualquier algoritmo de streaming que aproxime el momento de frecuencia $F_k(f)$ ($k > 2$) dentro de un factor $(1 \pm \epsilon)$ con probabilidad de exito $\ge 2/3$ requiere incondicionalmente un espacio de memoria de:
$$\Omega\left( \frac{n^{1 - 2/k}}{\epsilon^2} \right) \text{ bits}$$
Desarrolle la prueba reduciendo desde la **Complejidad de Informacion Condicional** del problema de Disyuncion de Conjuntos ($\text{DISJ}_n$) sobre distribuciones no producto.

#### Resolucion y Demostracion Analitica
*Demostracion*:
Sea el problema de $\text{DISJ}_n$ donde Alice recibe $X \in \{0, 1\}^n$ y Bob recibe $Y \in \{0, 1\}^n$, con la promesa de que $|X \cap Y| \in \{0, 1\}$.
Se define una distribucion de probabilidad no producto $\mu$ sobre pares $(X, Y)$ condicionada a una variable latente de contexto $R$:
Para cada coordenada $i \in [n]$, condicionado a $R_i$:
- Con probabilidad $1 - 2/n^{1-2/k}$, $(X_i, Y_i) = (0, 0)$.
- Con probabilidad $1/n^{1-2/k}$, $(X_i, Y_i)$ es elegido uniformemente entre $(0, 1)$ y $(1, 0)$.
- En la distribucion condicional de interseccion, con probabilidad pequena se elige $(1, 1)$.

1. **Definicion de la Complejidad de Informacion Condicional**:
   Sea $\Pi$ el protocolo de comunicacion derivado del algoritmo de streaming que procesa primero las entradas de Alice y luego las de Bob.
   La complejidad de informacion condicional de Shannon es:
   $$\mathcal{IC}_\mu(\Pi \mid R) = I(X; \Pi \mid Y, R) + I(Y; \Pi \mid X, R)$$
   Por la propiedad de descomposicion aditiva de la informacion mutua para coordenadas independientes condicionadas a $R$:
   $$\mathcal{IC}_\mu(\Pi \mid R) \ge \sum_{i=1}^n I(X_i, Y_i; \Pi \mid R)$$
2. **Reduccion al Momento $F_k$**:
   Alice codifica su vector $X$ incrementando las coordenadas correspondientes con peso $w = n^{1/k}$.
   Bob codifica su vector $Y$ de igual manera.
   El vector resultante tiene coordenadas:
   $$f_i = w(X_i + Y_i)$$
   Calculamos el momento $F_k(f) = \sum_{i=1}^n f_i^k$:
   - Si $\text{DISJ}(X, Y) = 1$ (interseccion vacia, $X_i \cdot Y_i = 0$ para todo $i$):
     Cada coordenada activa $X_i + Y_i = 1$ aporta $w^k = n$.
     El numero esperado de coordenadas activas es $n \cdot \frac{1}{n^{1-2/k}} = n^{2/k}$.
     Por ende:
     $$F_k(f) = n^{2/k} \cdot n = n^{1 + 2/k}$$
   - Si $\text{DISJ}(X, Y) = 0$ (existe una coordenada $j$ con $X_j = Y_j = 1$):
     Dicha coordenada especifica toma el valor $f_j = 2w = 2 n^{1/k}$, aportando por si sola:
     $$f_j^k = (2 n^{1/k})^k = 2^k \cdot n$$
     La diferencia en el momento $F_k$ entre ambos casos es:
     $$\Delta F_k = (2^k - 2) n$$
   Para distinguir ambos estados con una aproximacion relativa $(1 \pm \epsilon)$, se requiere que la precision relativa $\epsilon F_k$ sea menor que la brecha inducida por una sola interseccion:
   $$\epsilon n^{1 + 2/k} \le (2^k - 2) n \implies \epsilon \le \mathcal{O}(n^{-2/k})$$
3. **Cota de Shannon en la Coordenada Unitaria**:
   Por el lema de divergencia de informacion directa de Bar-Yossef et al.:
   $$I(X_i, Y_i; \Pi \mid R) \ge \Omega\left( \frac{1}{\epsilon^2 n^{1 - 2/k}} \cdot \frac{1}{n^{2/k}} \right) = \Omega\left( \frac{1}{\epsilon^2 n} \right)$$
   Sumando sobre las $n$ coordenadas independientes:
   $$\text{Espacio} \ge \mathcal{IC}_\mu(\Pi \mid R) \ge \sum_{i=1}^n \Omega\left(\frac{1}{\epsilon^2 n^{1-2/k}}\right) = \Omega\left( \frac{n^{1 - 2/k}}{\epsilon^2} \right) \text{ bits}$$
Esta cota es incondicional: ningun algoritmo clasico puede eludir este limite algebraico de la teoria de la informacion. $\blacksquare$

### Ejercicio 16
Formule el **Teorema de Moritz Hardt y David Woodruff (STOC 2013)** sobre la imposibilidad de mantener bosquejos lineales estaticos en streaming Turnstile bajo ataques adaptativos. Demuestre que cualquier bosquejo lineal $s = A f \in \mathbb{R}^m$ con $m < n$ puede ser forzado a cometer un error arbitrariamente grande en $\mathcal{O}(m)$ rondas si las consultas del adversario no son independientes del bosquejo.

#### Resolucion y Demostracion Analitica
*Demostracion*:
Sea $A \in \mathbb{R}^{m \times n}$ una matriz aleatoria fija que define el bosquejo lineal, donde $m < n$. El algoritmo responde estimaciones basadas unicamente en el vector de estado $s = A f$.
El adversario interactua con el algoritmo en rondas $t = 1, 2, \dots$:
En cada ronda $t$, el adversario envia un vector de consulta $v_t \in \mathbb{R}^n$, el algoritmo computa internamente $A v_t$ y publica una salida escalar o vectorial $g(A v_t)$ (por ejemplo, la norma $\|v_t\|_2$).

1. **Existencia del Espacio Nulo**:
   Por el Teorema del Rango y la Nulidad del algebra lineal, la dimension del kernel de la matriz de bosquejo satisface:
   $$\dim(\ker(A)) = n - \text{rango}(A) \ge n - m > 0$$
   Por ende, existen infinitos vectores no nulos $z \in \mathbb{R}^n \setminus \{\mathbf{0}\}$ tales que $A z = \mathbf{0}$.

2. **Estrategia Adaptativa de Sondeo de Subespacio**:
   El adversario busca identificar un vector $z \in \ker(A)$ tal que $\|z\|_2 = 1$.
   El adversario selecciona una base ortonormal inicial $u_1, u_2, \dots, u_{m+1} \in \mathbb{R}^n$.
   Para cada vector de prueba $u_k$, realiza una consulta y observa la respuesta del oraculo. Mediante perturbaciones infinitesimales $\epsilon u_k$ y analisis de diferencias finitas de la estimacion de norma:
   $$\hat{N}(u_k) \approx \|A u_k\|_2$$
   el adversario infiere las longitudes euclidianas proyectadas $\|A u_k\|_2$ y los productos internos $\langle A u_j, A u_k \rangle$.
   Esto define una matriz de Gram de orden $(m+1) \times (m+1)$:
   $$G_{j, k} = \langle A u_j, A u_k \rangle = u_j^T (A^T A) u_k$$
   Como el rango de la matriz simetrica $A^T A \in \mathbb{R}^{n \times n}$ es a lo sumo $m$, la matriz de Gram $G \in \mathbb{R}^{(m+1) \times (m+1)}$ tiene rango $\le m < m+1$.
   Por lo tanto, $\det(G) = 0$, y existe un autovector no trivial $c = (c_1, \dots, c_{m+1})^T \ne \mathbf{0}$ en el kernel de $G$:
   $$G c = \mathbf{0} \implies c^T G c = 0 \implies \left\| A \left( \sum_{k=1}^{m+1} c_k u_k \right) \right\|_2^2 = 0$$

3. **Construccion del Vector de Ataque Catastrofico**:
   El adversario construye el vector normalizado:
   $$z^* = \frac{\sum_{k=1}^{m+1} c_k u_k}{\|\sum_{k=1}^{m+1} c_k u_k\|_2}$$
   Por construccion, $\|z^*\|_2 = 1$, pero $A z^* = \mathbf{0}$.
   El adversario inyecta al stream el vector de escala $M \cdot z^*$, donde $M > 0$ es arbitrariamente grande:
   - La verdadera norma del vector en el stream es $\|M z^*\|_2 = M$.
   - Sin embargo, el estado interno del bosquejo lineal es:
     $$s = A(M z^*) = M (A z^*) = M \cdot \mathbf{0} = \mathbf{0}$$
   El algoritmo recibe el bosquejo idéntico al del stream nulo y responde $\widehat{\|f\|_2} = 0$.
   El error relativo es:
   $$\frac{|0 - M|}{M} = 1 = 100\% \text{ de subestimacion}$$
   O bien, inyectando un offset inverso, produce un error no acotado.
   Como el adversario requirio unicamente $m+1 = \mathcal{O}(m)$ consultas para calcular el vector $c$ en el kernel de la matriz de Gram, el bosquejo estatico queda formalmente quebrado en tiempo lineal respecto al espacio de memoria. $\blacksquare$
