# Guia de Ejercicios y Problemas de Frontera: Prediccion Conforme y Control de Riesgo

> **Programa Doctoral de Teoria y Diseno de Algoritmos**  
> **Unidad 21**: Algoritmos Conformes, Inferencia Sin Distribucion (Distribution-Free) y Validez Finitaria  
> **Destinatario**: Lucio Romero Mascaro  
> **Objetivo**: Resolver en cuadernillo de trabajo los 17 problemas graduados, desde el calculo directo de cuantiles de calibracion hasta las barreras de imposibilidad condicional y martingalas de frontera absoluta (Nivel 6).

---

## Nivel 0: Calentamiento Conceptual y Mecanica de Calculo Directo

### Ejercicio 01: Calculo Directo de Cuantil de Calibracion Finitario
Sea una muestra de calibracion de tamano $n = 9$ con puntajes de no-conformidad ordenados:
$$S = (0.12, \; 0.25, \; 0.38, \; 0.44, \; 0.51, \; 0.63, \; 0.77, \; 0.89, \; 1.05).$$
Se desea construir una region conformal con nivel de confianza nominal $1 - \alpha = 0.80$ ($\alpha = 0.20$).
1. Determine el indice $k^*$ correspondiente al cuantil calibrado $S_{(k^*)}$.
2. Calcule el valor del umbral $\hat{q}$ y verifique la cota de cobertura teorica exacta.

#### Solucion
1. **Determinacion del Indice**:
   La formula del cuantil corregido por la probabilidad del punto de prueba es:
   $$k^* = \lceil (n + 1)(1 - \alpha) \rceil = \lceil (9 + 1)(1 - 0.20) \rceil = \lceil 10 \times 0.80 \rceil = \lceil 8.0 \rceil = 8.$$
2. **Valor del Umbral**:
   El elemento en la posicion 8 del vector ordenado es:
   $$\hat{q} = S_{(8)} = 0.89.$$
   La garantia de cobertura exacta finitaria establece que:
   $$\mathbb{P}(Y_{\text{test}} \in \Gamma_{0.20}(X_{\text{test}})) = \frac{k^*}{n + 1} = \frac{8}{10} = 0.80.$$
   Cualquier valor de prueba cuyo puntaje $s(X, y) \le 0.89$ sera incluido en la region de prediccion.

---

## Nivel 1: Modelado Formal de Instancias Concretas

### Ejercicio 02: Banda de Confort Termico Conformalizada para el Estilista
El pronostico meteorologico informa que manana la temperatura maxima estimada sera $\hat{T}_{\max} = 22.0^\circ\text{C}$.
Un historial reciente de $n = 99$ dias arrojo puntajes de residuo absoluto $R_i = |T_{\max, i} - \hat{T}_{\max, i}|$, cuyo cuantil ordenado en la posicion $\lceil (99 + 1)(1 - 0.05) \rceil = \lceil 100 \times 0.95 \rceil = 95$ es $\hat{q}_{0.05} = 2.4^\circ\text{C}$.
1. Modele la region de confianza conformal para la temperatura de manana al nivel $95\%$.
2. Formule la restriccion formal que debe satisfacer un atuendo $O$ para considerarse termicamente factible frente a todo el intervalo conformal.

#### Solucion
1. **Region Conformal de Temperatura**:
   El puntaje de no-conformidad es $s(x, y) = |y - \hat{\mu}(x)|$. El conjunto conformal es:
   $$\Gamma_{0.05}(x) = \{y \in \mathbb{R} : |y - 22.0| \le 2.4\} = [22.0 - 2.4, \; 22.0 + 2.4] = [19.6^\circ\text{C}, \; 24.4^\circ\text{C}].$$
   Sin supuestos gaussianos ni de simetria sobre los errores del clima, la probabilidad frecuentista exacta de que la temperatura real caiga en $[19.6, 24.4]$ es de al menos el $95\%$.
2. **Restriccion de Factibilidad del Atuendo**:
   Sea $[T_{\text{min\_confort}}(O), T_{\text{max\_confort}}(O)]$ el rango de confort termico del conjunto de prendas $O$. El atuendo es admisible si y solo si contiene completamente a la banda conformal:
   $$\Gamma_{0.05}(x) \subseteq [T_{\text{min\_confort}}(O), T_{\text{max\_confort}}(O)] \iff T_{\text{min\_confort}}(O) \le 19.6 \quad \land \quad T_{\text{max\_confort}}(O) \ge 24.4.$$

---

## Nivel 2: Construccion Algoritmica e Invariantes Inductivos

### Ejercicio 03: Invariante de Simetria bajo Permutaciones
Demuestre formalmente que si el vector de puntajes $(S_1, \dots, S_n, S_{n+1})$ es intercambiable y casi seguramente continuo, la probabilidad de que $S_{n+1}$ ocupe cualquier rango especifico $r \in \{1, \dots, n+1\}$ es exactamente $\frac{1}{n+1}$, independientemente de las dependencias no lineales entre $X$ e $Y$.

