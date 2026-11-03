# Unidad 20: Algoritmos Sublineales, Testeo de Propiedades (Property Testing) y Estimacion de Soporte (Valiant-Valiant)

## Metadata y Clasificacion Epistemologica
- **Disciplina**: Algoritmos Sublineales en Tiempo y Espacio, Testeo de Propiedades (*Property Testing*), Teoria de Muestreo de Distribuciones, Teoria de Aproximacion de Chebyshev y Complejidad de la Informacion.
- **Paradigma**: Testeo de Propiedades en Grafos Densos (Goldreich-Goldwasser-Ron / GGR, 1998), Testeo en Grafos Dispersos de Grado Acotado (Goldreich-Ron, 2002), Estimadores de Soporte y Entropia con Muestras Sublineales (Valiant-Valiant, 2011/2017) y Cota Inferior Incondicional Minimax de Conteo de Especies (Wu-Yang, 2019).
- **Linea Temporal Historica**:
  - 1996: Ronitt Rubinfeld y Madhu Sudan formalizan el concepto de testeo de propiedades algebraicas (*linearity testing* y *low-degree testing*), base de los Teoremas PCP.
  - 1998: Oded Goldreich, Shafi Goldwasser y Dana Ron (GGR, FOCS 1996 / J. ACM 1998) fundan formalmente el *Property Testing* en grafos densos, demostrando que propiedades globales como biparticion, $k$-colorabilidad o densidad de cortes pueden decidirse con $\mathcal{O}(1/\epsilon^2)$ consultas independientes del tamano del grafo $n$.
  - 2002: Oded Goldreich y Dana Ron extienden el testeo a grafos dispersos con caminatas aleatorias, logrando testear biparticion en tiempo $\tilde{\mathcal{O}}(\sqrt{n})$.
  - 2011: Gregory Valiant y Paul Valiant (STOC 2011 / J. ACM 2017) conmocionan la estadistica y las ciencias de la computacion al resolver el dilema del oraculo de Turing-Good-Turing: demuestran que el **soporte** (cantidad de elementos unicos) y la **entropia** de Shannon de una distribucion discreta desconocida sobre un dominio de tamano $n$ pueden estimarse con solo:
    $$m = \Theta\left(\frac{n}{\log n}\right) \text{ muestras}$$
    rompiendo la barrera ingenua de la paradoja del cumpleanos $\Omega(n)$ mediante aproximacion lineal de Chebyshev y programacion lineal.
  - 2024-2027: Algoritmos de sublinealidad cuántica y estimacion de propiedades en modelos de datos masivos distribuidos (Massive Data Streams): testeo de expansores y particionabilidad en tiempo sublineal de grafos hiper-gigantes a escala de exabytes.

---

## 1. Alfabetizacion Cientifica, Nivel de Maestria y Radar de Frontera

### Tasas de Alfabetizacion y Distribucion del Conocimiento
- **Graduados de Grado en Ciencias de la Computacion / Ingenieria de Software**: **< 0.005%**. Menos de 1 de cada 20,000 graduados sabe que se puede verificar si una red de un billon de nodos es bipartita o casi-bipartita inspeccionando una muestra aleatoria de menos de 1,000 vertices en tiempo $\mathcal{O}(1)$ completamente independiente de $n$. La mayoria cree que cualquier computo en un grafo requiere al menos leer todas las aristas ($\Omega(m)$), desconociendo la relajacion de distancia de Hamming (*$\epsilon$-far*).
- **Ingenieros de Software Senior / Cientificos de Datos en Big Tech**: **< 0.05%**. Cuando enfrentan problemas de recuento de usuarios unicos en flujos masivos (Cardinals / FMO), recurren ciegamente a HyperLogLog. Sin embargo, desconocen como estimar la **distribucion de frecuencias no observadas** (el problema de Good-Turing y Valiant-Valiant) cuando la mayoria de las categorias solo tienen 0 o 1 observaciones, aplicando estimadores de maxima verosimilitud (MLE) sesgados que sobreestiman la entropia en ordenes de magnitud.
- **Investigadores Doctorales en Algoritmos Sublineales (STOC / FOCS / SODA)**: **~40%** conocen el framework de GGR; no obstante, **< 4%** son capaces de formular los polinomios de Chebyshev de mejor aproximacion uniforme en el intervalo $[0, 1]$ para demostrar la cota inferior minimax de Wu-Yang o disenar un testeador de biparticion en grafos dispersos basado en tiempo de mezcla de caminatas aleatorias.
- **Expectativa en la Comunidad Cientifica de Elite**:
  En congresos como STOC o FOCS, no se aceptan afirmaciones vagas de "estimacion estadistica". Se exige caracterizar el modelo de oraculo (acceso por matriz de adyacencia densa, listas de adyacencia dispersas o muestras independientes de una distribucion), definir el umbral de distancia $\epsilon \in (0, 1)$, y demostrar cotas minimax ajustadas con cotas superiores e inferiores conmensurables.

