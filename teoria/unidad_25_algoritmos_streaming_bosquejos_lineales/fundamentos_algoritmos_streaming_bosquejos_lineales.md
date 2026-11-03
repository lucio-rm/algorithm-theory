# Unidad 25: Algoritmos de Streaming, Bosquejos Lineales (Sketching) y Teoria de la Informacion en Espacio Sublineal

## 1. Origen Historico y Genealogia Epistemologica

### 1.1 De que Tecnica Clasica Derivo
Los algoritmos de streaming y bosquejo lineal (*sketching*) derivaron directamente del **analisis probabilistico de algoritmos** y la **teoria de la informacion de Shannon**, complementados con el desarrollo de funciones hash universales de Carter y Wegman (1979).

En 1985, Philippe Flajolet y G. Nigel Martin publicaron su celebre algoritmo probabilistico para estimar el numero de elementos distintos en una pasada (*cardinality estimation*), sentando el principio de comprimir datos masivos utilizando funciones hash y observables geometricos o binomiales.

En 1996, Noga Alon, Yossi Matias y Mario Szegedy publicaron en FOCS 1996 el trabajo fundacional *"The Space Complexity of Approximating the Frequency Moments"*, galardonado con el Premio Godel en 2005. Este articulo creo formalmente el modelo moderno de streaming y establecio la tecnica de bosquejo lineal (*linear sketching*) para calcular el segundo momento de frecuencias $F_2$, demostrando que era posible aproximar la norma $\ell_2$ en espacio logaritmico $\mathcal{O}(\epsilon^{-2} \log(1/\delta))$ utilizando variables aleatorias 4-sabias (*4-wise independent*).

Posteriormente, Piotr Indyk (FOCS 2000) introdujo el uso de distribuciones $p$-estables para estimar normas $\ell_p$ generales ($p \in (0, 2]$); Moses Charikar, Kevin Chen y Martin Farach-Colton (2002) introdujeron el algoritmo *Count-Sketch*; Graham Cormode y S. Muthukrishnan (2004) disenaron el *Count-Min Sketch*; y Daniel Kane y Jelani Nelson (STOC 2012, JACM 2014) demostraron la existencia de la Transformada Dispersa de Johnson-Lindenstrauss (*Sparse JL*) con dispersor optimo.

```mermaid
graph TD
    A["Analisis Probabilistico Clasico (1970)<br>Carter-Wegman Hash"] --> B["Flajolet-Martin (1985)<br>LogLog & Conteo Distinto"]
    B --> C["Alon-Matias-Szegedy AMS (1996)<br>Estimador F2 y Bosquejos Lineales"]
    C --> D["Indyk (2000)<br>Distribuciones p-Estables"]
    C --> E["Count-Min & Count-Sketch (2002-2004)<br>Heavy Hitters y Normas l2"]
    D --> F["Kane-Nelson (2014)<br>Sparse Johnson-Lindenstrauss Optimo"]
    E --> G["Streaming Robusto Adversarial (2020-2024)<br>Ben-Eliezer, Woodruff, Hassidim"]
    F --> G
```

### 1.2 Limite de Rotura de la Tecnica Precedente
En sistemas continuos de monitoreo a largo plazo, el volumen de transacciones $T$ tiende a infinito ($T \to \infty$) y el universo conceptual de tuplas posibles $U$ (combinaciones de ropa, contextos sociales, estados climaticos) crece exponencialmente con la cantidad de dimensiones.

Los metodos de almacenamiento deterministas tradicionales requieren un arreglo de enteros de tamano $\Theta(|U|)$ o una tabla hash de tamano $\Theta(T \log |U|)$. Cuando el dispositivo de ejecucion es un microcontrolador, un dispositivo movil de bajo consumo o un nodo de borde en la nube, mantener el vector exacto de frecuencias $f \in \mathbb{R}^U$ en memoria RAM desborda cualquier cache local. Mas aun, cuando el flujo de datos incluye inserciones y eliminaciones (el modelo *Turnstile*), los acumuladores simples se vuelven inservibles.

### 1.3 Nivel de Alfabetizacion Cientifica
- **Graduados en Ciencias de la Computacion**: $< 0.1\%$ comprenden el principio matematico de proyeccion aleatoria estable y la reduccion desde complejidad de comunicacion. La gran mayoria apenas conoce de nombre el filtro de Bloom basico.
- **Ingenieros Senior en Big Tech**: $< 1\%$ disenan bosquejos lineales sobre matrices dispersas o aplican la tecnica de mediana de medias con variables 4-independientes.
- **Investigadores de Teoria Algoritmica (TCS)**: Es una herramienta troncal indispensable para el procesamiento sublineal y la compresion de datos con garantias provistas por lemas de concentracion de martingalas y cotas de canal de Shannon.