#### Solucion
Sea $\Pi$ una permutacion aleatoria uniforme elegida sobre el grupo simetrico $S_{n+1}$, independiente de los puntajes.
Por la definicion de intercambiabilidad, para cualquier conjunto Boreliano $A \subseteq \mathbb{R}^{n+1}$:
$$\mathbb{P}((S_1, \dots, S_{n+1}) \in A) = \mathbb{P}((S_{\pi(1)}, \dots, S_{\pi(n+1)}) \in A), \quad \forall \pi \in S_{n+1}.$$
Dado que las variables son continuas, la probabilidad de empates es cero ($\mathbb{P}(S_i = S_j) = 0$ para todo $i \ne j$).
Existen exactamente $(n+1)!$ ordenamientos estrictos posibles de los $n+1$ elementos.
Por simetria, cada una de las $(n+1)!$ permutaciones es equiprobable.
El numero de permutaciones en las cuales el elemento $S_{n+1}$ ocupa la posicion de rango $r$ (es decir, es mayor que exactamente $r - 1$ elementos) es exactamente $n!$ (las formas de permutar los restantes $n$ elementos).
Por lo tanto:
$$\mathbb{P}(\text{rank}(S_{n+1}) = r) = \frac{n!}{(n + 1)!} = \frac{1}{n + 1}.$$
Dado que esto es valido para todo $r \in \{1, \dots, n+1\}$, la distribucion marginal del rango de prueba es exactamente uniforme discreta sobre $\{1, \dots, n+1\}$. $\blacksquare$

### Ejercicio 04: Construccion de Regresion Cuantilica Conformalizada (CQR)
Disene el algoritmo formal de **Conformalized Quantile Regression (CQR)** (Romano, Patterson, Candès, 2019) para generar intervalos de prediccion de longitud variable adaptativos a la heterocedasticidad local.

#### Solucion
1. **Entrenamiento de Modelos Cuantilicos**:
   Sobre $\mathcal{D}_{\text{train}}$, se entrenan dos modelos de regresion cuantilica mediante la perdida pinball (tick loss): $\hat{q}_{\alpha/2}(x)$ para el cuantil inferior y $\hat{q}_{1 - \alpha/2}(x)$ para el cuantil superior.
2. **Puntaje de No-Conformidad**:
   Para cada punto de calibracion $(X_i, Y_i) \in \mathcal{D}_{\text{calib}}$, se calcula la distancia firmada hacia afuera del intervalo tentativo:
   $$E_i = \max\left( \hat{q}_{\alpha/2}(X_i) - Y_i, \; Y_i - \hat{q}_{1 - \alpha/2}(X_i) \right).$$
   Si $Y_i$ cae dentro del intervalo cuantilico, $E_i < 0$; si cae afuera, $E_i > 0$.
3. **Calibracion de Cuantil**:
   Se calcula el cuantil corregido $\hat{Q} = E_{(\lceil (n+1)(1 - \alpha) \rceil)}$.
4. **Conjunto Conformal Final**:
   Para un nuevo $X_{n+1}$:
   $$\Gamma_\alpha(X_{n+1}) = \left[ \hat{q}_{\alpha/2}(X_{n+1}) - \hat{Q}, \; \hat{q}_{1 - \alpha/2}(X_{n+1}) + \hat{Q} \right].$$
   Si $\hat{Q} > 0$, el intervalo se ensancha; si $\hat{Q} < 0$, el intervalo se encoge conservando validez finitaria exacta $1 - \alpha$.

---

## Nivel 3: Diseno Algoritmico No Trivial y Analisis Asintotico Fino

### Ejercicio 05: Prediccion Conformal para Clasificacion Multiclase de Estilos
En el modulo de clasificacion de ocasiones de uso (Formal, Casual, Deportivo, Gala, Hogar), una red neuronal emite probabilidades softmax $\hat{p}(y \mid x)$ para $y \in \mathcal{Y} = \{1, \dots, K\}$.
Disene un algoritmo de prediccion conformal que devuelva un subconjunto de etiquetas $\Gamma_\alpha(x) \subseteq \mathcal{Y}$ de tamano minimo garantizando que la verdadera ocasion de uso este contenida con probabilidad al menos $1 - \alpha$.

#### Solucion
1. **Puntaje de No-Conformidad Adaptativo**:
   Para un par $(x, y)$, ordenamos las clases por probabilidad decreciente: $\hat{p}(\pi_1 \mid x) \ge \dots \ge \hat{p}(\pi_K \mid x)$.
   El puntaje es la suma acumulada de probabilidades hasta alcanzar la verdadera clase $y$:
   $$s(x, y) = \sum_{j=1}^k \hat{p}(\pi_j \mid x), \quad \text{donde } \pi_k = y.$$
   Pares faciles y confiables tienen $s(x, y)$ muy cercano a 0 (o $\hat{p}(y \mid x)$ alto); pares ambiguos requieren acumular mas masa de probabilidad.
2. **Umbral de Calibracion**:
   Se evalua $S_i = s(X_i, Y_i)$ para $i = 1, \dots, n$ y se obtiene $\hat{q} = S_{(\lceil (n+1)(1 - \alpha) \rceil)}$.
3. **Construccion del Conjunto de Prediccion**:
   Para un punto de prueba $X_{\text{test}}$, se agregan etiquetas en orden descendente de probabilidad hasta que la probabilidad acumulada supere $\hat{q}$:
   $$\Gamma_\alpha(X_{\text{test}}) = \{\pi_1, \dots, \pi_m\} \quad \text{tal que } m = \min \left\{ k : \sum_{j=1}^k \hat{p}(\pi_j \mid X_{\text{test}}) \ge \hat{q} \right\}.$$
   Por el Teorema Fundamental de Vovk, $\mathbb{P}(Y_{\text{test}} \in \Gamma_\alpha(X_{\text{test}})) \ge 1 - \alpha$.

