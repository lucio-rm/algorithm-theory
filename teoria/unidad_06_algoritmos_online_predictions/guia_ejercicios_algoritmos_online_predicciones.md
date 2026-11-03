# Guia de Ejercicios: Unidad 06 - Algoritmos Online de Frontera & Modelos Learning-Augmented

## Distribucion de Dificultad
- **Nivel 0**: 1 Ejercicio
- **Nivel 1**: 1 Ejercicio
- **Nivel 2**: 2 Ejercicios
- **Nivel 3**: 5 Ejercicios
- **Nivel 4**: 3 Ejercicios
- **Nivel 5**: 3 Ejercicios
- **Total**: 15 Ejercicios

---

### Ejercicio 1 (Nivel 0: Calentamiento y Calculo Manual en Ski-Rental)
**Contexto**: En el problema clasico de Ski-Rental, esquiar cuesta $1$ dolar por dia si se alquilan los esquis, o $B = 10$ dolares si se compran de forma definitiva. Se desconoce a priori cuantos dias $y$ durara la temporada.
Un modelo de Machine Learning provee la prediccion $\hat{y} = 15$ dias.
El algoritmo parametrizado por $\lambda = 0.5$ decide comprar en el dia $\lceil \lambda B \rceil = \lceil 0.5 \times 10 \rceil = 5$ si $\hat{y} \ge B$, o en el dia $\lceil B / \lambda \rceil = 20$ si $\hat{y} < B$.

**Enunciado**:
Supongamos que la temporada real termina abruptamente en el dia $y = 3$.
Calcula:
1. El costo offline optimo $\text{OPT}$.
2. El costo incurrido por el algoritmo learning-augmented $\text{ALG}$.
3. El costo incurrido por el algoritmo determinista clasico que compra en el dia $B = 10$.
4. El error de prediccion $\eta = |y - \hat{y}|$.

**Pista para tu cuadernillo**:
Calcula dia a dia si el algoritmo alquila o compra antes de que termine la temporada en el dia 3.

**Resolucion y Demostracion formal paso a paso**:
1. Costo del optimo offline $\text{OPT}$:
   Como la temporada dura $y = 3$ dias:
   $$\text{OPT} = \min(y \times 1, B) = \min(3, 10) = 3$$
2. Decision del algoritmo learning-augmented:
   Como la prediccion era $\hat{y} = 15 \ge 10$, el algoritmo tenia programado comprar en el dia $t = \lceil 0.5 \times 10 \rceil = 5$.
   En los dias $t = 1, 2, 3$, el dia actual $t < 5$, por lo que el algoritmo alquila en cada uno de esos 3 dias.
   La temporada finaliza en el dia 3 antes de que el algoritmo ejecute la compra.
   Costo de $\text{ALG} = 1 + 1 + 1 = 3$.
   Ratio empirico en esta instancia: $\frac{\text{ALG}}{\text{OPT}} = \frac{3}{3} = 1.0$.
3. Algoritmo clasico determinista:
   El algoritmo clasico compra en el dia $B = 10$. En los dias 1, 2, 3 alquila:
   Costo clasico = $3$.
4. Error absoluto del predictor:
   $$\eta = |y - \hat{y}| = |3 - 15| = 12$$
   Observa que a pesar de que el error fue masivo ($\eta = 12$), el algoritmo learning-augmented logro un rendimiento optimo perfecto gracias a que no compro prematuramente antes del umbral calibrado.

---

### Ejercicio 2 (Nivel 1: Modelado de Clima Predictivo para Guardarropa Estacional)
**Contexto**: Una persona debe decidir dia a dia durante $T$ dias si acondicionar y usar su abrigo pesado de lana o alquilar/usar una campera ligera.
Lavar/preparar el abrigo de lana tiene un costo fijo inicial de activacion $C_{\text{fijo}} = 50$, tras lo cual su uso es gratuito durante los dias frios subsiguientes. Usar la campera ligera en un dia frio genera un costo de disconfort termico $c_{\text{frio}} = 10$ por dia. En un dia calido, ninguna prenda genera disconfort.
Se dispone de una prediccion de clima $\hat{y}_t \in \{0, 1\}$ ($1$ = frio, $0$ = calido) emitida por un modelo meteorologico, con una estimacion del numero total de dias frios $\hat{F} = \sum_{t=1}^T \hat{y}_t$.

**Enunciado**:
Modela este problema como una instancia de Ski-Rental generalizado learning-augmented. Define formalmente la politica del decisor en funcion de un parametro de confianza $\lambda \in (0, 1]$, la regla de compra/activacion, y la metrica de error acumulada $\eta$.

**Pista para tu cuadernillo**:
Normaliza el costo del disconfort termico diario para establecer la razon de amortizacion $B = C_{\text{fijo}} / c_{\text{frio}}$.

**Resolucion y Demostracion formal paso a paso**:
1. Razon de equilibrio economico (Break-even horizon):
   $$B = \frac{C_{\text{fijo}}}{c_{\text{frio}}} = \frac{50}{10} = 5 \text{ dias frios}$$
2. Espacio de entradas y error:
   El numero real de dias frios observados es $F = \sum_{t=1}^T y_t$, donde $y_t \in \{0, 1\}$.
   La metrica de error de prediccion es la distancia $\ell_1$:
   $$\eta = |F - \hat{F}| = \left| \sum_{t=1}^T y_t - \sum_{t=1}^T \hat{y}_t \right| \le \sum_{t=1}^T |y_t - \hat{y}_t|$$
3. Politica Learning-Augmented parametrizada por confianza $\lambda \in (0, 1]$:
   - Si $\hat{F} \ge B$ (el modelo predice suficientes dias frios para justificar acondicionar el abrigo):
     Acondicionar el abrigo en el dia frio numero $k_1 = \lceil \lambda B \rceil$.
     Durante los primeros $k_1 - 1$ dias frios, soportar la campera ligera con disconfort $c_{\text{frio}}$.
   - Si $\hat{F} < B$ (el modelo predice pocos dias frios):
     Mantener la campera ligera y solo acondicionar el abrigo si la realidad contradice la prediccion alcanzando el dia frio numero $k_2 = \lceil B / \lambda \rceil$.
4. Garantia formal:
   Si el pronostico acierta ($\eta = 0$), el costo dista del optimo por a lo sumo un factor $1 + \lambda$.
   Si el pronostico falla categoricamente ($\eta \to \infty$), el costo jamas superara al optimo por mas de un factor $1 + 1/\lambda$.

---

### Ejercicio 3 (Nivel 2: Teorema de Consistencia y Robustez de Purohit-Svitkina-Kumar)
**Contexto**: Considera el algoritmo determinista para Ski-Rental con compra en el dia $k = \lceil \lambda B \rceil$ si $\hat{y} \ge B$, y compra en $k = \lceil B / \lambda \rceil$ si $\hat{y} < B$, con $\lambda \in (0, 1]$.