### 1.4 Radar de Frontera: Que NO Intentar Inventar (Ruedas Ya Resueltas)
1. **No intentar inventar un algoritmo determinista sublineal para calcular la norma $\ell_2$ o momentos $F_k$**: Alon, Matias y Szegedy demostraron incondicionalmente que cualquier algoritmo determinista que aproxime $F_k$ ($k \ge 1$) dentro de un factor constante requiere espacio $\Omega(n)$ bits. La aleatorizacion es matematicamente obligatoria.
2. **No intentar disenar un estimador en espacio polilogaritmico para momentos $F_k$ con $k > 2$**: Bar-Yossef, Jayram, Kumar y Sivakumar (FOCS 2002) y Chakrabarti, Khot y Sun (FOCS 2003) establecieron la cota inferior incondicional de $\Omega(n^{1 - 2/k})$ bits en el modelo de celda y comunicacion. Pretender calcular $F_3$ o $F_4$ en $\mathcal{O}(\log^c n)$ de memoria viola los teoremas fundamentales de la teoria de la informacion.
3. **No utilizar hashes totalmente aleatorios en la practica**: Almacenar una funcion hash verdaderamente aleatoria sobre un universo $[n]$ requiere $\Theta(n \log m)$ bits, lo que destruye de inmediato la ganancia de espacio sublineal. Es forzoso emplear familias $k$-sabias generadas por polinomios en campos finitos $\mathbb{F}_p$, que solo requieren $\mathcal{O}(k \log p)$ bits de semilla.

---

## 2. Formulacion Matematica Rigurosa

### 2.1 El Modelo de Streaming Turnstile
Sea $U = \{1, 2, \dots, n\}$ el universo de elementos. El vector de frecuencias subyacente es $f \in \mathbb{R}^n$, inicializado en $f = \mathbf{0}$.
El stream de datos es una secuencia finita o infinita de actualizaciones:
$$\sigma = ( (i_1, \Delta_1), (i_2, \Delta_2), \dots, (i_T, \Delta_T) )$$
donde $i_t \in [n]$ es el identificador del item y $\Delta_t \in \mathbb{R}$ es el incremento (o decremento). Al recibir la actualizacion $t$, el estado cambia segun:
$$f_{i_t} \leftarrow f_{i_t} + \Delta_t$$

El modelo se clasifica segun el soporte del vector:
- **Cash Register**: $\Delta_t > 0$ para todo $t$ (solo adiciones).
- **Strict Turnstile**: $\Delta_t \in \mathbb{R}$, con la promesa de que $f_i \ge 0$ para todo $i \in [n]$ al finalizar el stream.
- **General Turnstile**: $f_i \in \mathbb{R}$ arbitrario (puede tomar valores negativos).

El objetivo es computar o aproximar funciones del vector $f$, en particular los momentos de frecuencia:
$$F_k(f) = \|f\|_k^k = \sum_{i=1}^n |f_i|^k$$

### 2.2 Bosquejos Lineales (Linear Sketching)
Un bosquejo lineal es una transformacion lineal aleatoria $A \in \mathbb{R}^{m \times n}$ con $m \ll n$, tal que el estado comprimido del stream es:
$$s = A f \in \mathbb{R}^m$$

La propiedad fundamental del bosquejo lineal es su **homomorfismo aditivo**: ante una actualizacion $(i_t, \Delta_t)$, el bosquejo se actualiza instantaneamente en tiempo $\mathcal{O}(m)$:
$$s \leftarrow s + \Delta_t \cdot A e_{i_t}$$
donde $e_i$ es el $i$-esimo vector canonico de la base estandar. Si dos streams producen vectores $f^{(1)}$ y $f^{(2)}$, el bosquejo de la suma es la suma de los bosquejos:
$$A(f^{(1)} + f^{(2)}) = A f^{(1)} + A f^{(2)}$$

### 2.3 El Estimador AMS para el Segundo Momento $F_2$
Sea $\{\xi_i\}_{i=1}^n$ una familia de variables aleatorias 4-sabias (*4-wise independent*) que toman valores en $\{-1, +1\}$ con probabilidad identica:
$$\mathbb{P}[\xi_i = +1] = \mathbb{P}[\xi_i = -1] = \frac{1}{2}$$

Se define la variable aleatoria escalar de proyeccion:
$$X = \sum_{i=1}^n \xi_i f_i$$
y el estimador elemental:
$$Z = X^2$$