### Ejercicio 06: Optimizacion de Eficiencia y Diametro Minimo
Demuestre que la seleccion del puntaje de no-conformidad no altera la validez de la cobertura $1 - \alpha$, pero determina enteramente la **eficiencia** (tamano esperado $|\Gamma_\alpha(X)|$).
Formule el problema de optimizar la funcion de puntuacion $s_\theta(x, y)$ parametrizada por $\theta$ para minimizar la longitud esperada $\mathbb{E}[\text{diam}(\Gamma_\alpha(X))]$ sujeto a cobertura valida.

#### Solucion
Cualquier funcion medible $s: \mathcal{X} \times \mathcal{Y} \to \mathbb{R}$ produce un predictor con cobertura valida $1 - \alpha$ debido a la intercambiabilidad de los rangos.
La eficiencia se define como:
$$\mathcal{E}(s) = \mathbb{E}_{X \sim \mathcal{P}_X} [\text{Lebesgue}(\Gamma_\alpha(X))].$$
Bajo el predictor de intervalos $\Gamma(X) = [\hat{\mu}(X) - \hat{q}, \hat{\mu}(X) + \hat{q}]$, el diametro es identicamente $2\hat{q}$.
Para funciones heterocedasticas $\Gamma(X) = [\hat{q}_{\alpha/2}(X) - \hat{Q}, \hat{q}_{1 - \alpha/2}(X) + \hat{Q}]$, la longitud es:
$$\text{diam}(\Gamma(X)) = \hat{q}_{1 - \alpha/2}(X) - \hat{q}_{\alpha/2}(X) + 2\hat{Q}.$$
El problema de optimizacion consiste en entrenar el predictor base (red neuronal o random forest) minimizando la funcion de perdida cuantilica regularizada:
$$\min_\theta \frac{1}{|\mathcal{D}_{\text{train}}|} \sum_{i} \rho_\alpha(Y_i - f_\theta(X_i)) + \lambda \mathbb{E}[\text{longitud}],$$
garantizando que la dispersion de los residuos sea minima y homoscedastica alrededor de cero, lo que minimiza el umbral conformal $\hat{Q}$.

### Ejercicio 07: K-Fold Cross-Conformal Prediction
En guardarropas pequenos donde el numero de registros historicos es limitado ($n < 50$), dividir la muestra en entrenamiento y calibracion (Split Conformal) desperdicia datos valiosos.
Disene el algoritmo de **K-Fold Cross-Conformal Prediction (Vovk 2015)** y demuestre que mantiene validez marginal asintotica con varianza muestral reducida.

#### Solucion
1. **Particion K-Fold**:
   Dividimos la muestra total $\mathcal{D}$ en $K$ bloques disjuntos $\mathcal{D}_1, \dots, \mathcal{D}_K$.
2. **Entrenamiento y Residuos Cruzados**:
   Para cada fold $k \in \{1, \dots, K\}$:
   - Se entrena el modelo $\hat{\mu}_{-k}$ sobre $\mathcal{D} \setminus \mathcal{D}_k$.
   - Para cada $(X_i, Y_i) \in \mathcal{D}_k$, se calcula el residuo out-of-fold: $S_i = s(X_i, Y_i; \hat{\mu}_{-k})$.
3. **Calibracion Conjunta**:
   Para evaluar un punto de prueba $(X_{n+1}, y)$, se calcula su residuo frente a los $K$ modelos entrenados y se agregan los puntajes:
   $$p(y) = \frac{1}{n + 1} \left( 1 + \sum_{i=1}^n \mathbb{I}(S_i < s(X_{n+1}, y; \hat{\mu}_{-(i)})) \right).$$
4. **Conjunto de Prediccion**:
   $$\Gamma_\alpha(X_{n+1}) = \{ y \in \mathcal{Y} : p(y) > \alpha \}.$$
   Este metodo utiliza el $100\%$ de los datos tanto para entrenar como para calibrar, reduciendo el error cuadratico del umbral en un factor $\mathcal{O}(1/K)$.

### Ejercicio 08: Control de Riesgo FWER en Decisio-Making Multi-Prenda
El Estilista recomienda simultaneamente una prenda superior, una inferior y un calzado. Se desea garantizar que la probabilidad de que **al menos una** de las prendas resulte termicamente inadecuada sea menor o igual a $\alpha$ (Family-Wise Error Rate / FWER).
Formule la correccion conformal multivariada mediante la desigualdad de Bonferroni y mediante la region de calibracion de volumen maximo.

#### Solucion
1. **Correccion de Bonferroni**:
   Definimos un nivel de error tolerado $\alpha_c = \frac{\alpha}{m}$ para cada una de las $m = 3$ categorias.
   Construimos las regiones conformales individuales $\Gamma_{\alpha/3}^{(c)}(X)$.
   Por la desigualdad de Boole:
   $$\mathbb{P}\left( \exists c \in \{1, 2, 3\} : Y^{(c)} \notin \Gamma_{\alpha/3}^{(c)}(X) \right) \le \sum_{c=1}^3 \mathbb{P}\left( Y^{(c)} \notin \Gamma_{\alpha/3}^{(c)}(X) \right) \le 3 \cdot \frac{\alpha}{3} = \alpha.$$