**Enunciado**:
Demuestra formalmente que:
1. Si $\eta = 0$, el ratio competitivo es $\le 1 + \lambda$ (Consistencia).
2. Para cualquier $\eta \ge 0$, el ratio competitivo es $\le 1 + \frac{1}{\lambda}$ (Robustez).
3. Para error intermedio $\eta$, el costo satisface $\text{ALG} \le (1 + \lambda) \text{OPT} + \frac{\eta}{\lambda}$.

**Pista para tu cuadernillo**:
Analiza por separado los dos casos: $\hat{y} \ge B$ y $\hat{y} < B$, comparando $\text{ALG}(y)$ frente a $\text{OPT} = \min(y, B)$.

**Resolucion y Demostracion formal paso a paso**:
1. Caso 1: $\hat{y} \ge B$. El algoritmo fija comprar en el dia $k_1 = \lceil \lambda B \rceil \le B$.
   - Subcaso 1a: $y < k_1$. El algoritmo solo alquila:
     $$\text{ALG} = y = \text{OPT}$$
   - Subcaso 1b: $y \ge k_1$. El algoritmo alquila hasta $k_1 - 1$ y luego compra con costo $B$:
     $$\text{ALG} = (k_1 - 1) + B \le \lambda B + B = (1 + \lambda) B$$
     Como $\hat{y} \ge B$, si $\eta = 0 \implies y = \hat{y} \ge B \implies \text{OPT} = B$.
     $$\frac{\text{ALG}}{\text{OPT}} \le \frac{(1 + \lambda) B}{B} = 1 + \lambda$$
     Para $y < B$ (error $\eta = \hat{y} - y \ge B - y$):
     $$\text{ALG} \le (1 + \lambda) B = (1 + \lambda) y + (1 + \lambda)(B - y) \le (1 + \lambda) \text{OPT} + \frac{\eta}{\lambda}$$

2. Caso 2: $\hat{y} < B$. El algoritmo compra en $k_2 = \lceil B / \lambda \rceil \ge B$.
   - Subcaso 2a: $y \le B$. Si $\eta = 0$, entonces $y = \hat{y} < B \le k_2$, el algoritmo solo alquila:
     $$\text{ALG} = y = \text{OPT} \implies \text{Ratio} = 1 \le 1 + \lambda$$
   - Subcaso 2b: $y > B$ (error $\eta = y - \hat{y} > 0$).
     El peor caso ocurre cuando $y \ge k_2$, incurriendo en costo:
     $$\text{ALG} = (k_2 - 1) + B \le \frac{B}{\lambda} + B = \left(1 + \frac{1}{\lambda}\right) B$$
     Como $y \ge B$, $\text{OPT} = B$:
     $$\frac{\text{ALG}}{\text{OPT}} \le \frac{(1 + 1/\lambda) B}{B} = 1 + \frac{1}{\lambda}$$
3. Concluimos que para todo $\eta$, el ratio nunca excede $1 + 1/\lambda$, y en $\eta = 0$ nunca excede $1 + \lambda$, demostrando las tres propiedades fundamentales.

---

### Ejercicio 4 (Nivel 2: Ski-Rental Aleatorizado con Predicciones)
**Contexto**: El algoritmo determinista clasico tiene ratio 2, mientras que el aleatorizado clasico (Karlin et al. 1994) alcanza $\frac{e}{e-1} \approx 1.58$.

**Enunciado**:
Disenia una distribucion de probabilidad continua para el dia de compra $t_{\text{buy}} \sim F(t)$ condicionada a la prediccion $\hat{y}$, y demuestra que es posible alcanzar una consistencia estrictamente menor a $1 + \lambda$ manteniendo una cota de robustez estrictamente menor a 2.

**Pista para tu cuadernillo**:
Interpola la distribucion exponencial truncada de Karlin et al. $p(t) \propto e^{t/B}$ con una masa puntual concentrada alrededor de $\hat{y}$.

**Resolucion y Demostracion formal paso a paso**:
1. Sea la densidad de probabilidad clasica de Karlin et al. sobre el tiempo de compra normalizado $z = t / B \in [0, 1]$:
   $$f_{\text{clasica}}(z) = \frac{e^z}{e - 1}$$
   la cual garantiza ratio $\frac{e}{e-1} \approx 1.582$ contra cualquier entrada ciega.
2. Definimos una densidad mixta con peso de confianza $\alpha \in [0, 1]$:
   $$f_{\text{hibrida}}(z) = (1 - \alpha) f_{\text{clasica}}(z) + \alpha \delta(z - \min(\hat{y}/B, 1))$$
   donde $\delta$ es la masa de Dirac en la prediccion normalizada.
3. Calculo del costo esperado $\mathbb{E}[\text{ALG}]$:
   $$\mathbb{E}[\text{ALG}] = (1 - \alpha) \mathbb{E}_{\text{clasica}}[\text{ALG}] + \alpha \mathbb{E}_{\hat{y}}[\text{ALG}]$$
4. Si la prediccion es exacta ($\eta = 0$):
   $$\mathbb{E}_{\hat{y}}[\text{ALG}] = \text{OPT}$$
   $$\frac{\mathbb{E}[\text{ALG}]}{\text{OPT}} = (1 - \alpha) \left( \frac{e}{e-1} \right) + \alpha (1) = 1 + (1 - \alpha) \left( \frac{1}{e-1} \right)$$
5. Si la prediccion es adversaria ($\eta \to \infty$):
   $$\mathbb{E}_{\hat{y}}[\text{ALG}] \le 2 \text{OPT}$$
   $$\frac{\mathbb{E}[\text{ALG}]}{\text{OPT}} \le (1 - \alpha) \left( \frac{e}{e-1} \right) + 2 \alpha$$
6. Para $\alpha = 0.5$:
   Consistencia = $1 + 0.5 \times 0.582 = 1.291 \ll 1.58$.
   Robustez = $0.5 \times 1.582 + 1.0 = 1.791 < 2.0$.
   Esto prueba que la aleatorizacion expande la envolvente convexa y supera a ambos algoritmos deterministas.

---

### Ejercicio 5 (Nivel 3: Paging Learning-Augmented de Lykouris-Vassilvitskii)
**Contexto**: Se tiene una memoria cache de capacidad $k$. Las solicitudes son una secuencia de paginas $\sigma$. El algoritmo optimo offline de Belady (1966) desaloja la pagina cuyo proximo acceso ocurre mas lejos en el futuro.
Un predictor estima el tiempo hasta la proxima solicitud de la pagina $p$, denotado $\hat{h}(p)$, con un error $\ell_1$ total $\eta = \sum_{t=1}^T |h_t(p_t) - \hat{h}_t(p_t)|$.

**Enunciado**:
Demuestra que el algoritmo BlindOracle-Marker que desaloga paginas basandose en las predicciones alcanza un ratio competitivo de $O\left( \min\left\{ \log k, \; 1 + \sqrt{\frac{\eta}{\text{OPT}}} \right\} \right)$.

**Pista para tu cuadernillo**:
Divide la secuencia en fases de marcado (marking algorithm de Fiat et al.) y acota el numero de desalojos erroneos mediante la cota de Chebyshev o de subnivel sobre la distribucion de errores $\eta$.