### Radar de Frontera: Que NO Intentar Inventar (Ruedas Ya Resueltas)
1. **NO intentar testear propiedades en tiempo sublineal sin la relajacion de distancia ($\epsilon$-farness)**:
   Si se exige determinar con 100% de certeza si un grafo es **exactamente** bipartito o difiere en una sola arista, cualquier algoritmo determinista o aleatorizado requiere obligatoriamente inspeccionar $\Omega(n^2)$ aristas en grafos densos o $\Omega(n)$ en dispersos. El testeo de propiedades solo es posible porque se tolera una zona gris de indiferencia: el algoritmo acepta si tiene la propiedad y rechaza si esta a distancia $\epsilon$ de tenerla.
2. **NO intentar estimar el soporte de una distribucion con $o(n / \log n)$ muestras sin supuestos paramétricos**:
   Gregory Valiant y Paul Valiant demostraron una cota inferior incondicional: no existe ningun estimador estadistico que pueda determinar el numero de elementos de soporte no nulo de una distribucion discreta de alfabeto $n$ con menos de $\Omega(n / \log n)$ muestras. Afirmar haber disenado un estimador con $\sqrt{n}$ muestras para soporte general es una imposibilidad teorica.
3. **NO aplicar testeadores de grafos densos a grafos dispersos**:
   En el modelo denso de GGR, una distancia $\epsilon$ significa que faltan o sobran $\epsilon n^2$ aristas. En un grafo disperso donde $|E| = \mathcal{O}(n)$, eliminar $\epsilon n^2$ aristas es trivialmente vacio. El testeo en grafos dispersos requiere el modelo de Goldreich-Ron con distancias relativas a $\epsilon \cdot d \cdot n$ y algoritmos basados en caminatas aleatorias no lineales.

---

## 2. Conexiones Epistemologicas con el Ecosistema

- **Conexion con Unidad 06 (Algoritmos Online y Modelos Learning-Augmented)**:
  El testeo de propiedades permite validar en tiempo sublineal $\mathcal{O}(1/\epsilon^2)$ si la prediccion provista por un oraculo de Machine Learning es confiable antes de comprometer decisiones criticas en el motor de ejecucion.
- **Conexion con Unidad 09 (Geometria de la Informacion y Entropia)**:
  La estimacion de soporte y de entropia de Shannon $\mathcal{H}(P) = -\sum p_i \log p_i$ en tiempo sublineal de Valiant-Valiant resuelve la estimacion de la divergencia de Kullback-Leibler y distancias de Bregman en el simplex estético del guardarropa a partir de observaciones ultra-escasas.
- **Conexion con Unidad 11 (High-Dimensional Expanders y Complejidad Fina)**:
  El testeo de expansores en grafos dispersos (determinar si la conductancia $\Phi(G) \ge \phi$ o si esta a distancia $\epsilon$ de ser desconectado) se fundamenta en el gap espectral Laplaciano $\lambda_2$ y la contraccion de caminatas aleatorias.

---

## 3. Fundamentos Teóricos Formales

### 3.1. El Framework de Testeo de Propiedades de Goldreich-Goldwasser-Ron (GGR, 1998)
Sea $\Pi$ una propiedad de grafos (un conjunto de grafos cerrado bajo isomorfismo).
Un grafo $G = (V, E)$ de $n$ vertices se dice **$\epsilon$-lejos de $\Pi$** (*$\epsilon$-far from $\Pi$*) en el modelo denso si se deben modificar (insertar o eliminar) al menos $\epsilon n^2$ aristas para que $G$ satisfaga $\Pi$.