2. **Puntaje Conformal Vectorial Simultaneo**:
   Definimos un puntaje multidimensional conjunto:
   $$S_i = \max_{c \in \{1, \dots, m\}} s_c(X_i^{(c)}, Y_i^{(c)}).$$
   Calibramos un unico umbral $\hat{q} = S_{(\lceil (n+1)(1 - \alpha) \rceil)}$.
   El conjunto conjunto es:
   $$\Gamma_\alpha(X) = \prod_{c=1}^m \{y_c : s_c(X_c, y_c) \le \hat{q}\}.$$
   Esta region elude el conservadurismo de Bonferroni explotando las correlaciones positivas naturales entre las prendas del atuendo.

### Ejercicio 09: Predictor Conformal para Conjuntos de Observadores Sociales
Sea $S_t \subseteq \mathcal{P}$ el conjunto de personas que interactuaran con el usuario en el dia $t$.
A partir de una matriz de asistencia historica $A \in \{0, 1\}^{n \times |\mathcal{P}|}$, disene un predictor de conjuntos conformales que devuelva un superconjunto de personas $\hat{S}_t \subseteq \mathcal{P}$ tal que la verdadera asistencia este completamente cubierta: $\mathbb{P}(S_t \subseteq \hat{S}_t) \ge 1 - \alpha$.

#### Solucion
1. **Puntaje de Inclusion**:
   Sea $\hat{\pi}_p(t)$ la probabilidad estimada por un modelo de que la persona $p$ asista en el dia $t$.
   Para un subconjunto de personas sugerido $G \subseteq \mathcal{P}$, definimos la penalidad si alguna persona presente queda excluida:
   $$s(X_i, S_i) = \max_{p \in S_i} (1 - \hat{\pi}_p(i)).$$
   Si todas las personas presentes tienen alta probabilidad estimada, el puntaje es bajo. Si asiste alguien imprevisto con baja probabilidad estimada, el puntaje es alto.
2. **Calibracion**:
   Obtenemos $\hat{q} = S_{(\lceil (n+1)(1 - \alpha) \rceil)}$.
3. **Conjunto Predicho**:
   Para el dia de prueba $t^*$:
   $$\hat{S}_{t^*} = \{ p \in \mathcal{P} : 1 - \hat{\pi}_p(t^*) \le \hat{q} \} = \{ p \in \mathcal{P} : \hat{\pi}_p(t^*) \ge 1 - \hat{q} \}.$$
   Por construccion conformal, la probabilidad de que ninguna persona presente quede fuera de $\hat{S}_{t^*}$ es de al menos $1 - \alpha$.

---

## Nivel 4: Reducciones Sutiles, Analisis Amortizado y Cotas Duales

### Ejercicio 10: Desigualdad DKW y Concentracion de Cobertura Empirica
Sea $\hat{F}_n(s) = \frac{1}{n} \sum_{i=1}^n \mathbb{I}(S_i \le s)$ la funcion de distribucion empirica de los puntajes de calibracion.
Utilice la **Desigualdad de Dvoretzky-Kiefer-Wolfowitz (DKW)** para demostrar que la cobertura condicional en la muestra de calibracion converge uniformemente a $1 - \alpha$ con tasa exponencial $\mathcal{O}(1/\sqrt{n})$.

#### Solucion
La desigualdad DKW (con la constante optima de Massart, 1990) establece que para variables i.i.d. con funcion de distribucion continua $F$:
$$\mathbb{P}\left( \sup_{s \in \mathbb{R}} |\hat{F}_n(s) - F(s)| > \epsilon \right) \le 2 e^{-2 n \epsilon^2}, \quad \forall \epsilon > 0.$$
Sea $s^* = F^{-1}(1 - \alpha)$ el cuantil poblacional teorico y $\hat{q}_n$ el cuantil muestral conformal.
La cobertura condicional en una muestra particular de calibracion $\mathcal{D}_{\text{calib}}$ es una variable aleatoria $C(\mathcal{D}_{\text{calib}}) = \mathbb{P}(Y_{\text{test}} \in \Gamma_\alpha(X_{\text{test}}) \mid \mathcal{D}_{\text{calib}}) = 1 - F(\hat{q}_n)$.
Por la desigualdad DKW:
$$|C(\mathcal{D}_{\text{calib}}) - (1 - \alpha)| = |F(\hat{q}_n) - (1 - \alpha)| \le \sup_{s} |\hat{F}_n(s) - F(s)| + \frac{1}{n+1}.$$
Fijando el lado derecho en $\delta = 2 e^{-2 n \epsilon^2}$, despejamos $\epsilon = \sqrt{\frac{\ln(2/\delta)}{2n}}$.
Por consiguiente, con probabilidad al menos $1 - \delta$ sobre la eleccion de la muestra de calibracion:
$$|C(\mathcal{D}_{\text{calib}}) - (1 - \alpha)| \le \sqrt{\frac{\ln(2/\delta)}{2n}} + \frac{1}{n+1}.$$
Esto demuestra formalmente que la fluctuacion de la cobertura condicional decae como $\mathcal{O}(n^{-1/2})$, certificando que la probabilidad no degenera en instancias finitas moderadas ($n \ge 100$). $\blacksquare$

### Ejercicio 11: Conformal Risk Control con Perdidas No Acotadas
En el control de riesgo conformal (Angelopoulos et al., 2024), se busca garantizar $\mathbb{E}[\ell(Y, \Gamma_\lambda(X))] \le \epsilon$ para una funcion de perdida arbitraria monótona en el umbral $\lambda$.
Demuestre como utilizar la desigualdad de concentracion de Hoeffding o Bernstein para calibrar $\hat{\lambda}$ cuando la perdida esta acotada en $[0, B]$.