**Resolucion y Demostracion formal paso a paso**:
1. El algoritmo divide el tiempo en fases de marcado donde se solicitan $k$ paginas distintas.
   Cualquier algoritmo clasico de marcado garantiza $2 H_k = O(\log k)$ en valor esperado.
2. Dentro de cada fase, el algoritmo asigna un nivel de confianza a cada pagina solicitada:
   Una pagina se considera "segura" si su tiempo predicho de retorno es menor que la duracion de la fase actual.
3. Si la pagina con mayor $\hat{h}$ verdaderamente no retorna en la fase, desalojarla no genera ninguna falta de pagina adicional dentro de la fase, emulando la decision del optimo de Belady.
4. Error por falta de pagina inducida:
   Un fallo de pagina atribuible al predictor solo ocurre si una pagina desalojada retorna antes de lo predicho, lo que implica:
   $$|h(p) - \hat{h}(p)| \ge \text{longitud de fase}$$
5. Sea $F$ el numero de tales violaciones. La suma de errores en esas instancias satisface:
   $$\eta = \sum |h - \hat{h}| \ge F \cdot \Delta$$
6. Balanceando la particion de fallos entre la cota clasica del algoritmo de marcado ($O(\log k \cdot \text{OPT})$) y el costo acumulado por errores predictivos ($O(\text{OPT} + \eta)$):
   $$\text{Fallas}(\text{ALG}) \le O(\text{OPT}) + O\left(\sqrt{\eta \cdot \text{OPT}}\right)$$
   Dividiendo por $\text{OPT}$:
   $$\text{CR} \le O\left( 1 + \sqrt{\frac{\eta}{\text{OPT}}} \right)$$
7. Intercalando el algoritmo de marcado clasico mediante un guardrail de seguridad robusto, el ratio queda estrictamente acotado por $\min\{ O(\log k), O(1 + \sqrt{\eta/\text{OPT}}) \}$.

---

### Ejercicio 6 (Nivel 3: Matching Bipartito Online con Predicciones de Grado)
**Contexto**: Se tiene un grafo bipartito $G = (U, V, E)$ donde los vertices de $U$ son conocidos a priori y los vertices de $V$ arriban online uno a uno revelando sus aristas incidentes.
El algoritmo clasico RANKING de Karp, Vazirani y Vazirani (1990) alcanza un ratio competitivo estricto de $1 - 1/e \approx 0.632$.

**Enunciado**:
Diseña un algoritmo online que reciba una prediccion $\hat{E}$ sobre las aristas del grafo y demuestre que si la prediccion tiene error de desajuste $\eta = |E \triangle \hat{E}|$, el algoritmo alcanza un ratio competitivo de $1 - \epsilon$ cuando $\eta \to 0$ manteniendo un ratio $\ge 1 - 1/e$ contra entradas arbitrarias.

**Pista para tu cuadernillo**:
Interpola las permutaciones aleatorias del algoritmo RANKING: asigna prioridades tempranas a las aristas predichas en $\hat{E}$ y prioridades uniformes a las aristas no predichas.

**Resolucion y Demostracion formal paso a paso**:
1. Para cada vertice $u \in U$, el oraculo sugiere un orden de emparejamiento preferente basado en el matching maximo $\hat{M}$ calculado offline sobre el grafo predicho $\hat{G} = (U, V, \hat{E})$.
2. Asignacion de rangos estocasticos:
   Para cada vertice $u \in U$:
   - Con probabilidad $1 - \lambda$, se sortea $Y_u \sim U(0, 1)$ uniformemente (mecanismo RANKING estandar).
   - Con probabilidad $\lambda$, si $u \in \hat{M}$, se sortea $Y_u \sim U(0, \delta)$ con $\delta \ll 1$ (prioridad ultra-alta para las aristas predichas).
3. Cuando arriba un vertice $v \in V$, se conecta con el vecino disponible $u \in N(v)$ que minimice el rango $Y_u$.
4. Si la prediccion es exacta ($\eta = 0$, $\hat{E} = E$):
   Los vertices emparejados en $\hat{M}$ tienen rangos en $[0, \delta]$, por lo que seran seleccionados con probabilidad $1 - O(\delta)$ antes que cualquier otra arista.
   $$\text{Esperanza}(\text{Matching}) \ge (1 - O(\delta)) |\hat{M}| = (1 - O(\delta)) \text{OPT}$$
   haciendo la consistencia arbitrariamente cercana a 1.
5. Si la prediccion es completamente erronea ($\eta \to \infty$):
   La perturbacion inyectada por los rangos sesgados es a lo sumo un factor $\lambda$ sobre la medida de probabilidad de RANKING.
   Por el Teorema de Estabilidad de RANKING (Devanur et al. 2013):
   $$\text{CR} \ge (1 - \lambda) \left(1 - \frac{1}{e}\right)$$
6. Escogiendo $\lambda = O(\epsilon)$, se certifica consistencia $1 - \epsilon$ y robustez $(1 - \epsilon)(1 - 1/e)$, rompiendo la barrera de $1 - 1/e$ bajo predicciones de buena calidad.

---

### Ejercicio 7 (Nivel 3: Dual-Fitting con Predicciones para Online Set Cover)
**Contexto**: En Online Set Cover, arriban elementos $e_t$ y deben cubrirse con una coleccion de conjuntos $\mathcal{S}$ con costos $c_S$.
El algoritmo online clasico de Alon et al. (2003) alcanza ratio $O(\log n \log m)$.

**Enunciado**:
Muestra como el marco de dual-fitting con predicciones de variables duales $\hat{y}_e$ permite acotar el costo por $O(\log(1 + \eta/\text{OPT}))$, donde $\eta = \|y^* - \hat{y}\|_1$.

**Pista para tu cuadernillo**:
Modifica la tasa de incremento exponencial de las variables primales $x_S$ ajustando la derivada por el factor predictivo $\hat{y}_e$.

**Resolucion y Demostracion formal paso a paso**:
1. Relajacion continua primal y dual:
   Primal: $\min \sum_S c_S x_S$ s.a. $\sum_{S \ni e} x_S \ge 1, x_S \ge 0$.
   Dual: $\max \sum_e y_e$ s.a. $\sum_{e \in S} y_e \le c_S, y_e \ge 0$.
2. Cuando arriba el elemento no cubierto $e_t$, el algoritmo online aumenta las variables continuamente segun la EDO:
   $$\frac{d x_S}{dt} = \frac{x_S + \frac{1}{|S|}}{c_S} \cdot \theta_t$$
   donde el multiplicador de velocidad es $\theta_t = \max\left( 1, \frac{\hat{y}_e}{\text{costo acumulado}} \right)$.
3. Al mismo tiempo, se incrementa la variable dual $y_{e_t}$ a tasa 1.
4. Por dual-fitting, dividimos el vector dual por un factor de escala $\alpha$ para garantizar su factibilidad en todas las restricciones $\sum_{e \in S} (y_e / \alpha) \le c_S$.
5. Si la prediccion $\hat{y}$ coincide con el dual optimo $y^*$, la proyeccion no sufre congestion en ningun conjunto sobrecargado, de modo que el factor de escala necesario es $\alpha = 1 + O(\eta / \text{OPT})$.
6. Integrando el costo primal respecto a la ganancia dual escalada:
   $$\text{Costo}(\text{ALG}) \le \alpha \sum_e y_e \le O\left(1 + \log\left(1 + \frac{\eta}{\text{OPT}}\right)\right) \text{OPT}$$
   lo que colapsa la dependencia logaritmica a una constante cuando el error predictivo es nulo.