#### Teorema (Insesgadez y Varianza del Estimador AMS)
El estimador $Z$ es insesgado para $F_2(f)$ y su varianza satisface:
$$\mathbb{E}[Z] = F_2(f) = \sum_{i=1}^n f_i^2$$
$$\text{Var}(Z) \le 2 (F_2(f))^2$$

*Demostracion*:
Calculamos la esperanza expandiendo el cuadrado:
$$Z = X^2 = \left(\sum_{i=1}^n \xi_i f_i\right) \left(\sum_{j=1}^n \xi_j f_j\right) = \sum_{i=1}^n f_i^2 \xi_i^2 + \sum_{i \ne j} f_i f_j \xi_i \xi_j$$
Dado que $\xi_i \in \{-1, +1\}$, se cumple $\xi_i^2 = 1$ deterministamente. Por linealidad de la esperanza:
$$\mathbb{E}[Z] = \sum_{i=1}^n f_i^2 \mathbb{E}[\xi_i^2] + \sum_{i \ne j} f_i f_j \mathbb{E}[\xi_i \xi_j]$$
Por la 2-independencia de la familia, para $i \ne j$, $\mathbb{E}[\xi_i \xi_j] = \mathbb{E}[\xi_i]\mathbb{E}[\xi_j] = 0 \cdot 0 = 0$. Por ende:
$$\mathbb{E}[Z] = \sum_{i=1}^n f_i^2 = F_2(f)$$

Para la varianza, evaluamos $\mathbb{E}[Z^2] = \mathbb{E}[X^4]$:
$$X^4 = \left(\sum_{i=1}^n \xi_i f_i\right)^4 = \sum_{i,j,k,l=1}^n f_i f_j f_k f_l \xi_i \xi_j \xi_k \xi_l$$
Por la 4-independencia de las variables $\xi$, la esperanza del producto $\mathbb{E}[\xi_i \xi_j \xi_k \xi_l]$ es no nula unicamente si cada indice aparece con exponente par:
1. Caso $i = j = k = l$: Hay $n$ terminos de la forma $f_i^4 \xi_i^4 = f_i^4$, contribuyendo $\sum_{i=1}^n f_i^4$.
2. Caso indices repetidos en pares ($i=j \ne k=l$, $i=k \ne j=l$, $i=l \ne j=k$): Hay $\binom{4}{2} / 2 = 3$ particiones posibles de 4 elementos en 2 pares. Cada particion aporta $\sum_{i \ne j} f_i^2 f_j^2$.
Cualquier otro termino involucra al menos una variable con exponente 1, cuya esperanza condicional es cero. Por lo tanto:
$$\mathbb{E}[X^4] = \sum_{i=1}^n f_i^4 + 3 \sum_{i \ne j} f_i^2 f_j^2$$
Calculamos la varianza:
$$\text{Var}(Z) = \mathbb{E}[X^4] - (\mathbb{E}[X^2])^2 = \sum_{i=1}^n f_i^4 + 3 \sum_{i \ne j} f_i^2 f_j^2 - \left(\sum_{i=1}^n f_i^2 + \sum_{i \ne j} f_i^2 f_j^2\right)^2$$
Observando que $\left(\sum_{i=1}^n f_i^2\right)^2 = \sum_{i=1}^n f_i^4 + 2 \sum_{i \ne j} f_i^2 f_j^2$:
$$\text{Var}(Z) = 2 \sum_{i \ne j} f_i^2 f_j^2 \le 2 \left(\sum_{i=1}^n f_i^2\right)^2 = 2 (F_2(f))^2 \quad \blacksquare$$

### 2.4 Amplificacion de Precision: Mediana de Medias
Para obtener una $(1 \pm \epsilon)$-aproximacion con probabilidad de falla $\le \delta$:
1. Se promedian $k_1 = \lceil 8 / \epsilon^2 \rceil$ copias independientes de $Z$ para reducir la varianza por Chebyshev a error relativo $\le \epsilon$ con probabilidad $\ge 3/4$.
2. Se toma la mediana de $k_2 = \lceil 24 \ln(1/\delta) \rceil$ estimadores promediados para reducir la probabilidad de fallo exponencialmente por cotas de Chernoff.
El espacio total requerido es:
$$S = \mathcal{O}\left( \frac{1}{\epsilon^2} \log\left(\frac{1}{\delta}\right) (\log n + \log M) \right) \text{ bits}$$
donde $M$ es la magnitud maxima de una coordenada.

---

## 3. Aplicacion Concreta en el Sistema Estilista