#### Solucion
Sea $\ell_i(\lambda) = \ell(Y_i, \Gamma_\lambda(X_i))$ la perdida incurrida en la muestra $i$ bajo el parametro de control $\lambda \in \Lambda$.
El riesgo empirico es $\hat{R}_n(\lambda) = \frac{1}{n} \sum_{i=1}^n \ell_i(\lambda)$.
Dado que $\ell_i(\lambda) \in [0, B]$ son independientes, por la desigualdad de Hoeffding:
$$\mathbb{P}\left( \mathbb{E}[\ell(\lambda)] - \hat{R}_n(\lambda) > t \right) \le \exp\left( - \frac{2 n t^2}{B^2} \right).$$
Fijando el riesgo de violacion en $\delta$:
$$t^*(\delta) = B \sqrt{\frac{\ln(1/\delta)}{2n}}.$$
Definimos la cota superior de confianza para el riesgo:
$$\text{UCB}(\lambda) = \hat{R}_n(\lambda) + B \sqrt{\frac{\ln(1/\delta)}{2n}}.$$
El algoritmo selecciona el umbral mas eficiente que satisface la garantia:
$$\hat{\lambda} = \inf \left\{ \lambda \in \Lambda : \text{UCB}(\lambda) \le \epsilon \right\}.$$
Por construccion:
$$\mathbb{P}\left( \mathbb{E}[\ell(Y, \Gamma_{\hat{\lambda}}(X))] \le \epsilon \right) \ge 1 - \delta.$$
Esto permite controlar formalmente el riesgo de frio o calor extremo del Estilista por debajo de una perdida de disconfort $\epsilon = 0.05$ con confianza del $99\%$. $\blacksquare$

### Ejercicio 12: Adaptive Conformal Inference (ACI) bajo Deriva de Concepto
En la practica, el clima y los habitos sociales experimentan variaciones estacionales no estacionarias que violan la intercambiabilidad.
Analice el algoritmo de **Inferencia Conforme Adaptativa (ACI)** de Gibbs y Candès (2021) donde el nivel de corte nominal se actualiza dinamicamente:
$$\alpha_{t+1} = \alpha_t + \gamma (\alpha - \text{err}_t), \quad \text{donde } \text{err}_t = \mathbb{I}(Y_t \notin \Gamma_{\alpha_t}(X_t)).$$
Demuestre que la tasa de error a largo plazo converge a $\alpha$ para cualquier tasa de aprendizaje $\gamma > 0$.

#### Solucion
Consideremos la suma telescopica de la recursion de actualizacion desde $t = 1$ hasta $T$:
$$\alpha_{T+1} - \alpha_1 = \sum_{t=1}^T (\alpha_{t+1} - \alpha_t) = \gamma \sum_{t=1}^T (\alpha - \text{err}_t) = \gamma \left( T \alpha - \sum_{t=1}^T \text{err}_t \right).$$
Dividiendo por $\gamma T$:
$$\frac{1}{T} \sum_{t=1}^T \text{err}_t - \alpha = \frac{\alpha_1 - \alpha_{T+1}}{\gamma T}.$$
Dado que el nivel de significancia nominal esta acotado en el intervalo $[0, 1]$, tenemos que $|\alpha_1 - \alpha_{T+1}| \le 1$.
Por lo tanto:
$$\left| \frac{1}{T} \sum_{t=1}^T \text{err}_t - \alpha \right| \le \frac{1}{\gamma T}.$$
Tomando el limite asintotico cuando el horizonte temporal $T \to \infty$:
$$\lim_{T \to \infty} \frac{1}{T} \sum_{t=1}^T \text{err}_t = \alpha.$$
La tasa de cobertura empirica converge deterministicamente al valor exacto $1 - \alpha$ a una tasa $\mathcal{O}(1/T)$, aun bajo ataques adversariales arbitrarios o cambios climaticos abruptos, demostrando la extrema robustez online del algoritmo. $\blacksquare$

---

## Nivel 5: Estandar de Publicacion Cientifica (STOC/FOCS/NeurIPS/Annals of Statistics)

### Ejercicio 13: Eficiencia Minimax y Regresion Conforme en Espacios Reproducentes (RKHS)
Considere el problema de estimar intervalos conformales en un espacio de Hilbert de reproduccion de nucleos (RKHS) $\mathcal{H}_K$.
Demuestre que si la verdadera funcion de regresion satisface $f_0 \in \mathcal{H}_K$ con norma $\|f_0\|_K \le B$, el ancho promedio de la region conformal satisface la cota minimax:
$$\inf_{\Gamma} \sup_{f_0 \in \mathcal{H}_K} \mathbb{E}[\text{diam}(\Gamma(X))] \asymp n^{-\frac{2d}{2d + 1}},$$
donde $d$ es la dimension efectiva del nucleo $K$.

#### Solucion
1. **Reduccion al Estimador Minimax No Parametrico**:
   Sea $\hat{f}$ el estimador de Ridge Regression en el RKHS:
   $$\hat{f} = \arg\min_{f \in \mathcal{H}_K} \frac{1}{n} \sum_{i=1}^n (Y_i - f(X_i))^2 + \lambda \|f\|_K^2.$$
   Por la teoria clasica de regularizacion en RKHS (Cucker & Smale, 2002; Steinwart & Christmann, 2008), el error cuadratico medio satisface:
   $$\sup_{\|f_0\|_K \le B} \mathbb{E}_{X, Y}[(\hat{f}(X) - f_0(X))^2] \le C n^{-\frac{2d}{2d + 1}}.$$