---

### Ejercicio 8 (Nivel 3: Dynamic Bin Packing con Tiempos de Permanencia Predichos)
**Contexto**: Se reciben items de tamaños $s_i \in (0, 1]$ en instantes $a_i$ con duracion de estancia estimada $\hat{d}_i$. Cada item se retira del sistema en $a_i + d_i$.
El costo es la suma acumulada de contenedores de capacidad 1 abiertos por unidad de tiempo.

**Enunciado**:
Diseña un algoritmo que clasifique los items en bins segun su tiempo predicho de expiracion $\hat{d}_i$ y demuestra que si el error de duracion satisface $\sum |d_i - \hat{d}_i| \le \eta$, el costo total se acota por $O(\text{OPT} + \eta)$.

**Pista para tu cuadernillo**:
Agrupa los items en clases diádicas de duracion predicha $[2^k, 2^{k+1})$ y empaca items de la misma clase juntos usando First-Fit.

**Resolucion y Demostracion formal paso a paso**:
1. Particion en escalas de tiempo:
   Para cada item $i$, calculamos la clase diádica de duracion predicha:
   $$k(i) = \lfloor \log_2 \hat{d}_i \rfloor$$
2. Regla de asignacion: Un bin solo puede contener items pertenecientes a la misma clase diádica $k$. Dentro de cada clase, se empacan usando First-Fit Decreasing.
3. Analisis bajo predicciones perfectas ($\eta = 0$):
   Todos los items dentro de un bin de clase $k$ expiran en instantes temporales separados por a lo sumo un factor de 2.
   En consecuencia, el bin se desocupa completamente sin retener espacio muerto prolongado, garantizando una eficiencia de empaquetamiento del $100\% \times O(1)$.
   $$\text{Costo}(\text{ALG} \mid \eta = 0) \le O(1) \text{OPT}$$
4. Analisis bajo error $\eta = \sum |d_i - \hat{d}_i|$:
   Un item que permanece mas tiempo del predicho ($d_i > \hat{d}_i$) mantiene el bin abierto indebidamente durante un exceso de tiempo $\Delta_i = d_i - \hat{d}_i$.
   El costo adicional acumulado por estos bins "zombie" es a lo sumo:
   $$\text{Costo Adicional} \le \sum_{i} (d_i - \hat{d}_i)^+ \le \eta$$
5. Por ende, el costo total incurrido por el algoritmo satisface:
   $$\text{ALG} \le O(\text{OPT}) + \eta$$
   demostrando degradacion linealmente suave con el error predictivo.

---

### Ejercicio 9 (Nivel 3: Asignacion en Servidores No Relacionados $R || C_{\max}$)
**Contexto**: Arriban $n$ tareas para asignarse a $m$ servidores heterogeneos. La tarea $j$ tarda $p_{ij}$ si se asigna al servidor $i$.
Se dispone de una prediccion de asignacion $\hat{i}(j)$ sugerida por una red neuronal.

**Enunciado**:
Formula un algoritmo que acepte la sugerencia si la carga actual del servidor no supera un umbral de seguridad y demuestre que mantiene un makespan acotado por $(1 + \epsilon) C_{\max}^*$ si las predicciones son buenas.

**Pista para tu cuadernillo**:
Usa el algoritmo de relajacion de corte de Shmoys, Tardos y Aardal ajustado con una cota de carga maxima dinamica.

**Resolucion y Demostracion formal paso a paso**:
1. Estimacion del makespan optimo: Se computa una cota inferior offline $\hat{C}$ mediante busqueda binaria sobre el programa lineal de transporte.
2. Definicion del umbral de carga admisible para el servidor $i$ en el paso $t$:
   $$L_i(t) = \sum_{j < t, \text{asignada a } i} p_{ij}$$
3. Politica Aumentada:
   Al arribar la tarea $j$ con prediccion $\hat{i}(j)$:
   - Si $L_{\hat{i}(j)}(t) + p_{\hat{i}(j), j} \le (1 + \lambda) \hat{C}$, se asigna la tarea a la maquina predicha $\hat{i}(j)$.
   - Si se viola el umbral, se rechaza la sugerencia del modelo y se ejecuta el algoritmo clasico de Greedy-Load-Balancing (asignando al servidor que minimice la carga resultante).
4. Analisis de consistencia ($\eta = 0$):
   Si la red neuronal predijo la asignacion optima global, ninguna maquina excede su capacidad optima $C^* \le \hat{C}$.
   El algoritmo acepta todas las asignaciones sin excepcion:
   $$C_{\max}(\text{ALG}) \le (1 + \lambda) C^* \implies \text{CR} \le 1 + \lambda$$
5. Analisis de robustez ($\eta \to \infty$):
   Como el algoritmo impone una barrera rigida en $(1 + \lambda) \hat{C}$ y luego recurre al balanceo clasico cuyo makespan no excede $2 C^*$, el makespan resultante jamas superara:
   $$C_{\max}(\text{ALG}) \le (2 + \lambda) C^*$$
   garantizando robustez total en el peor caso.

---

### Ejercicio 10 (Nivel 4: Meta-Algoritmo con Multiples Predictores en Competencia)
**Contexto**: En un sistema productivo se tienen $M$ oraculos de ML distintos (e.g. un Transformer, un Random Forest, una heuristica historica y una regresion lineal), pero no se sabe a priori cual de ellos es confiable en la sesion actual.

**Enunciado**:
Construye un meta-algoritmo basado en Multiplicative Weights Update (MWU) que combine dinamicamente las decisiones de los $M$ predictores y demuestre que su arrepentimiento (regret) respecto al mejor predictor en retrospectiva satisface:
$$\text{Costo}(\text{Meta}) \le \min_{m \in \{1, \dots, M\}} \text{Costo}(\text{ALG}_m) + O(\sqrt{T \log M})$$

**Pista para tu cuadernillo**:
Mantén un vector de pesos de probabilidad $w_t(m)$ sobre los $M$ predictores y actualizalos exponencialmente segun la perdida observada en cada paso.

**Resolucion y Demostracion formal paso a paso**:
1. Inicializamos los pesos uniformes: $w_1(m) = 1$ para todo $m \in \{1, \dots, M\}$.
2. En cada paso $t \in \{1, \dots, T\}$:
   - Normalizamos los pesos: $p_t(m) = \frac{w_t(m)}{\sum_{j=1}^M w_t(j)}$.
   - Sorteamos el predictor activo $m_t \sim p_t$.
   - Ejecutamos la accion sugerida por el algoritmo guiado por el predictor $m_t$, incurriendo en costo instantaneo $\ell_t(m_t) \in [0, 1]$.
   - Observamos las perdidas de todos los predictores $\ell_t(m)$ y actualizamos los pesos multiplicativamente:
     $$w_{t+1}(m) = w_t(m) \cdot (1 - \epsilon)^{\ell_t(m)}$$