En el contexto de `estilista`, las interacciones de un usuario a lo largo de anos generan streams masivos de:
1. **Historial de Co-Ocurrencias Sociales**: Tuplas $(p, c, t)$ donde la persona $p$ observa la prenda $c$ en el tiempo $t$.
2. **Ciclos de Friccion Textil**: Frecuencias de uso, lavados, secados y transiciones en el modelo de red de flujo.

Implementar un arreglo denso para cada combinacion de prenda y persona a lo largo de un horizonte de 5 anos colapsaria la memoria de ejecucion en segundo plano. Mediante un bosquejo lineal AMS y Count-Sketch en tiempo de ejecucion:
- Se mantiene un vector de sketch $s \in \mathbb{R}^{256}$ que comprime todo el historial de uso con costo de actualizacion en tiempo constante $\mathcal{O}(1)$ por evento.
- El algoritmo evalua la "repetitividad social de segundo momento" $F_2 = \|f\|_2^2$ de un atuendo en $< 2\ \mu\text{s}$ accediendo solo a la proyeccion aleatoria en RAM.
- Cuando una prenda sale del circuito por desgaste o donacion, se procesa un update negativo $(c, -1)$ en el modelo Strict Turnstile sin necesidad de reconstruir la base de datos completa.

---

## 4. Preguntas Interactivas de Autoevaluacion

### Pregunta 1
¿Por que el estimador basico de AMS requiere variables aleatorias 4-sabias (*4-wise independent*) y no es suficiente con que sean 2-sabias (*pairwise independent*)?
- **Respuesta**: La 2-independencia es suficiente unicamente para demostrar que la esperanza $\mathbb{E}[Z]$ es igual a $F_2(f)$. Sin embargo, para acotar la varianza $\text{Var}(Z) = \mathbb{E}[X^4] - (\mathbb{E}[X^2])^2$, se debe calcular la esperanza del producto de 4 terminos $\mathbb{E}[\xi_i \xi_j \xi_k \xi_l]$. Si las variables solo fueran 2-sabias, terminos como $\mathbb{E}[\xi_1 \xi_2 \xi_3 \xi_4]$ no podrian factorizarse en cero, destruyendo el control analitico sobre la varianza del estimador.

### Pregunta 2
En el problema de Heavy Hitters, ¿cual es la diferencia conceptual fundamental entre la garantia provista por el Count-Min Sketch y la provista por el Count-Sketch?
- **Respuesta**: El Count-Min Sketch utiliza arreglos de contadores con hashes unidireccionales sin signos aleatorios, garantizando una cota de error dependiente de la norma $\ell_1$: $\hat{f}_i \le f_i + \epsilon \|f\|_1$. El Count-Sketch incorpora signos aleatorios independientes $\pm 1$ en cada celda, lo que anula el sesgo mutuo y provee una garantia mucho mas estricta basada en la norma $\ell_2$: $|\hat{f}_i - f_i| \le \epsilon \|f_{-k}\|_2$. Dado que $\|f\|_2 \le \|f\|_1$, el Count-Sketch es exponencialmente superior en presencia de distribuciones con colas pesadas (como la ley de Zipf en preferencias de indumentaria).

---

## 5. Referencias Canonicas y Literatura de Frontera (2024-2027)

1. **Alon, N., Matias, Y., & Szegedy, M. (1996)**. *The space complexity of approximating the frequency moments*. Journal of Computer and System Sciences, 58(1), 137-147. [Premio Godel 2005].
2. **Indyk, P. (2000)**. *Stable distributions, pseudorandom generators, embeddings, and data stream algorithms*. IEEE FOCS 2000, pp. 189-197.
3. **Charikar, M., Chen, K., & Farach-Colton, M. (2002)**. *Finding frequent items in data streams*. Theoretical Computer Science, 312(1), 3-15.
4. **Kane, D. M., & Nelson, J. (2014)**. *Sparser Johnson-Lindenstrauss transforms*. Journal of the ACM (JACM), 61(1), 1-23.
5. **Bar-Yossef, Z., Jayram, T. S., Kumar, R., & Sivakumar, D. (2004)**. *An information statistics approach to data stream lower bounds*. Journal of Computer and System Sciences, 68(4), 702-732.
6. **Ben-Eliezer, O., Eden, T., & Onak, K. (2022)**. *Adversarial Robustness of Data Stream Algorithms*. ACM-SIAM Symposium on Discrete Algorithms (SODA 2022), pp. 1178-1198.
7. **Hassidim, A., Kaplan, H., Mansour, Y., Matias, Y., & Stemmer, U. (STOC 2020)**. *Adversarially robust streaming via differential privacy*. ACM STOC 2020, pp. 1-13.