2. **Expansion del Cuantil Conformal**:
   El puntaje de no-conformidad es $S_i = |Y_i - \hat{f}(X_i)| = |\epsilon_i + f_0(X_i) - \hat{f}(X_i)|$, donde $\epsilon_i$ es el ruido intrinseco con desviacion $\sigma$.
   Por la desigualdad triangular inversa:
   $$|\epsilon_i| - |f_0(X_i) - \hat{f}(X_i)| \le S_i \le |\epsilon_i| + |f_0(X_i) - \hat{f}(X_i)|.$$
   El cuantil empirico $\hat{q}$ de $S$ se expande como:
   $$\hat{q} = q_{\text{ruido}}(1 - \alpha) + \mathcal{O}_P\left( \|\hat{f} - f_0\|_{L_2} \right) = q_{\text{ruido}}(1 - \alpha) + \mathcal{O}_P\left( n^{-\frac{d}{2d + 1}} \right).$$
3. **Cota Minimax de Eficiencia**:
   El diametro de la region conformal es $2\hat{q}$. El exceso de diametro respecto al oraculo optimo que conoce $f_0$ esta acotado inferiormente por la informacion de Fisher y la cota minimax de Le Cam sobre bolas funcionales en $\mathcal{H}_K$.
   Ningun predictor conforme puede converger a la longitud del oraculo a una tasa mas rapida que el estimador optimo de la media condicional, estableciendo que la tasa $n^{-\frac{2d}{2d + 1}}$ es la barrera minimax incondicional de eficiencia. $\blacksquare$

### Ejercicio 14: Marco Learn-Then-Test (LTT) para Optimizacion Combinatoria
En el framework de **Learn-Then-Test (LTT)** (Angelopoulos, Bates, Candès, Jordan, 2021), se formula la seleccion de hiperparametros de optimizacion combinatoria como una familia de hipotesis nulas indexadas por un grafo directed acyclic graph (DAG).
Disene un procedimiento LTT que seleccione la temperatura de recocido simulado y el factor de decaimiento social $\gamma$ en `algoritmo.py` controlando la probabilidad de insatisfaccion estetica al nivel $\alpha = 0.01$.

#### Solucion
1. **Espacio de Parametros y Grafo de Pruebas**:
   Discretizamos el espacio bidimensional de parametros $\Lambda = \{(\gamma_j, T_k)\} \subset [0, 1] \times \mathbb{R}^+$.
   Definimos un orden parcial en $\Lambda$ tal que aumentar la temperatura o reducir $\gamma$ incrementa monótonamente la penalidad esperada.
2. **Formulacion de Hipotesis Nulas**:
   Para cada configuracion $\lambda \in \Lambda$, definimos la hipotesis nula:
   $$H_{0, \lambda}: \mathbb{E}[\text{Disconfort}(\lambda)] > \epsilon.$$
   Rechazar $H_{0, \lambda}$ implica certificar con rigor estadistico que la configuracion $\lambda$ garantiza un disconfort menor o igual a $\epsilon$.
3. **P-Valores de Calibracion y Test de Secuencial Finitario**:
   Sobre la muestra de calibracion $\mathcal{D}_{\text{calib}}$, calculamos el estadistico $t(\lambda) = \frac{1}{n} \sum_{i=1}^n \text{Disconfort}_i(\lambda)$.
   Utilizando la desigualdad de Bennett o el test t de una cola, obtenemos un p-valor valido $p_\lambda$.
4. **Control FWER via Procedimiento de Grafo Finitario**:
   Se aplica el algoritmo de prueba grafica de Bretz et al. (2009) para rechazar hipotesis nulas sin inflar el error de tipo I.
   El conjunto de configuraciones aceptables certificadas es:
   $$\hat{\Lambda}_{\text{seguras}} = \{\lambda \in \Lambda : H_{0, \lambda} \text{ fue rechazada a nivel } \alpha\}.$$
   El sistema Estilista opera seleccionando la configuracion mas diversa dentro de $\hat{\Lambda}_{\text{seguras}}$, garantizando inmunidad certificada frente a disconfort estetico. $\blacksquare$

### Ejercicio 15: Conformal Prediction bajo Covariate Shift Ponderado
Suponga que la distribucion de las caracteristicas meteorologicas se desplaza entre el historial y el futuro: $X_{1:n} \sim P_X$, pero $X_{n+1} \sim Q_X$, mientras que la ley condicional permanece invariante: $Y \mid X \sim P_{Y \mid X}$.
Sea $w(x) = \frac{dQ}{dP}(x)$ la razon de densidades de probabilidad (Radon-Nikodym).
Demuestre formalmente el **Teorema de Conformal Prediction Ponderada** (Tibshirani, Barber, Candès, Ramdas, 2019):
$$\sum_{i=1}^n p_i(X_{n+1}) \mathbb{I}(S_i \le \hat{q}) + p_{n+1}(X_{n+1}) \ge 1 - \alpha,$$
donde $p_i(x) = \frac{w(X_i)}{\sum_{j=1}^n w(X_j) + w(x)}$ y $p_{n+1}(x) = \frac{w(x)}{\sum_{j=1}^n w(X_j) + w(x)}$.