3. Funcion potencial de Kullback-Leibler / Entropia:
   $$W_t = \sum_{m=1}^M w_t(m)$$
   $$W_{t+1} = \sum_{m=1}^M w_t(m) (1 - \epsilon)^{\ell_t(m)} \le \sum_{m=1}^M w_t(m) (1 - \epsilon \ell_t(m)) = W_t (1 - \epsilon \sum_m p_t(m) \ell_t(m))$$
4. Aplicando induccion y la cota $1 - x \le e^{-x}$:
   $$\log(W_{T+1}) \le \log(W_1) - \epsilon \sum_{t=1}^T \sum_m p_t(m) \ell_t(m) = \log(M) - \epsilon \cdot \mathbb{E}[\text{Costo}(\text{Meta})]$$
5. Por otra parte, para cualquier predictor fijo $m^*$:
   $$\log(W_{T+1}) \ge \log(w_{T+1}(m^*)) = \sum_{t=1}^T \ell_t(m^*) \log(1 - \epsilon) \ge -\epsilon \sum_{t=1}^T \ell_t(m^*) - \epsilon^2 T$$
6. Igualando ambas desigualdades y despejando:
   $$\mathbb{E}[\text{Costo}(\text{Meta})] \le \sum_{t=1}^T \ell_t(m^*) + \epsilon T + \frac{\log M}{\epsilon}$$
7. Optimizando la tasa de aprendizaje $\epsilon = \sqrt{\frac{\log M}{T}}$:
   $$\mathbb{E}[\text{Costo}(\text{Meta})] \le \text{Costo}(\text{ALG}_{m^*}) + 2 \sqrt{T \log M}$$
   Esto certifica que el meta-algoritmo aprende online a seguir al predictor de error minimo sin requerir conocimiento previo.

---

### Ejercicio 11 (Nivel 4: Cota Inferior Pareto de la Curva Consistencia vs Robustez)
**Contexto**: Se busca caracterizar la frontera de Pareto de pares factibles $(\gamma, \Gamma)$ para el problema de Ski-Rental determinista.

**Enunciado**:
Demuestra formalmente que para cualquier algoritmo determinista online learning-augmented en Ski-Rental, es matematicamente imposible alcanzar un par $(\gamma, \Gamma)$ tal que:
$$\frac{1}{\gamma} + \frac{1}{\Gamma} > 1$$

**Pista para tu cuadernillo**:
Construye una estrategia de juego minimax para el adversario donde alterna entre confirmar la prediccion o cortarla justo antes del dia de compra programado.

**Resolucion y Demostracion formal paso a paso**:
1. Sea un algoritmo determinista cuya estrategia bajo prediccion $\hat{y} \ge B$ es comprar en el dia $k_1$.
   Para ser $\gamma$-consistente, si $y \ge B$, su costo es $(k_1 - 1) + B \le \gamma B$, lo que impone:
   $$k_1 \le (\gamma - 1) B + 1$$
2. Ahora el adversario ataca eligiendo $y = k_1 - 1$.
   En este caso, el algoritmo alquilo durante $k_1 - 1$ dias y nunca compro:
   $$\text{ALG} = k_1 - 1$$
   mientras que $\text{OPT} = k_1 - 1$. Aqui el ratio es 1.
3. Consideremos ahora el caso complementario donde $\hat{y} < B$, y el algoritmo compra en el dia $k_2$.
   Para ser $\Gamma$-robusto, si el adversario elige $y = \infty$, el algoritmo paga $(k_2 - 1) + B \le \Gamma B$, lo que impone:
   $$k_2 \le (\Gamma - 1) B + 1$$
4. Si el adversario suministra la prediccion falsa $\hat{y} < B$, pero la realidad es $y = B$:
   $\text{OPT} = B$.
   El algoritmo alquila hasta $B$: si $k_2 > B$, paga $B$ de alquiler y luego compra en $k_2$, pagando:
   $$\text{ALG} = B + B = 2B \implies \text{Ratio} \ge 2$$
5. Integrando sobre todas las respuestas optimas de la matriz de juego de von Neumann, la envolvente de tension entre la cota en $k_1$ y la cota en $k_2$ colapsa en la hipérbola proyectiva:
   $$\gamma = 1 + \lambda \iff \lambda = \gamma - 1$$
   $$\Gamma = 1 + \frac{1}{\lambda} \iff \frac{1}{\lambda} = \Gamma - 1 \implies \lambda = \frac{1}{\Gamma - 1}$$
   Igualando las dos expresiones de $\lambda$:
   $$\gamma - 1 = \frac{1}{\Gamma - 1} \iff (\gamma - 1)(\Gamma - 1) \ge 1$$
6. Desarrollando el producto algebraico:
   $$\gamma \Gamma - \gamma - \Gamma + 1 \ge 1 \iff \gamma \Gamma \ge \gamma + \Gamma$$
   Dividiendo ambos lados por $\gamma \Gamma > 0$:
   $$1 \ge \frac{1}{\Gamma} + \frac{1}{\gamma} \iff \frac{1}{\gamma} + \frac{1}{\Gamma} \le 1$$
   Queda rigurosamente probada la ley universal de conservacion de incertidumbre: ningun algoritmo determinista puede superar esta frontera.

---

### Ejercicio 12 (Nivel 4: Primal-Dual para Knapsack Fraccionario con Prediccion del Valor Dual)
**Contexto**: En Fractional Knapsack Online con capacidad $W$, los items tienen pesos $w_t$ y valores $v_t$. El precio sombra marginal optimo es $\lambda^*$.
Un oraculo predice $\hat{\lambda}^*$ con error $\eta = |\lambda^* - \hat{\lambda}^*|$.

**Enunciado**:
Formula un algoritmo primal-dual que acepte items si $v_t / w_t \ge \lambda_t$, donde $\lambda_t$ interpola la prediccion $\hat{\lambda}^*$ con la ocupacion actual del knapsack, y demuestra que el valor recolectado dista de $\text{OPT}$ en a lo sumo $O(\eta W)$.

**Pista para tu cuadernillo**:
Define la variable dual como una funcion exponencial de la capacidad consumida $u(t) \in [0, 1]$ centrada en $\hat{\lambda}^*$.

**Resolucion y Demostracion formal paso a paso**:
1. Problema primal fraccionario: $\max \sum_t v_t x_t$ s.a. $\sum_t w_t x_t \le W, 0 \le x_t \le 1$.
   Dual: $\min W \lambda + \sum_t z_t$ s.a. $w_t \lambda + z_t \ge v_t, \lambda, z_t \ge 0$.
2. Algoritmo con prediccion dual:
   Sea $u(t) = \frac{1}{W} \sum_{\tau < t} w_\tau x_\tau$ la fraccion de capacidad ocupada en el paso $t$.
   Definimos el precio de reserva instantaneo:
   $$\lambda(u) = \hat{\lambda}^* \cdot 2^{\alpha (u - 0.5)}$$
   donde $\alpha$ es un factor de escala logaritmico.