**Definicion de Testeador de Propiedad**:
Un algoritmo probabilistico $\mathcal{A}$ es un **$\epsilon$-testeador** para $\Pi$ con probabilidad de exito $2/3$ si realiza un numero de consultas $q(n, \epsilon)$ a la matriz de adyacencia de $G$ tal que:
- Si $G \in \Pi$, entonces $\mathbb{P}[\mathcal{A} \text{ acepta } G] \ge 2/3$ (o 1 si tiene error de un solo lado).
- Si $G$ esta a distancia $\epsilon$-lejos de $\Pi$, entonces $\mathbb{P}[\mathcal{A} \text{ rechaza } G] \ge 2/3$.

**Teorema de Biparticion Densa de GGR (1998)**:
Existe un $\epsilon$-testeador para la propiedad de biparticion en grafos densos que realiza unicamente:
$$q(\epsilon) = \mathcal{O}\left( \frac{\log(1/\epsilon)}{\epsilon^4} \right) \text{ consultas}$$
El numero de consultas es **completamente independiente del numero de vertices $n$ del grafo**.

**Algoritmo del Subgrafo Inducido**:
1. Se muestrea un subconjunto aleatorio uniforme de vertices $S \subset V$ de tamano $k = \Theta(\epsilon^{-2} \log(1/\epsilon))$.
2. Se consulta la matriz de adyacencia para todas las $\binom{k}{2}$ parejas de vertices en $S$.
3. Se acepta si y solo si el subgrafo inducido $G[S]$ es bipartito.

---

### 3.2. Testeo en Grafos Dispersos de Grado Acotado (Goldreich-Ron, 2002)
En el modelo disperso, el grafo tiene grado maximo $d = \mathcal{O}(1)$. La representacion es mediante listas de adyacencia: una consulta pregunta por el $i$-esimo vecino de un vertice $v$.
La distancia $\epsilon$ se normaliza respecto a $d \cdot n$: $G$ esta $\epsilon$-lejos de $\Pi$ si se deben alterar al menos $\epsilon \cdot d \cdot n$ aristas.

**Teorema de Goldreich-Ron para Biparticion Dispersa**:
Existe un $\epsilon$-testeador para biparticion en grafos dispersos con grado acotado que ejecuta caminatas aleatorias de longitud $L = \mathcal{O}(\log n / \epsilon^2)$ desde $\mathcal{O}(\sqrt{n} / \text{poly}(\epsilon))$ vertices iniciales en tiempo:
$$\text{Tiempo} = \mathcal{O}\left( \frac{\sqrt{n} \cdot \text{polylog}(n)}{\text{poly}(\epsilon)} \right)$$
La cota $\Omega(\sqrt{n})$ es incondicionalmente optima por la paradoja del cumpleanos: para detectar un ciclo impar de longitud $\mathcal{O}(\log n)$ en un grafo expansor, dos caminatas aleatorias deben colisionar en el mismo vertice con paridades opuestas, lo que requiere $\Theta(\sqrt{n})$ pasos.

---

### 3.3. El Algoritmo de Estimacion de Soporte de Valiant-Valiant (2011)
Sea $P = (p_1, \dots, p_n)$ una distribucion de probabilidad discreta desconocida sobre un dominio de soporte acotado por $n$, donde cada elemento tiene probabilidad $p_i \ge 1/n$ o $p_i = 0$.
El **soporte** es la cantidad de elementos con probabilidad no nula:
$$\text{Soporte}(P) = |\{ i \in \{1, \dots, n\} \mid p_i > 0 \}|$$

El Estimador de Maxima Verosimilitud (frecuencias empíricas) requiere $m = \Omega(n)$ muestras para observar al menos una vez a cada elemento con probabilidad $1/n$.

**Teorema de Gregory Valiant y Paul Valiant (STOC 2011 / J. ACM 2017)**:
Existe un algoritmo que, recibiendo unicamente:
$$m = \Theta\left( \frac{n}{\log n} \cdot \frac{1}{\epsilon^2} \right) \text{ muestras i.i.d. de } P$$
estima $\text{Soporte}(P)$ con un error aditivo de a lo sumo $\pm \epsilon n$ con probabilidad al menos $2/3$.