#### Solucion
1. **Medida de Probabilidad Ponderada**:
   Bajo Covariate Shift, la densidad conjunta de $(Z_1, \dots, Z_n, Z_{n+1})$ no es simetrica bajo permutaciones. Sin embargo:
   $$d\mathbb{P}(z_1, \dots, z_{n+1}) = \left( \prod_{i=1}^n dP(x_i) dP(y_i \mid x_i) \right) dQ(x_{n+1}) dP(y_{n+1} \mid x_{n+1}).$$
   Reescribiendo $dQ(x) = w(x) dP(x)$:
   $$d\mathbb{P}(z_1, \dots, z_{n+1}) = w(x_{n+1}) \prod_{i=1}^{n+1} dP(z_i).$$
2. **Probabilidades Condicionales de Rango**:
   Condicionado a la coleccion de puntos observada como multiconjunto $\{Z_1, \dots, Z_{n+1}\}$, la probabilidad de que el punto de prueba $Z_{n+1}$ coincida con el elemento $k$-esimo es directamente proporcional a su ponderador de cambio $w(X_k)$:
   $$\mathbb{P}(Z_{n+1} = Z_k \mid \{Z_1, \dots, Z_{n+1}\}) = \frac{w(X_k)}{\sum_{j=1}^{n+1} w(X_j)} = p_k(X_{n+1}).$$
3. **Construccion de la Cobertura**:
   Definimos la distribucion discreta ponderada sobre los puntajes observados:
   $$\hat{F}_{n+1}(s) = \sum_{i=1}^n p_i(X_{n+1}) \delta_{S_i}(s) + p_{n+1}(X_{n+1}) \delta_{+\infty}(s).$$
   Definiendo $\hat{q}(X_{n+1})$ como el cuantil $(1 - \alpha)$ de $\hat{F}_{n+1}$, se tiene por construccion:
   $$\mathbb{P}(S_{n+1} \le \hat{q}(X_{n+1}) \mid \{Z_1, \dots, Z_{n+1}\}) \ge 1 - \alpha.$$
   Tomando la esperanza sobre la coleccion de puntos se recupera la validez incondicional bajo Covariate Shift. $\blacksquare$

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: Teorema de Imposibilidad de Cobertura Condicional Exacta de Barber et al. (2021)
El santo grial de la inferencia predictiva seria obtener un conjunto de prediccion distribution-free $C(X)$ que satisfaga validez condicional exacta para cada punto del dominio:
$$\mathbb{P}(Y \in C(X) \mid X = x) \ge 1 - \alpha, \quad \forall x \in \mathcal{X}, \; \forall P \in \mathcal{P}.$$
Demuestre formalmente el **Teorema de Imposibilidad de Barber, Candès, Ramdas y Tibshirani (2021)**: si la variable de entrada $X$ es no atomica (continua), cualquier banda de prediccion que garantice cobertura condicional libre de distribucion debe tener longitud infinita casi seguramente ($\text{Lebesgue}(C(x)) = \infty$).

#### Solucion
1. **Definicion de la Clase de Distribuciones No Atomicas**:
   Sea $\mathcal{P}$ la clase de todas las distribuciones sobre $\mathcal{X} \times \mathbb{R}$ tales que la distribucion marginal de $X$, $P_X$, es continua (no contiene atomos: $\mathbb{P}(X = x) = 0$ para todo $x$).
2. **Construccion de la Distribucion Adversarial por Perturbacion**:
   Suponga por contradiccion que existe un procedimiento $C$ tal que para todo $P \in \mathcal{P}$ y para casi todo $x$:
   $$\mathbb{P}_P(Y \in C(X) \mid X = x) \ge 1 - \alpha,$$
   y suponga que existe un subconjunto de medida positiva donde la longitud esperada es finita: $\mathbb{E}_P[\text{Lebesgue}(C(X))] \le M < \infty$.
   Sea $P_0$ la distribucion donde $Y$ es independiente de $X$ y sigue una uniforme $Y \sim \text{Unif}[0, 1]$.
   Dado que $P_X$ es continua, podemos particionar el espacio $\mathcal{X}$ en $K$ regiones disjuntas $A_1, \dots, A_K$ tales que $P_X(A_k) = \frac{1}{K}$.
3. **El Inyector Adversarial de Masa**:
   Para cada region $A_k$, definimos una distribucion alterada $P_k$ donde:
   - $X \sim P_X$.
   - Si $X \notin A_k$, $Y \mid X \sim \text{Unif}[0, 1]$.
   - Si $X \in A_k$, $Y$ se concentra en un valor distante $Y = M^* \gg M$.
   Dado que las muestras de calibracion son finitas ($n$), la probabilidad de que una muestra de tamano $n$ contenga algun punto dentro de $A_k$ es:
   $$\mathbb{P}(X_i \in A_k \text{ para algun } i \le n) \le 1 - \left(1 - \frac{1}{K}\right)^n \le \frac{n}{K}.$$
4. **Colapso de Informacion Finitaria**:
   Haciendo $K \to \infty$, la probabilidad de observar cualquier dato en $A_k$ tiende a cero: $\frac{n}{K} \to 0$.
   Por lo tanto, la distribucion condicional de los datos de calibracion bajo $P_k$ es indistinguible en variacion total de la distribucion base $P_0$:
   $$\text{TV}(\mathcal{D}_{\text{calib}}(P_k), \mathcal{D}_{\text{calib}}(P_0)) \le \frac{n}{K} \to 0.$$
   En consecuencia, el algoritmo $C$ debe producir estadisticamente la misma region en $A_k$ para $P_k$ que para $P_0$.
   Sin embargo, bajo $P_k$, el $95\%$ de la masa de $Y$ en $A_k$ reside en $M^*$. Para cubrir $M^*$ simultaneamente para todas las posibles perturbaciones no atomicas $M^* \in \mathbb{R}$, el conjunto $C(x)$ debe contener todos los numeros reales.
   Por lo tanto, $\text{Lebesgue}(C(x)) = \infty$ casi en todas partes.