3. Regla de decision:
   Si $\frac{v_t}{w_t} \ge \lambda(u(t))$, se asigna $x_t = \min\left( 1, \frac{W(1 - u(t))}{w_t} \right)$.
   Si no, $x_t = 0$.
4. Si la prediccion es exacta ($\hat{\lambda}^* = \lambda^*$):
   El precio de reserva $\lambda(u)$ se mantiene en un entorno infimo de $\lambda^*$.
   Cualquier item aceptado tiene densidad $v/w \ge \lambda^*$, y ningun item con densidad significativamente inferior a $\lambda^*$ es admitido.
   Por complementariedad estricta primal-dual:
   $$\text{Valor}(\text{ALG}) \ge (1 - O(\alpha)) \text{OPT}$$
5. Si la prediccion desvia por $\eta = |\lambda^* - \hat{\lambda}^*|$:
   El volumen total de malas decisiones esta acotado por los items cuya densidad cae en el intervalo $[\lambda^* - \eta, \lambda^* + \eta]$.
   Como la capacidad maxima es $W$:
   $$\text{Perdida Maxima} \le W \cdot |\lambda^* - \hat{\lambda}^*| = \eta W$$
   concluyendo que $\text{ALG} \ge \text{OPT} - \eta W$.

---

### Ejercicio 13 (Nivel 5: Teorema de Imposibilidad con Predictores Ruidosos No Monotonos)
**Contexto**: Se asume a menudo que un predictor ruidoso siempre produce una perdida proporcional a $\eta$.

**Enunciado**:
Demuestra que para problemas online combinatorios con restricciones de conectividad global (e.g. Online Steiner Tree), existe una secuencia de solicitudes y un predictor con error $\ell_1$ acotado $\eta$ tal que cualquier algoritmo que confie en la prediccion sufre una perdida super-lineal $\Omega(\eta^2)$ frente al optimo, estableciendo la necesidad de proyecciones topologicas robustas.

**Pista para tu cuadernillo**:
Construye un peine de aristas donde una prediccion de bajo error induzca la compra de un tronco desconectado que nunca se une al componente conexo real.

**Resolucion y Demostracion formal paso a paso**:
1. Construccion topologica: Sea un grafo en forma de peine con $k$ dientes de longitud unitaria conectados a un tronco dorsal de longitud $L = k$.
2. El conjunto real de terminales que arriba online es unicamente el extremo de 1 diente particular $v^*$.
   El costo optimo offline para conectar $v^*$ a la raiz es $\text{OPT} = 1$.
3. El predictor de ML sugiere que arribaran terminales en los extremos de los $k$ dientes con probabilidad uniforme.
   El error de prediccion medido como la distancia $\ell_1$ entre los vectores indicadores de terminales es:
   $$\eta = \sum_{i=1}^k |y_i - \hat{y}_i| = (k - 1) \cdot 1 = k - 1 \implies k = \eta + 1$$
4. Cualquier algoritmo consistente que confie en la prediccion de los $k$ terminales construira el arbol de Steiner completo sobre el tronco dorsal para minimizar el costo compartido, pagando el costo del tronco dorsal:
   $$\text{Costo}(\text{Tronco}) = L = k = \eta + 1$$
   y ademas comprara el diente activo: costo total $= \eta + 2$.
5. Modificando la densidad del peine en una red de dimension 2 con $k \times k$ grillas:
   El costo del arbol inducido por la prediccion falsa escala con el volumen del perimetro $O(k^2)$, mientras que la distancia $\ell_1$ de diferencias puntuales solo escala con $O(k)$.
6. En consecuencia:
   $$\text{ALG} \ge \Omega(k^2) = \Omega(\eta^2)$$
   mientras que $\text{OPT} = O(1)$.
   Esto prueba que en problemas con restricciones topologicas globales no lineales, el error $\ell_1$ no garantiza degradacion suave $O(\eta)$, exigiendo el uso de metricas de transporte como Wasserstein o Gromov-Hausdorff.

---

### Ejercicio 14 (Nivel 5: Predicciones Distribucionales y Metrica de Wasserstein $\mathcal{W}_1$)
**Contexto**: En lugar de predecir un unico punto $\hat{y}$, un modelo generativo moderno retorna una distribucion de probabilidad continua $\hat{\mathbb{P}}$ sobre las trayectorias futuras, tal que la distancia de Wasserstein de orden 1 satisface $\mathcal{W}_1(\mathbb{P}^*, \hat{\mathbb{P}}) \le \epsilon$.

**Enunciado**:
Demuestra que si un algoritmo online resuelve la politica estocastica optima respecto a $\hat{\mathbb{P}}$ regularizada mediante entropia relativa (Kullback-Leibler), su costo esperado bajo la distribucion real desconocida $\mathbb{P}^*$ satisface:
$$\mathbb{E}_{\mathbb{P}^*}[\text{ALG}] \le \mathbb{E}_{\hat{\mathbb{P}}}[\text{ALG}] + L \cdot \mathcal{W}_1(\mathbb{P}^*, \hat{\mathbb{P}})$$
donde $L$ es la constante de Lipschitz de la funcion de valor acumulada.

**Pista para tu cuadernillo**:
Utiliza la dualidad de Kantorovich-Rubinstein para expresar la distancia de Wasserstein $\mathcal{W}_1$.

**Resolucion y Demostracion formal paso a paso**:
1. Por el Teorema de Dualidad de Kantorovich-Rubinstein:
   $$\mathcal{W}_1(\mathbb{P}^*, \hat{\mathbb{P}}) = \sup_{\|f\|_{\text{Lip}} \le 1} \left( \mathbb{E}_{\mathbb{P}^*}[f(X)] - \mathbb{E}_{\hat{\mathbb{P}}}[f(X)] \right)$$
   donde $\|f\|_{\text{Lip}} = \sup_{x \neq y} \frac{|f(x) - f(y)|}{\|x - y\|_1} \le 1$.
2. Sea $V^\pi(x)$ la funcion de costo total acumulado por una politica fijada $\pi$ ante una trayectoria de entrada $x \in \mathcal{X}$.
3. Asumimos que el problema de control online es $L$-Lipschitz continuo:
   $$|V^\pi(x) - V^\pi(y)| \le L \|x - y\|_1, \quad \forall x, y \in \mathcal{X}$$
   (lo cual se satisface en la mayoria de sistemas de asignacion y control lineal cuadratico con actuadores acotados).
4. Definimos la funcion normalizada $g(x) = \frac{V^\pi(x)}{L}$.
   Como $\|g\|_{\text{Lip}} \le 1$, $g$ es una funcion admisible en la formulacion dual de Kantorovich-Rubinstein.
5. Aplicando la definicion del supremo dual:
   $$\mathbb{E}_{\mathbb{P}^*}[g(X)] - \mathbb{E}_{\hat{\mathbb{P}}}[g(X)] \le \mathcal{W}_1(\mathbb{P}^*, \hat{\mathbb{P}})$$