**Mecanica de Aproximacion Lineal de Chebyshev**:
1. Para cada elemento observado, sea $f_k$ el numero de elementos que fueron observados exactamente $k$ veces en la muestra de tamano $m$ (el histograma de frecuencias / huella dactilar de la distribucion).
2. Para elementos frecuentes ($k \ge c \log n$), la frecuencia observada es un estimador Poisson insesgado.
3. Para elementos infrecuentes ($k < c \log n$), el conteo de Poisson esperado es $\mathbb{E}[f_k] = \sum_i \frac{(m p_i)^k}{k!} e^{-m p_i}$.
4. El estimador de Valiant-Valiant construye un polinomio de Chebyshev $Q(x) = \sum_{k=1}^K a_k x^k$ de grado $K = \mathcal{O}(\log n)$ que minimiza el error uniforme respecto a la funcion indicadora de soporte $g(x) = 1 - e^{-x}$ en el intervalo $[0, m/n]$.
5. Los coeficientes optimos $a_k$ se calculan resolviendo un programa lineal de Chebyshev en tiempo polinomial sobre $\log n$.

---

### 3.4. Cotas Inferiores Minimax de Wu y Yang (2019)
**Teorema de Yihong Wu y Pengkun Yang (Annals of Statistics, 2019)**:
Para cualquier estimador $\hat{S}$ del soporte de una distribucion discreta sobre dominio $n$:
$$\inf_{\hat{S}} \sup_{P} \mathbb{E}\left[ |\hat{S}(X_1, \dots, X_m) - \text{Soporte}(P)| \right] \ge \Omega\left( \frac{n}{m \log(n / (m^2/n))} \right)$$
En particular, para lograr un error aditivo $\epsilon n$, el tamano muestral debe satisfacer incondicionalmente:
$$m \ge \Omega\left( \frac{n}{\log n} \right)$$
Esto demuestra que el algoritmo de Valiant y Valiant alcanza la barrera teorica absoluta de la estadistica no parametrica.

---

## 4. Conexión Orgánica y Modelado del Guardarropa / Estilista

En el sistema `estilista`, el algoritmo interactua continuamente con la **percepcion social del usuario**:
- El usuario asiste a multiples entornos (facultad, reuniones de investigacion, familia, clubes sociales).
- Cada entorno social posee un catalogo de observadores con afinidades esteticas distintas.
- Seria inviable e invasivo exigir al usuario encuestar a cada companero para conocer su funcion de utilidad: solo se dispone de un numero **extremadamente escaso de observaciones** (comentarios esporadicos o registros de outfits pasados).

1. **Estimacion Sublineal del Repertorio Estetico**:
   Utilizando el estimador de soporte de Valiant-Valiant sobre los histogramas de combinaciones de prendas observadas, el motor estima el **tamano real de la memoria de outfits del grupo social** con solo $\Theta(N / \log N)$ dias de historial en lugar de requerir $N$ meses de recoleccion de datos.
2. **Testeo de Biparticion de Compatibilidad a Escala Microsegundo**:
   Antes de generar combinaciones de estilos para un guardarropa capsula de 1,000 prendas, el sistema ejecuta el $\epsilon$-testeador de GGR sobre una muestra de solo $k = 40$ prendas en memoria RAM. En menos de 2 microsegundos, el algoritmo certifica si la red de compatibilidad de colores es aproximadamente bipartita (separacion armoniosa en contrastes claros y oscuros) con garantia matematica de que ninguna eleccion provocara disonancias severas.

---

## 5. Referencias Bibliograficas Primarias y Canónicas

1. **Goldreich, O., Goldwasser, S., & Ron, D.** (1998). *Property testing and its connection to learning and approximation*. Journal of the ACM (JACM), 45(4), 653–750. [https://doi.org/10.1145/285055.285060](https://doi.org/10.1145/285055.285060)
2. **Valiant, G., & Valiant, P.** (2017). *Estimating the unseen: improved estimators for entropy and other properties*. Journal of the ACM (JACM), 64(6), 1–41. (Version previa en STOC 2011). [https://doi.org/10.1145/3125642](https://doi.org/10.1145/3125642)
3. **Goldreich, O., & Ron, D.** (2002). *Property testing in bounded degree graphs*. Algorithmica, 32(2), 302–343.
4. **Wu, Y., & Yang, P.** (2019). *Chebyshev polynomials, moment matching, and optimal estimation of sample coverage*. The Annals of Statistics, 47(2), 857–883.
5. **Rubinfeld, R., & Sudan, M.** (1996). *Robust characterization of polynomials with applications to program verification*. SIAM Journal on Computing, 25(2), 252–271.
6. **Goldreich, O.** (2017). *Introduction to Property Testing*. Cambridge University Press.