5. **Conclusion Epistemologica**:
   La cobertura condicional libre de distribucion punto a punto es **matematicamente inalcanzable** en espacios continuos con datos finitos. La unica garantia teorica solida posible es la cobertura marginal finitaria $\mathbb{E}_X[\mathbb{P}(Y \in C(X) \mid X)] \ge 1 - \alpha$ provista por la Prediccion Conforme. $\blacksquare$

---

### Ejercicio 17: La Barrera Martingala de Ville y el Quiebre de Intercambiabilidad Online
En entornos adaptativos donde el usuario responde a las decisiones del algoritmo, la serie de observaciones $Z_t = (X_t, Y_t)$ forma un proceso estocastico filtrado por la sigma-algebra $\mathcal{F}_{t-1} = \sigma(Z_1, \dots, Z_{t-1})$.
1. Demuestre que si un algoritmo genera errores $\text{err}_t = \mathbb{I}(Y_t \notin \Gamma_{\alpha_t}(X_t))$, el proceso centrado:
   $$M_t = \sum_{k=1}^t (\text{err}_k - \alpha_k)$$
   es una **martingala** con respecto a $\mathcal{F}_{t-1}$ si y solo si la validez condicional se cumple paso a paso: $\mathbb{P}(\text{err}_t = 1 \mid \mathcal{F}_{t-1}) = \alpha_t$.
2. Aplique la **Desigualdad Maximal de Ville (1939)** para demostrar que cualquier desvio persistente acumulado del error $\sup_{t \ge 1} M_t \ge \lambda$ satisface una cota exponencial incondicional dependiente de una supermartingala no negativa, formalizando la barrera estructural de la desaleatorizacion adaptativa.

#### Solucion
1. **Propiedad de Martingala**:
   Consideremos el incremento de la martingala candidata:
   $$\mathbb{E}[M_t - M_{t-1} \mid \mathcal{F}_{t-1}] = \mathbb{E}[\text{err}_t - \alpha_t \mid \mathcal{F}_{t-1}].$$
   Dado que $\alpha_t$ es medible respecto a $\mathcal{F}_{t-1}$ (el algoritmo lo determina usando el historial previo):
   $$\mathbb{E}[\text{err}_t - \alpha_t \mid \mathcal{F}_{t-1}] = \mathbb{E}[\text{err}_t \mid \mathcal{F}_{t-1}] - \alpha_t = \mathbb{P}(Y_t \notin \Gamma_{\alpha_t}(X_t) \mid \mathcal{F}_{t-1}) - \alpha_t.$$
   Por definicion, esto es identicamente $0$ para todo $t$ si y solo si la probabilidad condicional de error en cada paso es exactamente $\alpha_t$.
   Bajo esta condicion, $M_t$ es formalmente una $(\mathcal{F}_t)$-martingala con incrementos acotados $|M_t - M_{t-1}| \le 1$.
2. **Aplicacion de la Desigualdad Maximal de Ville**:
   Para cualquier parametro $\lambda \in (0, 1)$, consideramos la supermartingala exponencial no negativa de Wald-Ville:
   $$V_t(\lambda) = \prod_{k=1}^t \frac{\lambda^{\text{err}_k} (1 - \lambda)^{1 - \text{err}_k}}{\alpha_k^{\text{err}_k} (1 - \alpha_k)^{1 - \text{err}_k}}.$$
   Verificamos que $V_t$ es una supermartingala no negativa con $V_0 = 1$:
   $$\mathbb{E}[V_t \mid \mathcal{F}_{t-1}] = V_{t-1} \cdot \left[ \alpha_t \frac{\lambda}{\alpha_t} + (1 - \alpha_t) \frac{1 - \lambda}{1 - \alpha_t} \right] = V_{t-1} \cdot [\lambda + 1 - \lambda] = V_{t-1}.$$
   La **Desigualdad Maximal de Ville (1939)** establece que para cualquier supermartingala no negativa $V_t$ con $V_0 = 1$ y cualquier constante $c > 0$:
   $$\mathbb{P}\left( \sup_{t \ge 1} V_t \ge c \right) \le \frac{\mathbb{E}[V_0]}{c} = \frac{1}{c}.$$
   Fijando $c = 1/\delta$, se deduce que con probabilidad al menos $1 - \delta$ simultaneamente a traves de **todo el horizonte infinito de tiempo** $t \in \{1, 2, \dots, \infty\}$:
   $$\ln V_t(\lambda) < \ln(1/\delta).$$
   Expandiendo el logaritmo mediante la divergencia de Kullback-Leibler empirica:
   $$\sum_{k=1}^t D_{\text{KL}}(\text{Bernoulli}(\text{err}_k) \parallel \text{Bernoulli}(\alpha_k)) < \ln(1/\delta).$$
   Esta cota es incondicional, uniforme en el tiempo y no asintotica. Representa la barrera analitica definitiva de la teoria de la incertidumbre online: demuestra que es imposible que un oraculo adaptativo mantenga un sesgo no calibrado sin violar de forma casi segura la invariancia de Ville. $\blacksquare$