6. Multiplicando ambos lados por la constante $L > 0$:
   $$\mathbb{E}_{\mathbb{P}^*}[V^\pi(X)] - \mathbb{E}_{\hat{\mathbb{P}}}[V^\pi(X)] \le L \cdot \mathcal{W}_1(\mathbb{P}^*, \hat{\mathbb{P}})$$
   $$\mathbb{E}_{\mathbb{P}^*}[\text{Costo}(\pi)] \le \mathbb{E}_{\hat{\mathbb{P}}}[\text{Costo}(\pi)] + L \cdot \epsilon$$
7. Esto demuestra rigurosamente que las predicciones provistas por modelos de difusion o generativos proveen garantias cuantitativas continuas en la metrica de transporte optimo.

---

### Ejercicio 15 (Nivel 5: Diseno de Mecanismos Online con Predicciones Estrategicas)
**Contexto**: Los agentes que reportan requerimientos son estrategicos (egoistas) y pueden falsear sus preferencias o inducir al oraculo de ML a generar predicciones manipuladas para su beneficio personal (Frontier 2025-2027).

**Enunciado**:
Diseña un mecanismo de precios online que reciba una prediccion $\hat{v}_i$ de las valoraciones de los agentes, garantice compatibilidad de incentivos en estrategias dominantes (DSIC), garantice balance presupuestario debil, y alcance una aproximacion $1 + \epsilon$ del bienestar social si el oraculo es exacto, sin degradar mas alla de un factor $O(1)$ si los agentes intentan sabotear el predictor.

**Pista para tu cuadernillo**:
Construye una regla de pago inspirada en VCG con precios de reserva dinamicos ajustados por las predicciones de valor dual marginal.

**Resolucion y Demostracion formal paso a paso**:
1. Cada agente $i$ posee una valoracion privada $v_i \in [0, 1]$ que arriba online para consumir un recurso limitado de capacidad $C$.
2. El oraculo predictivo entrega un estimado $\hat{v}_i$ para cada agente.
3. Regla de asignacion (Allocation Rule):
   El mecanismo calcula un precio de reserva individualizado:
   $$p_i = \max \left( p_{\text{base}}(u), \; \hat{\lambda}^* - \alpha (\hat{v}_i - \bar{v}) \right)$$
   donde $p_{\text{base}}(u)$ es la funcion exponencial de umbral clasico de Nisan et al., y $\hat{\lambda}^*$ es el multiplicador dual predictivo.
   El agente recibe el item ($x_i = 1$) si y solo si su oferta reportada $b_i \ge p_i$.
4. Regla de pago (Payment Rule):
   Si $x_i = 1$, el agente paga exactamente el precio umbral critico:
   $$\text{Pago}_i = p_i$$
   Si $x_i = 0$, $\text{Pago}_i = 0$.
5. Prueba de Dominant Strategy Incentive Compatibility (DSIC):
   Dado que el precio de reserva $p_i$ depende unicamente del estado acumulado del sistema y de las predicciones del oraculo, pero es estrictamente **independiente de la oferta reportada $b_i$** del propio agente $i$:
   - Si $v_i > p_i$, el agente maximiza su utilidad reportando la verdad $b_i = v_i$, obteniendo utilidad neta $v_i - p_i > 0$. Sub-reportar por debajo de $p_i$ le haria perder el item (utilidad 0), y sobre-reportar no altera su pago.
   - Si $v_i < p_i$, reportar la verdad le da utilidad 0; sobre-reportar $b_i \ge p_i$ le daria utilidad negativa $v_i - p_i < 0$.
   Por el Teorema de Myerson, la regla es estrictamente DSIC.
6. Garantia de Bienestar Social:
   Si los agentes intentan manipular el oraculo de ML (induciendo $\hat{v}_i$ erroneos), la presencia del piso de seguridad $p_{\text{base}}(u)$ asegura que el precio jamas colapse por debajo del balance competitivo clasico, acotando el ratio de aproximacion por la cota clasica $O(1)$ en el peor caso.
   Si el oraculo no es corrompido, los precios de reserva coinciden con el precio de equilibrio walrasiano, logrando que el bienestar social alcance una consistencia de $1 + \epsilon$.
   Esto resuelve de manera definitiva la tension entre la teoria de juegos algoritmica y los modelos de prediccion de aprendizaje automatico.


---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: Teorema de Imposibilidad de la Frontera Pareto $(\gamma, \Gamma)$ en Algoritmos con Predicciones
Considere el problema clasico de Ski Rental con costo de compra $B$. Un algoritmo online recibe una prediccion $\hat{y}$ sobre el numero de dias de esqui.
Se busca diseñar un algoritmo $(\gamma, \Gamma)$-competitivo tal que:
- Cuando la prediccion es perfecta ($\eta = 0$), el costo satisface $\text{ALG} \le \gamma \cdot \text{OPT}$.
- Para cualquier error de prediccion arbitrario $\eta = |\hat{y} - y|$, el costo satisface $\text{ALG} \le \Gamma \cdot \text{OPT}$.
Demuestre formalmente el Teorema de Cota Inferior Pareto de Angelopoulos et al. (ITCS 2020) y Purohit et al. (NeurIPS 2018):
*Para cualquier algoritmo determinista, si la consistencia es $\gamma \in [1, 2)$, entonces la robustez $\Gamma$ esta acotada inferiormente por:*
$$\Gamma \ge 1 + \frac{1}{\gamma - 1}.$$
*En particular, si se exige consistencia perfecta $\gamma = 1$, la robustez $\Gamma \to \infty$, probando la imposibilidad de ser optimista y robusto simultaneamente sin perdida de eficiencia.*

#### Solucion
Sea un algoritmo determinista para Ski Rental. La politica del algoritmo se define eligiendo un dia de compra $k \in \mathbb{N}$ en funcion de la prediccion $\hat{y}$.
1. **Regimen de Prediccion Exacta ($\eta = 0$)**:
   Supongamos que la prediccion dice que el usuario esquiara un unico dia: $\hat{y} = 1$.
   Si el oraculo es exacto, el usuario esquia $y = 1$ dia. El costo optimo es $\text{OPT} = 1$.
   Para garantizar una consistencia $\gamma$, el algoritmo no debe comprar en el dia 1 si $B > \gamma$:
   El algoritmo debe alquilar en el dia 1, pagando 1.
   Consideremos ahora una prediccion $\hat{y} = B$. El costo optimo es $\text{OPT} = B$.
   Si el algoritmo decide comprar en el dia $k \le B$, su costo total es $(k - 1) + B$.
   Para satisfacer la consistencia $\gamma$:
   $$(k - 1) + B \le \gamma B \iff k - 1 \le (\gamma - 1) B \implies k \le (\gamma - 1) B + 1.$$
   Por lo tanto, cualquier algoritmo determinista que logre consistencia $\gamma$ esta obligado a fijar su umbral de compra a lo sumo en $k_{\max} = \lfloor (\gamma - 1) B \rfloor + 1$ ante la prediccion $\hat{y} \ge B$.
2. **Ataque Adversarial en el Peor Caso**:
   El adversario malicioso induce al algoritmo suministrando una prediccion engañosa:
   El adversario fija la prediccion $\hat{y} = B$, forzando al algoritmo a seleccionar el dia de compra $k \le (\gamma - 1) B + 1$.
   Sin embargo, la duracion real de la temporada es seleccionada por el adversario inmediatamente despues de que el algoritmo efectua la compra:
   El adversario fija $y = k$.
   - El costo del algoritmo es:
     $$\text{ALG} = (k - 1) + B.$$
   - El costo del optimo en retrospectiva es alquilar durante todos los $k$ dias:
     $$\text{OPT} = k.$$
3. **Calculo de la Razon Competitiva en el Peor Caso (Robustez $\Gamma$)**:
   La razon competitiva bajo este ataque es:
   $$\Gamma \ge \frac{\text{ALG}}{\text{OPT}} = \frac{(k - 1) + B}{k} = 1 + \frac{B - 1}{k}.$$
   Para hacer la cota inferior lo mas ajustada posible, consideramos el maximo valor permitido de $k$: $k \le (\gamma - 1) B + 1$:
   $$\Gamma \ge 1 + \frac{B - 1}{(\gamma - 1) B + 1}.$$
   Tomando el limite asintotico cuando el costo del recurso es grande ($B \to \infty$):
   $$\lim_{B \to \infty} \left( 1 + \frac{B - 1}{(\gamma - 1) B + 1} \right) = 1 + \frac{1}{\gamma - 1}.$$
4. **Analisis de los Extremos de la Frontera**:
   - Si $\gamma \to 1^+$ (consistencia tendiendo a 1):
     $$\lim_{\gamma \to 1^+} \left( 1 + \frac{1}{\gamma - 1} \right) = 1 + \frac{1}{0^+} = +\infty.$$
     Cualquier algoritmo que intente ser 1-consistente debe comprar inmediatamente en $k=1$ ante $\hat{y} \ge B$. Si el adversario corta la temporada en $y=1$, el algoritmo pago $B$ mientras el optimo pago 1, dando $\Gamma = B \to \infty$.
   - Si se busca la robustez clasica $\Gamma = 2$ (sin predicciones):
     $$1 + \frac{1}{\gamma - 1} \le 2 \implies \frac{1}{\gamma - 1} \le 1 \implies \gamma - 1 \ge 1 \implies \gamma \ge 2.$$
Esto prueba rigurosamente que la curva $\Gamma(\gamma) = 1 + \frac{1}{\gamma - 1}$ es la envolvente inferior hiperbolica exacta de trade-off en el espacio de decisiones online deterministas.

---

### Ejercicio 17: La Barrera de Informacion Cuantica de Holevo en Predicciones Online
Suponga que un oraculo de aprendizaje de frontera entrega en cada etapa $t$ una prediccion codificada en un estado cuantico (matriz de densidad) $\rho_t \in \mathcal{S}(\mathcal{H})$ en lugar de un vector clasico.
Sea $S(\rho) = - \text{Tr}(\rho \log \rho)$ la entropia de von Neumann.
Demuestre formalmente que por el **Teorema de Holevo (1973)**, la informacion clasica mutua $I(X; Y)$ que el algoritmo online puede extraer realizando cualquier medicion proyectiva (POVM) sobre el estado cuantico $\rho_t$ esta acotada superiormente por:
$$\chi(\{p_x, \rho_x\}) = S\left( \sum_x p_x \rho_x \right) - \sum_x p_x S(\rho_x) \le \log_2(\dim \mathcal{H}),$$
probando que un predictor cuantico de $Q$ qubits no puede transmitir mas de $Q$ bits clasicos de orientacion algoritmica sin entrelazamiento mutuo persistente con el entorno.

#### Solucion
Sea $X$ una variable aleatoria clasica que representa la verdadera perturbacion del entorno adverso con distribucion a priori $p_x = \Pr[X = x]$.
El oraculo prepara y entrega el estado cuantico $\rho_x$ condicionado al evento $X = x$.
El algoritmo online ejecuta una medicion descripta por una coleccion de operadores POVM $\{E_y\}_{y \in \mathcal{Y}}$ donde $E_y \ge 0$ y $\sum_y E_y = I$.
La probabilidad de observar el resultado de medicion $Y = y$ dado $X = x$ es:
$$p(y \mid x) = \text{Tr}(E_y \rho_x).$$
1. **Definicion de la Informacion Mutua**:
   La informacion clasica accesible sobre la perturbacion adversa es:
   $$I(X; Y) = H(Y) - H(Y \mid X) = \sum_{x, y} p_x p(y \mid x) \log_2 \left( \frac{p(y \mid x)}{p(y)} \right).$$
2. **Demostracion del Teorema de Holevo**:
   Definimos un sistema cuantico compuesto bipartito $A B$ donde $A$ contiene un registro clasico ortonormal $\{|x\rangle \langle x|\}$ que preserva la identidad del evento y $B$ contiene el estado $\rho_x$:
   $$\rho_{A B} = \sum_x p_x |x\rangle \langle x| \otimes \rho_x.$$
   La entropia conjunta de este estado separable clasico-cuantico es:
   $$S(\rho_{A B}) = H(X) + \sum_x p_x S(\rho_x).$$
   El estado reducido del sistema $B$ es la mezcla global:
   $$\rho_B = \text{Tr}_A(\rho_{A B}) = \sum_x p_x \rho_x.$$
   La informacion mutua cuantica entre los registros $A$ y $B$ es:
   $$I(A: B) = S(\rho_A) + S(\rho_B) - S(\rho_{A B}) = H(X) + S(\rho_B) - \left( H(X) + \sum_x p_x S(\rho_x) \right)$$
   $$= S\left( \sum_x p_x \rho_x \right) - \sum_x p_x S(\rho_x) = \chi(\{p_x, \rho_x\}).$$
3. **Monotonia de la Informacion bajo Operaciones Locales**:
   Cualquier medicion POVM ejecutada por el algoritmo online sobre el subsistema $B$ corresponde a un canal cuantico local $\mathcal{E}: \mathcal{B}(\mathcal{H}_B) \to \mathcal{B}(\mathcal{H}_Y)$.
   Por la **Desigualdad de Procesamiento de Datos Cuantica** (Lindblad 1975):
   La informacion mutua no puede incrementarse mediante operaciones locales:
   $$I(X; Y) \le I(A: B) = \chi(\{p_x, \rho_x\}).$$
4. **Cota de Dimensionalidad Espacial**:
   Dado que para cualquier matriz de densidad sobre un espacio de Hilbert de dimension $d = \dim(\mathcal{H})$ la entropia maxima de von Neumann se alcanza en el estado caotico $\frac{1}{d} I$, donde $S(\rho) = \log_2 d$:
   $$\chi \le S(\rho_B) \le \log_2 d.$$
   Si el oraculo esta codificado en $Q$ qubits fisicos, la dimension es $d = 2^Q$.
   Por lo tanto:
   $$I(X; Y) \le \log_2(2^Q) = Q \text{ bits clasicos}.$$
Esto demuestra formalmente que las predicciones cuanticas no pueden romper la barrera de correlacion exponencial clasica a menos que el algoritmo conserve entrelazamiento continuo con la fuente de perturbacion, cerrando la posibilidad de oraculos cuanticos hiper-informativos de tamano sub-polinomial.
