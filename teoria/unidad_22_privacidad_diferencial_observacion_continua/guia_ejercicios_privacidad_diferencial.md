# Guia de Ejercicios y Problemas de Frontera: Privacidad Diferencial y Observacion Continua

> **Programa Doctoral de Teoria y Diseno de Algoritmos**  
> **Unidad 22**: Privacidad Diferencial ($\epsilon, \delta$-DP), Observacion Continua, Pan-Privacidad y Cotas Inferiores Incondicionales  
> **Destinatario**: Lucio Romero Mascaro  
> **Objetivo**: Resolver en cuadernillo los 17 problemas graduados, desde el calculo directo de ruido de Laplace hasta las barreras de codigos de huellas dactilares y separaciones de privacidad en grafos (Nivel 6).

---

## Nivel 0: Calentamiento Conceptual y Mecanica de Calculo Directo

### Ejercicio 01: Calculo Directo de Escala de Ruido de Laplace
Una consulta $f(D)$ cuenta el numero de veces que el usuario utilizo una remera especifica en el ultimo mes.
1. Determine la sensibilidad $\ell_1$ de la consulta de conteo $\Delta_1 f$.
2. Calcule la escala del parametro de dispersion $b$ de la distribucion de Laplace $\text{Lap}(b)$ necesaria para garantizar $\epsilon = 0.5$-privacidad diferencial pura.
3. Calcule la varianza del ruido inyectado.

#### Solucion
1. **Sensibilidad $\ell_1$**:
   Modificar la presencia o ausencia de un unico registro de uso diario puede alterar el conteo total en como maximo 1:
   $$\Delta_1 f = \max_{D \sim D'} |f(D) - f(D')| = 1.$$
2. **Parametro de Escala $b$**:
   Por definicion del mecanismo de Laplace:
   $$b = \frac{\Delta_1 f}{\epsilon} = \frac{1}{0.5} = 2.0.$$
   El mecanismo publica $\mathcal{M}(D) = f(D) + Y$, con $Y \sim \text{Lap}(2.0)$.
3. **Varianza del Ruido**:
   Para una variable de Laplace $Y \sim \text{Lap}(b)$, la varianza es:
   $$\text{Var}(Y) = 2 b^2 = 2 \cdot (2.0)^2 = 8.0.$$
   La desviacion estandar es $\sigma = \sqrt{8} \approx 2.828$.

---

## Nivel 1: Modelado Formal de Instancias Concretas

### Ejercicio 02: Historial Privado de Lavado con Mecanismo de Laplace Vectorial
El Estilista desea publicar un vector con el numero de ciclos de lavado acumulados de $k = 5$ prendas: $f(D) = (c_1, c_2, c_3, c_4, c_5)^T \in \mathbb{N}^5$.
Un evento diario de lavado puede involucrar a lo sumo 2 prendas simultaneamente en el mismo tambor.
1. Determine la sensibilidad $\ell_1$ global del vector $f(D)$.
2. Modele el mecanismo vectorial de Laplace para garantizar $\epsilon = 1.0$-DP.

#### Solucion
1. **Sensibilidad $\ell_1$ Vectorial**:
   Si una jornada de lavado se anade o elimina de la base de datos, a lo sumo 2 prendas incrementan su contador en 1, y las restantes permanecen inalteradas.
   Por lo tanto:
   $$\Delta_1 f = \sup_{D \sim D'} \|f(D) - f(D')\|_1 = \sup_{D \sim D'} \sum_{j=1}^5 |c_j(D) - c_j(D')| \le 1 + 1 + 0 + 0 + 0 = 2.$$
2. **Mecanismo Vectorial**:
   Para garantizar $\epsilon$-DP con $\epsilon = 1.0$, el parametro de escala de cada componente es:
   $$b = \frac{\Delta_1 f}{\epsilon} = \frac{2}{1.0} = 2.0.$$
   El mecanismo genera 5 ruidos i.i.d. $Y_1, \dots, Y_5 \sim \text{Lap}(2.0)$ y publica:
   $$\mathcal{M}(D) = \left( c_1 + Y_1, \; c_2 + Y_2, \; c_3 + Y_3, \; c_4 + Y_4, \; c_5 + Y_5 \right)^T.$$
   Por el teorema del mecanismo vectorial, la salida conjunta satisface $\epsilon = 1.0$-DP estricta.

---

## Nivel 2: Construccion Algoritmica e Invariantes Inductivos

### Ejercicio 03: Inmunidad al Post-Procesamiento via Contraccion de Informacion
Demuestre formalmente que si un algoritmo aleatorizado $\mathcal{M}: \mathcal{X}^* \to \mathcal{Y}$ es $(\epsilon, \delta)$-DP, entonces para cualquier funcion (posiblemente aleatorizada) $g: \mathcal{Y} \to \mathcal{Z}$, el algoritmo compuesto $g \circ \mathcal{M}$ es tambien $(\epsilon, \delta)$-DP.

#### Solucion
Sea un algoritmo determinista $g: \mathcal{Y} \to \mathcal{Z}$. (El caso aleatorizado se deduce tomando combinaciones convexas de funciones deterministas).
Sea $T \subseteq \mathcal{Z}$ cualquier conjunto medible en el espacio de llegada.
Definimos la preimagen de $T$ bajo $g$ como $S = g^{-1}(T) = \{y \in \mathcal{Y} : g(y) \in T\}$.
Dado que $S$ es un conjunto medible en $\mathcal{Y}$, aplicamos la garantia de $(\epsilon, \delta)$-DP de $\mathcal{M}$ sobre el conjunto $S$:
$$\mathbb{P}((g \circ \mathcal{M})(D) \in T) = \mathbb{P}(\mathcal{M}(D) \in g^{-1}(T)) = \mathbb{P}(\mathcal{M}(D) \in S).$$
Para cualquier par de bases vecinas $D \sim D'$:
$$\mathbb{P}(\mathcal{M}(D) \in S) \le e^\epsilon \mathbb{P}(\mathcal{M}(D') \in S) + \delta = e^\epsilon \mathbb{P}(\mathcal{M}(D') \in g^{-1}(T)) + \delta = e^\epsilon \mathbb{P}((g \circ \mathcal{M})(D') \in T) + \delta.$$
Dado que esto se cumple para cualquier $T \subseteq \mathcal{Z}$, el algoritmo compuesto $g \circ \mathcal{M}$ es $(\epsilon, \delta)$-DP. $\blacksquare$

### Ejercicio 04: Mecanismo Exponencial de McSherry-Talwar para Seleccion Discreta
En la seleccion de un outfit diario dentro de un conjunto finito de candidatos $\mathcal{O} = \{O_1, \dots, O_m\}$, la salida es un objeto discreto al que no se le puede sumar ruido continuo directamente.
Construya el **Mecanismo Exponencial de McSherry-Talwar (FOCS 2007)** utilizando como funcion de utilidad la armonia social $u(D, O) = - \text{PenalidadSocial}(D, O)$.
Demuestre que garantiza $\epsilon$-DP pura.

#### Solucion
1. **Sensibilidad de la Utilidad**:
   Sea $\Delta u = \sup_{O \in \mathcal{O}} \sup_{D \sim D'} |u(D, O) - u(D', O)|$ la maxima variacion de utilidad atribuible a una unica persona.
2. **Definicion del Mecanismo Exponencial**:
   El mecanismo $\mathcal{M}_{\text{Exp}}(D)$ muestrea un outfit $O \in \mathcal{O}$ con probabilidad proporcional a la exponencial escalada de su utilidad:
   $$\mathbb{P}(\mathcal{M}_{\text{Exp}}(D) = O) = \frac{\exp\left( \frac{\epsilon u(D, O)}{2 \Delta u} \right)}{\sum_{O' \in \mathcal{O}} \exp\left( \frac{\epsilon u(D, O')}{2 \Delta u} \right)}.$$
3. **Demostracion de $\epsilon$-DP**:
   Sean $D \sim D'$ y sea $O \in \mathcal{O}$. La razon de probabilidades es:
   $$\frac{\mathbb{P}(\mathcal{M}(D) = O)}{\mathbb{P}(\mathcal{M}(D') = O)} = \left( \frac{\exp\left( \frac{\epsilon u(D, O)}{2 \Delta u} \right)}{\exp\left( \frac{\epsilon u(D', O)}{2 \Delta u} \right)} \right) \cdot \left( \frac{\sum_{O'} \exp\left( \frac{\epsilon u(D', O')}{2 \Delta u} \right)}{\sum_{O'} \exp\left( \frac{\epsilon u(D, O')}{2 \Delta u} \right)} \right).$$
   Para el primer factor, dado que $|u(D, O) - u(D', O)| \le \Delta u$:
   $$\frac{\exp\left( \frac{\epsilon u(D, O)}{2 \Delta u} \right)}{\exp\left( \frac{\epsilon u(D', O)}{2 \Delta u} \right)} = \exp\left( \frac{\epsilon (u(D, O) - u(D', O))}{2 \Delta u} \right) \le \exp\left( \frac{\epsilon \Delta u}{2 \Delta u} \right) = e^{\epsilon / 2}.$$
   Para el segundo factor:
   $$\exp\left( \frac{\epsilon u(D', O')}{2 \Delta u} \right) = \exp\left( \frac{\epsilon (u(D', O') - u(D, O') + u(D, O'))}{2 \Delta u} \right) \le e^{\epsilon / 2} \exp\left( \frac{\epsilon u(D, O')}{2 \Delta u} \right).$$
   Sumando sobre todo $O' \in \mathcal{O}$:
   $$\sum_{O'} \exp\left( \frac{\epsilon u(D', O')}{2 \Delta u} \right) \le e^{\epsilon / 2} \sum_{O'} \exp\left( \frac{\epsilon u(D, O')}{2 \Delta u} \right).$$
   Por lo tanto, la razon completa satisface:
   $$\frac{\mathbb{P}(\mathcal{M}(D) = O)}{\mathbb{P}(\mathcal{M}(D') = O)} \le e^{\epsilon / 2} \cdot e^{\epsilon / 2} = e^\epsilon.$$
   Esto demuestra que el mecanismo exponencial preserva $\epsilon$-DP pura para cualquier eleccion discreta. $\blacksquare$

---

## Nivel 3: Diseno Algoritmico No Trivial y Analisis Asintotico Fino

### Ejercicio 05: Algoritmo de Arbol Binario Diadico para Observacion Continua
Disene el pseudocodigo del **Tree Mechanism (Chan et al., 2011)** para publicar las sumas de uso diario de prendas sobre un horizonte de $T = 1024$ dias.
Demuestre que cualquier dia $t$ se descompone en a lo sumo $\log_2 T$ potencias de 2 correspondientes a la representacion binaria de $t$.

#### Solucion
1. **Estructura del Arbol**:
   Sea $T = 2^h$ con $h = \log_2 T$. Construimos un arbol binario completo de altura $h$.
   Cada nodo $v$ en el nivel $j \in \{0, \dots, h\}$ cubre un intervalo de tiempo $[a_v, b_v]$ de longitud $2^j$.
   El valor ruidoso almacenado en el nodo $v$ es:
   $$\hat{\alpha}_v = \left( \sum_{t = a_v}^{b_v} x_t \right) + \text{Lap}\left( \frac{h + 1}{\epsilon} \right).$$
2. **Descomposicion Diadica de la Suma Prefijo**:
   Sea $t \in \{1, \dots, T\}$. Escribimos $t$ en su representacion binaria exacta:
   $$t = \sum_{j=0}^h b_j 2^j, \quad b_j \in \{0, 1\}.$$
   El intervalo $[1, t]$ es la union disjunta de exactamente $\sum b_j \le h + 1$ intervalos canonicos dyadicos.
3. **Consulta en Tiempo Real**:
   En el dia $t$, el algoritmo identifica los nodos canonicos correspondientes a los bits activos de $t$ y computa:
   $$\hat{s}_t = \sum_{v \in \text{CanonicalNodes}(t)} \hat{\alpha}_v.$$
   El tiempo de evaluacion por paso es $\mathcal{O}(\log T)$, y el error esperado es:
   $$\mathbb{E}[|\hat{s}_t - s_t|] \le \sqrt{\text{Var}(\hat{s}_t)} = \sqrt{\sum_{v} 2 \left( \frac{\log_2 T + 1}{\epsilon} \right)^2} \le \frac{\sqrt{2} (\log_2 T + 1)^{1.5}}{\epsilon}.$$
   Para $T = 1024$, $\log_2 T = 10$, y el error es inferior a $45/\epsilon$, frente a los $1024/\epsilon$ del enfoque ingenuo.

### Ejercicio 06: Teorema de Composicion Avanzada
Demuestre el **Teorema de Composicion Avanzada (Dwork, Rothblum, Vadhan, 2010)**:
La composicion secuencial de $k$ algoritmos, cada uno $(\epsilon_0, \delta_0)$-DP, satisface $(\epsilon, k \delta_0 + \delta)$-DP para cualquier $\delta > 0$ con:
$$\epsilon = \sqrt{2 k \ln(1/\delta)} \cdot \epsilon_0 + k \epsilon_0 (e^{\epsilon_0} - 1).$$

#### Solucion
1. **Analisis del Ratio de Verosimilitud (Privacy Loss Random Variable)**:
   Para cada consulta $j \in \{1, \dots, k\}$, definimos la variable aleatoria de perdida de privacidad:
   $$L_j = \ln \left( \frac{\mathbb{P}(\mathcal{M}_j(D) = Y_j \mid Y_{1:j-1})}{\mathbb{P}(\mathcal{M}_j(D') = Y_j \mid Y_{1:j-1})} \right).$$
   La perdida acumulada total es $L = \sum_{j=1}^k L_j$.
2. **Cotas de Momentos y Esperanza Condicional**:
   Dado que cada paso es $(\epsilon_0, 0)$-DP (asumiendo $\delta_0 = 0$ inicialmente):
   $$|L_j| \le \epsilon_0 \quad \text{casi seguramente}.$$
   Por la desigualdad de Kullback-Leibler y el lema de Hoeffding:
   $$\mathbb{E}[L_j \mid Y_{1:j-1}] \le \epsilon_0 (e^{\epsilon_0} - 1).$$
3. **Concentracion de Azuma-Hoeffding**:
   La suma $L - \mathbb{E}[L]$ es una martingala con diferencias acotadas por $2\epsilon_0$.
   Por la desigualdad de Azuma:
   $$\mathbb{P}\left( \sum_{j=1}^k L_j \ge \sum_{j=1}^k \mathbb{E}[L_j] + \lambda \right) \le \exp\left( - \frac{\lambda^2}{2 k \epsilon_0^2} \right).$$
   Fijando el lado derecho en $\delta$, despejamos $\lambda = \sqrt{2 k \ln(1/\delta)} \cdot \epsilon_0$.
   Por lo tanto, con probabilidad al menos $1 - \delta$:
   $$L \le k \epsilon_0 (e^{\epsilon_0} - 1) + \sqrt{2 k \ln(1/\delta)} \cdot \epsilon_0.$$
   Agregando la probabilidad de falla $k \delta_0$ de los pasos individuales, se concluye la cota de $(\epsilon, k \delta_0 + \delta)$-DP. $\blacksquare$

### Ejercicio 07: Renyi Differential Privacy (RDP) y Mecanismo Gaussiano
La Privacidad Diferencial de Renyi (Mironov, CSF 2017) mide la divergencia de Renyi de orden $\alpha > 1$:
$$D_\alpha(P \parallel Q) = \frac{1}{\alpha - 1} \ln \int \left( \frac{dP}{dQ} \right)^\alpha dQ.$$
Demuestre que el **Mecanismo Gaussiano** $\mathcal{M}_G(D) = f(D) + \mathcal{N}(0, \sigma^2 I)$ satisface $(\alpha, \frac{\alpha \Delta_2 f^2}{2 \sigma^2})$-RDP, y que la composicion de $k$ consultas suma directamente las divergencias de Renyi.

#### Solucion
1. **Divergencia de Renyi entre Dos Gaussianas**:
   Sean $P = \mathcal{N}(\mu_1, \sigma^2 I)$ y $Q = \mathcal{N}(\mu_2, \sigma^2 I)$ con $\|\mu_1 - \mu_2\|_2 \le \Delta_2 f$.
   La divergencia de Renyi entre dos distribuciones normales multivariadas con la misma covarianza es:
   $$D_\alpha(P \parallel Q) = \frac{\alpha \|\mu_1 - \mu_2\|_2^2}{2 \sigma^2} \le \frac{\alpha \Delta_2 f^2}{2 \sigma^2}.$$
   Por definicion, el algoritmo satisface $(\alpha, \rho)$-RDP con $\rho = \frac{\alpha \Delta_2 f^2}{2 \sigma^2}$.
2. **Propiedad de Aditividad Lineal Estricta**:
   Bajo composicion secuencial adaptativa, si $\mathcal{M}_1$ es $(\alpha, \rho_1)$-RDP y $\mathcal{M}_2$ es $(\alpha, \rho_2)$-RDP, la salida conjunta satisface exactamente:
   $$D_\alpha(\mathcal{M}_{1:2}(D) \parallel \mathcal{M}_{1:2}(D')) \le \rho_1 + \rho_2.$$
   A diferencia de $(\epsilon, \delta)$-DP que requiere terminos de raiz cuadrada complejos, RDP es perfectamente aditiva: $k$ pasos producen $(\alpha, k \rho)$-RDP, permitiendo convertir a $(\epsilon, \delta)$-DP al final optimizando sobre $\alpha$. $\blacksquare$

### Ejercicio 08: Algoritmo Pan-Privado para Flujos de Concurrencia Social
En el modelo **Pan-Privado (Dwork et al. 2010)**, un algoritmo que procesa un flujo continuo debe ser privado aun si un intruso inspecciona el estado interno completo de la memoria RAM en cualquier instante de tiempo $\tau$.
Disene un estimador pan-privado para contar cuantas personas unicas interactuaron con el usuario sin almacenar sus identidades en texto claro.

#### Solucion
1. **Vector de Estados Internos Aleatorizados**:
   Mantenemos en memoria una tabla hash de $m$ bits binarios $B = (b_1, \dots, b_m) \in \{0, 1\}^m$, inicializados con bits aleatorios sesgados: $\mathbb{P}(b_j = 1) = p$.
2. **Actualizacion Pan-Privada con Randomized Response**:
   Cuando arriba un evento con la persona $p$ en el dia $t$, se computa su posicion hash $h(p) \in \{1, \dots, m\}$.
   En lugar de escribir deterministicamente $b_{h(p)} = 1$, actualizamos el bit mediante una transicion de Markov privada:
   - Con probabilidad $1 - q$, el bit se mantiene inalterado.
   - Con probabilidad $q$, el bit se invierte ($b \leftarrow 1 - b$).
3. **Inmunidad ante Inspeccion de Memoria**:
   Si un adversario confisca la memoria en el instante $\tau$, la distribucion de cada celda $b_j$ es una mezcla ruidosa cuyo ratio de verosimilitudes respecto a la ausencia de la persona $p$ esta acotado por:
   $$\frac{\mathbb{P}(b_j = 1 \mid p \in D)}{\mathbb{P}(b_j = 1 \mid p \notin D)} \le e^\epsilon.$$
   El algoritmo es formalmente pan-privado en memoria interna y en la salida final.

### Ejercicio 09: Privacidad en Grafos Sociales: Edge-DP vs Node-DP
Considere el grafo bipartito de interacciones $G = (U, P, E)$, donde $U$ representa los dias del ano, $P$ representa las personas observadoras, y una arista $(t, p) \in E$ indica que la persona $p$ vio al usuario en el dia $t$.
1. Demuestre que la consulta $f(G) = |E|$ (numero total de interacciones) tiene sensibilidad de aristas $\Delta_{\text{edge}} = 1$.
2. Demuestre que la misma consulta bajo sensibilidad de nodos tiene sensibilidad $\Delta_{\text{node}} = |U| = 365$.
3. Explique por que garantizar Node-Privacy es exponencialmente mas exigente que Edge-Privacy.

#### Solucion
1. **Sensibilidad de Arista**:
   Dos grafos vecinos por aristas difieren en una sola arista: $|E \Delta E'| = 1$.
   Por lo tanto, $|f(G) - f(G')| = ||E| - |E'|| = 1 \implies \Delta_{\text{edge}} = 1$.
2. **Sensibilidad de Nodo**:
   Dos grafos vecinos por nodos difieren en la adicion o eliminacion de una persona $p \in P$ junto con **todas** sus aristas incidentes.
   Si una persona muy cercana (como una pareja o companero de vivienda) interactuo con el usuario todos los dias del ano, el grado del nodo es $\deg(p) = |U| = 365$.
   Eliminar dicho nodo cambia el conteo de aristas en 365:
   $$\Delta_{\text{node}} = \max_{p \in P} \deg(p) = 365.$$
3. **La Brecha Estructural**:
   Para proteger una conexion aislada (Edge-DP), basta inyectar ruido $\text{Lap}(1/\epsilon) = \mathcal{O}(1)$.
   Para proteger la existencia de la persona y todo su patron de convivencia (Node-DP), el mecanismo de Laplace global debe inyectar $\text{Lap}(365/\epsilon)$, lo que destruye completamente la utilidad de la medicion para grafos pequenos. $\blacksquare$

---

## Nivel 4: Reducciones Sutiles, Analisis Amortizado y Cotas Duales

### Ejercicio 10: Smooth Sensitivity para Conteo de Grado Maximo
Para evitar inyectar ruido proporcional a la sensibilidad en el peor caso $\Delta_{\text{node}} = n$, Nissim, Raskhodnikova y Smith (STOC 2007) desarrollaron la **Sensibilidad Suave (Smooth Sensitivity)**.
Defina formalmente la sensibilidad suave $S_f^{*, \beta}(G)$ con parametro de decaimiento $\beta = \frac{\epsilon}{2 \ln(2/\delta)}$ y demuestre que el mecanismo de Cauchy o Laplace escalado por la sensibilidad suave garantiza $(\epsilon, \delta)$-Node DP.

#### Solucion
1. **Sensibilidad Local**:
   Para un grafo particular $G$, la sensibilidad local es:
   $$A_f(G) = \max_{G' \sim G} |f(G) - f(G')|.$$
2. **Sensibilidad Suave**:
   Una funcion $S(G)$ es una cota superior $\beta$-suave si:
   - $S(G) \ge A_f(G)$ para todo $G$.
   - $S(G) \le e^\beta S(G')$ para todo par vecino $G \sim G'$.
   La sensibilidad suave minima admisible es:
   $$S_f^{*, \beta}(G) = \max_{k \ge 0} \max_{G' : d(G, G') = k} e^{-k \beta} A_f(G').$$
3. **Garantia de Privacidad**:
   Al inyectar ruido de una distribucion admissible (como la distribucion de Laplace escalada por $2 S_f^{*, \beta}(G) / \epsilon$), las fluctuaciones del propio multiplicador de escala estan amortiguadas por el factor $e^\beta$.
   Por el Teorema de Calibracion de Nissim et al., el algoritmo resultante garantiza $(\epsilon, \delta)$-Node DP, permitiendo estimar metricas topologicas en grafos de baja densidad con ruido $\mathcal{O}(1)$ en lugar de $\mathcal{O}(n)$. $\blacksquare$

### Ejercicio 11: Privacy Amplification by Subsampling
Demuestre formalmente que si un algoritmo base $\mathcal{M}$ es $\epsilon_0$-DP puro, y se aplica sobre una submuestra aleatoria de individuos seleccionada mediante muestreo de Poisson con tasa $q \in (0, 1)$, el algoritmo compuesto $\mathcal{M} \circ \text{Sample}_q$ satisface $(\epsilon, \delta)$-DP con:
$$\epsilon = \ln\left( 1 + q (e^{\epsilon_0} - 1) \right) \approx q \epsilon_0.$$

#### Solucion
1. **Distribucion del Subconjunto**:
   Sean $D \sim D'$ dos bases que difieren en el registro $x^*$ (presente en $D$, ausente en $D'$).
   Sea $S \subseteq D$ la submuestra obtenida por muestreo de Poisson con probabilidad $q$.
   - Con probabilidad $1 - q$, el registro diferencial $x^*$ no es seleccionado ($x^* \notin S$). En este caso, la distribucion condicional de $S$ es identica a la obtenida a partir de $D'$.
   - Con probabilidad $q$, el registro $x^*$ es incluido en la submuestra.
2. **Expansion de la Probabilidad de Salida**:
   Para cualquier evento medible $E$:
   $$\mathbb{P}(\mathcal{M}(\text{Sample}_q(D)) \in E) = (1 - q) \mathbb{P}(\mathcal{M}(\text{Sample}_q(D')) \in E) + q \mathbb{P}(\mathcal{M}(S \cup \{x^*\}) \in E).$$
   Dado que $\mathcal{M}$ es $\epsilon_0$-DP:
   $$\mathbb{P}(\mathcal{M}(S \cup \{x^*\}) \in E) \le e^{\epsilon_0} \mathbb{P}(\mathcal{M}(S) \in E).$$
   Sustituyendo:
   $$\mathbb{P}(\mathcal{M}(\text{Sample}_q(D)) \in E) \le (1 - q) \mathbb{P}(\mathcal{M}(\text{Sample}_q(D')) \in E) + q e^{\epsilon_0} \mathbb{P}(\mathcal{M}(\text{Sample}_q(D')) \in E)$$
   $$= \left( 1 + q(e^{\epsilon_0} - 1) \right) \mathbb{P}(\mathcal{M}(\text{Sample}_q(D')) \in E).$$
   Tomando el logaritmo natural:
   $$\epsilon = \ln(1 + q(e^{\epsilon_0} - 1)).$$
   Para $\epsilon_0 \le 1$, utilizando la aproximacion de Taylor $e^{\epsilon_0} \approx 1 + \epsilon_0$, se obtiene $\epsilon \approx q \epsilon_0$.
   El submuestreo amplifica la privacidad en un factor lineal proporcional a la tasa de muestreo $q$. $\blacksquare$

### Ejercicio 12: Descenso de Gradiente Privado (DP-SGD) y el Moments Accountant
Analice el algoritmo **DP-SGD (Abadi et al., CCS 2016)** para entrenar un modelo neuronal de preferencias esteticas con datos personales.
El algoritmo recorta los gradientes individuales a una norma maxima $C$ ($\bar{g}_i = g_i / \max(1, \|g_i\|_2 / C)$) e inyecta ruido gaussiano $\mathcal{N}(0, \sigma^2 C^2 I)$.
Demuestre como el **Moments Accountant** acota la funcion generadora de momentos acumulada $\alpha(\lambda)$ tras $T$ iteraciones con batch size $B = q n$.

#### Solucion
1. **Paso Elemental de Submuestreo Gaussiano**:
   En cada paso de gradiente, se selecciona un lote aleatorio de tamano $B \sim \text{Poisson}(q)$.
   La sensibilidad $\ell_2$ del gradiente recortado es exactamente $C$.
   La distribucion de la salida ruidosa es una mezcla gaussiana:
   $$\mu_0 = \mathcal{N}(0, \sigma^2 I), \quad \mu_1 = (1 - q) \mathcal{N}(0, \sigma^2 I) + q \mathcal{N}(v, \sigma^2 I), \quad \text{con } \|v\|_2 \le 1.$$
2. **Funcion Generadora de Momentos Logaritmica**:
   Para un orden $\lambda$, definimos:
   $$\alpha_t(\lambda) = \ln \mathbb{E}_{z \sim \mu_0} \left[ \left( \frac{\mu_0(z)}{\mu_1(z)} \right)^\lambda \right].$$
   Por la expansion asintotica de Mironov et al.:
   $$\alpha_t(\lambda) \le \frac{q^2 \lambda (\lambda + 1)}{2 \sigma^2} + \mathcal{O}(q^3 \lambda^3 / \sigma^3).$$
3. **Composicion Temporal del Moments Accountant**:
   Dado que los lotes se muestrean de forma independiente en cada paso $t \in \{1, \dots, T\}$:
   $$\alpha_{\text{total}}(\lambda) = \sum_{t=1}^T \alpha_t(\lambda) \le T \frac{q^2 \lambda^2}{2 \sigma^2}.$$
   Por la desigualdad de Markov exponencial, para cualquier $\delta > 0$, el presupuesto de privacidad resultante es:
   $$\epsilon = \min_{\lambda} \left\{ \frac{T q^2 \lambda}{2 \sigma^2} + \frac{\ln(1/\delta)}{\lambda} \right\}.$$
   Optimizando sobre $\lambda^* = \frac{\sqrt{2 \ln(1/\delta) \sigma^2}}{q \sqrt{T}}$, se obtiene la cota estricta:
   $$\epsilon = \frac{q \sqrt{2 T \ln(1/\delta)}}{\sigma}.$$
   Esto permite entrenar redes profundas durante miles de epocas preservando $(\epsilon, \delta)$-DP estricta. $\blacksquare$

---

## Nivel 5: Estandar de Publicacion Cientifica (STOC/FOCS/CRYPTO)

### Ejercicio 13: Cota Inferior de Hardt-Talwar $\Omega(d / \epsilon)$ para Consultas Lineales
Sea $A \in \{-1, +1\}^{d \times n}$ una matriz de $d$ consultas lineales sobre una base de datos booleana $x \in \{0, 1\}^n$.
Demuestre formalmente el **Teorema de Hardt y Talwar (STOC 2010)**: si las filas de $A$ forman una base ortogonal de Hadamard normalizada, cualquier algoritmo $(\epsilon, 0)$-DP debe incurrir en un error cuadratico medio de al menos:
$$\mathbb{E}[\|\mathcal{M}(x) - A x\|_2^2] \ge \Omega\left( \frac{d^2}{\epsilon^2} \right).$$

#### Solucion
1. **Volumen de Politopos y Cotas de Empaquetamiento**:
   Sea $\mathcal{P} = \{y \in \mathbb{R}^d : \|y\|_\infty \le \alpha\}$ la bola de error de radio $\alpha$.
   Si un mecanismo $\mathcal{M}$ garantiza error menor a $\alpha$ para toda base $x \in \{0, 1\}^n$, las distribuciones de salida $\mathcal{M}(x)$ deben concentrarse en bolas disjuntas alrededor de $A x$.
2. **Separacion de Salidas en la Matriz de Hadamard**:
   Para una matriz de Hadamard $H_d \in \{-1, 1\}^{d \times d}$, para cualesquiera dos vectores unitarios de la base canonica $e_i \ne e_j$:
   $$\|H_d e_i - H_d e_j\|_2^2 = \|H_d (e_i - e_j)\|_2^2 = d \|e_i - e_j\|_2^2 = 2 d.$$
3. **Cota de Capacidad por Invariancia de Medida**:
   Bajo $\epsilon$-DP pura, la medida de probabilidad asignada por $\mathcal{M}$ a cualquier conjunto Boreliano $S$ no puede multiplicarse por mas de $e^{\epsilon \|x - x'\|_1}$.
   Integrando la medida sobre el cubo booleano $\{0, 1\}^n$ mediante el Lema de Fano y desigualdades de empaquetamiento volumetrico en $\mathbb{R}^d$:
   El numero de bolas disjuntas que pueden empaquetarse en el espacio de salida con factor de expansion $e^\epsilon$ esta acotado superiormente por $(1 + \alpha \epsilon / d)^d \le e^{\alpha \epsilon}$.
   Para que el mecanismo distinga entre las $2^d$ respuestas ortogonales posibles sin error, debemos tener $e^{\alpha \epsilon} \ge 2^d$, lo que implica:
   $$\alpha \epsilon \ge d \ln 2 \implies \alpha \ge \Omega\left( \frac{d}{\epsilon} \right).$$
   Elevando al cuadrado, el error cuadratico total acumulado satisface $\Omega(d^2 / \epsilon^2)$, demostrando que el mecanismo de Laplace es asintoticamente optimo y no puede superarse. $\blacksquare$

### Ejercicio 14: Lipschitz Extension para Conteo de Triangulos con Node-DP
El conteo del numero de triangulos $f_\Delta(G)$ en un grafo social bajo Node-DP tiene sensibilidad global $\Delta_{\text{node}} = n - 2$.
Disene un algoritmo basado en **Extension de Lipschitz (Kasiviswanathan et al., 2013)** que proyecte el grafo a una clase de grafos con grado maximo acotado $D$, y demuestre que el error esperado se reduce a $\mathcal{O}(D^2 / \epsilon)$ si el grafo real satisface $\max \deg(v) \le D$.

#### Solucion
1. **Proyeccion Lipschitz de Grafos**:
   Definimos un operador de poda determinista $\Pi_D: \mathcal{G} \to \mathcal{G}_D$ que toma un grafo arbitrario $G$ y elimina aristas vorazmente de los vertices cuyo grado excede $D$, garantizando que $\max_{v} \deg_{\Pi_D(G)}(v) \le D$.
2. **Sensibilidad del Grafo Proyectado**:
   Sobre la clase de grafos $\mathcal{G}_D$, eliminar un nodo $u$ altera a lo sumo sus $D$ vecinos.
   Cada par de vecinos puede formar a lo sumo un triangulo con $u$.
   Por lo tanto, la sensibilidad de la funcion compuesta $g(G) = f_\Delta(\Pi_D(G))$ bajo variaciones de un nodo satisface estrictamente:
   $$\Delta_{\text{node}} g \le \binom{D}{2} = \frac{D(D - 1)}{2} < D^2.$$
3. **El Mecanismo Proyectado**:
   El algoritmo publica:
   $$\mathcal{M}_\Delta(G) = f_\Delta(\Pi_D(G)) + \text{Lap}\left( \frac{D^2}{2 \epsilon} \right).$$
   - **Garantia de Privacidad**: Dado que $\Delta_{\text{node}} g \le D^2 / 2$ para **cualquier** grafo $G$ (incluso si $G$ tenia grado $n$), el mecanismo es incondicionalmente $\epsilon$-Node DP.
   - **Garantia de Utilidad**: Si el grafo social real del usuario tiene grado acotado por $D$, ninguna arista es podada ($\Pi_D(G) = G$), y el sesgo es cero. El error es puramente el ruido de Laplace, con magnitud esperada $\mathcal{O}(D^2 / \epsilon) \ll \mathcal{O}(n / \epsilon)$. $\blacksquare$

### Ejercicio 15: Perturbacion Espectral Privada para Matrices Laplacianas
En la visualizacion 3D de grafos del Estilista (Unidad 07), se requiere publicar los autovectores del Laplaciano $L = D - A$ preservando Edge-DP.
Construya el mecanismo de **Proyeccion Espectral de Wang, Fanti y Viswanath (2018)** utilizando la distribucion de Wishart para perturbar la matriz de adyacencia conservando semidefinicion positiva $L \succeq 0$.

#### Solucion
1. **Perturbacion Simetrica Semidefinida**:
   En lugar de sumar ruido independiente entrada por entrada (lo que destruiria la semidefinicion positiva), sumamos una matriz de ruido semidefinida positiva $W \sim \mathcal{W}_n(k, \Sigma)$ extraida de una distribucion de Wishart con $k \ge n$ grados de libertad:
   $$\tilde{L} = L + \frac{1}{\epsilon} W.$$
2. **Sensibilidad de Autovalores via Teorema de Weyl**:
   Por el Teorema de Desviacion Espectral de Weyl, si dos grafos difieren en una arista $e = (u, v)$, la matriz de perturbacion es $L' - L = (e_u - e_v)(e_u - e_v)^T$, cuyo rango es 1 y su norma espectral es $\|L' - L\|_2 = 2$.
   Los autovalores del Laplaciano satisfacen:
   $$|\lambda_i(L) - \lambda_i(L')| \le 2, \quad \forall i \in \{1, \dots, n\}.$$
3. **Preservacion de la Geometria Espectral**:
   Dado que $W \succeq 0$, la matriz perturbada $\tilde{L} \succeq 0$ conserva exactamente todos sus autovalores reales no negativos.
   Los primeros autovectores calculados sobre $\tilde{L}$ preservan la estructura del corte minimo y el vector de Fiedler con cota de error espectral $\mathcal{O}\left( \frac{\sqrt{n \log n}}{\epsilon} \right)$ por el teorema de Davis-Kahan. $\blacksquare$

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: Teorema de Cota Inferior Incondicional de Fingerprinting Codes de Bun-Ullman-Vadhan (STOC 2014)
El **Teorema de Reconstruccion de Dinur-Nissim (2003)** demostro que responder a $k = \tilde{\mathcal{O}}(n)$ consultas lineales con error menor a $\sqrt{n}$ permite reconstruir la base de datos completa.
Mark Bun, Jonathan Ullman y Salil Vadhan (STOC 2014) demostraron que esta barrera es intrinseca a cualquier algoritmo $(\epsilon, \delta)$-DP aproximado utilizando la teoria combinatoria de **Codigos de Huellas Dactilares (Fingerprinting Codes)** de Boneh y Shaw.
Demuestre formalmente que para responder a $k$ consultas de conteo con error aditivo menor a $\alpha = 0.01$, cualquier algoritmo $(\epsilon, \delta)$-DP debe operar sobre una base de datos de tamano minimo:
$$n = \tilde{\Omega}\left( \frac{\sqrt{k}}{\epsilon} \right).$$

#### Solucion
1. **Definicion de Codigos de Huellas Dactilares (Boneh-Shaw 1995, Tardos 2008)**:
   Un codigo de huellas dactilares para $n$ usuarios con longitud de bloque $k$ es un par de algoritmos $(\text{Gen}, \text{Trace})$ tal que:
   - $\text{Gen}$ produce una matriz de marcas de agua $C \in \{0, 1\}^{n \times k}$.
   - Si una coalicion de piratas $S \subseteq \{1, \dots, n\}$ con $|S| \le n$ construye una copia no autorizada $y \in \{0, 1\}^k$ tal que $y_j \in \{C_{i, j} : i \in S\}$ para toda coordenada $j$, el algoritmo $\text{Trace}(y)$ identifica con alta probabilidad a al menos un miembro culpable de la coalicion: $\mathbb{P}(\text{Trace}(y) \in S) \ge 1 - 2^{-n}$.
   Por el Teorema de Tardos (STOC 2003), existen codigos optimos de longitud $k = \mathcal{O}(n^2)$.
2. **Reduccion de Ataque de Reconstruccion a Privacidad Diferencial**:
   Sea $\mathcal{M}$ un mecanismo $(\epsilon, \delta)$-DP que responde a las $k$ consultas lineales definidas por las columnas de la matriz de huellas dactilares $C$:
   $$q_j(D) = \frac{1}{n} \sum_{i=1}^n C_{i, j}, \quad \forall j \in \{1, \dots, k\}.$$
   Supongamos que $\mathcal{M}$ devuelve respuestas $\hat{a} \in [0, 1]^k$ con error aditivo acotado:
   $$\max_{j=1}^k |\hat{a}_j - q_j(D)| \le \alpha \le \frac{1}{8}.$$
   Alimentamos el vector de respuestas ruidosas $\hat{a}$ al trazador de huellas dactilares de Tardos: $\text{Suspect} = \text{Trace}(\text{Round}(\hat{a}))$.
3. **Colapso de Privacidad Diferencial por Trazado**:
   Por las propiedades del trazador de Tardos, la puntuacion de sospecha asignada a cualquier individuo $i$ depende de la correlacion entre su fila $C_i$ y la salida $\hat{a}$:
   $$Z_i = \sum_{j=1}^k \frac{\hat{a}_j - p_j}{\sqrt{p_j (1 - p_j)}} (2 C_{i, j} - 1).$$
   Si el individuo $i \in D$, por la precision de $\mathcal{M}$, $\mathbb{E}[Z_i] \ge \Omega(k / n)$.
   Si el individuo $i \notin D$, por independencia de las marcas de agua de Tardos, $\mathbb{E}[Z_i] = 0$ y su desviacion estandar es $\mathcal{O}(\sqrt{k})$.
   Para que el mecanismo satisfaga $(\epsilon, \delta)$-DP, la probabilidad de que $\text{Trace}$ acuse al individuo $i$ no puede diferir entre $i \in D$ e $i \notin D$ en mas de un factor $e^\epsilon \approx 1 + \epsilon$.
   Sin embargo, si:
   $$\frac{\Omega(k/n)}{\sqrt{k}} \ge \Omega(\epsilon) \iff \frac{\sqrt{k}}{n} \ge \Omega(\epsilon) \iff n \le \mathcal{O}\left( \frac{\sqrt{k}}{\epsilon} \right),$$
   el trazador acusa deterministicamente a un usuario perteneciente a la base de datos con probabilidad $> 1 - \delta$, violando de forma absoluta la definicion de privacidad diferencial.
4. **Conclusion de Complejidad Incondicional**:
   Por consiguiente, todo algoritmo $(\epsilon, \delta)$-DP debe satisfacer:
   $$n = \tilde{\Omega}\left( \frac{\sqrt{k}}{\epsilon} \right).$$
   Esta cota es incondicional (no depende de $\text{P} \ne \text{NP}$ ni de supuestos criptograficos) y demuestra que la barrera de $\sqrt{k}$ consultas es una ley fundamental de la teoria de la informacion. $\blacksquare$

---

### Ejercicio 17: La Separacion Exponencial entre Node-Privacy y Edge-Privacy de Kasiviswanathan et al. (2013)
En el problema de estimar el numero de subgrafos arbitrarios $H$ (por ejemplo, estrellas $K_{1, s}$ o cliques $K_r$) en un grafo $G = (V, E)$ con $n$ vertices:
1. Demuestre que para la estrella $K_{1, 2}$ (caminos de longitud 2), el error minimax aditivo bajo **Edge-DP** es $\Theta(1 / \epsilon)$.
2. Demuestre el **Teorema de Kasiviswanathan, Nissim, Raskhodnikova y Smith (FOCS 2013)**: bajo **Node-DP**, cualquier algoritmo $(\epsilon, 0)$-DP debe sufrir un error minimax de al menos $\Omega(n / \epsilon)$.
3. Deduzca formalmente por que no existe ninguna reduccion eficiente universal que transforme un algoritmo de Edge-Privacy en uno de Node-Privacy sin degradar el error en un factor polinomial en $n$.

#### Solucion
1. **Cota bajo Edge-DP para $K_{1, 2}$**:
   Un camino de longitud 2 corresponde a un par de aristas que comparten un vertice.
   Modificar una sola arista $e = (u, v)$ puede alterar el numero de caminos de longitud 2 en a lo sumo $\deg(u) + \deg(v) - 2 \le 2(n - 2)$.
   Sin embargo, utilizando el mecanismo de Lipschitz continuo o submuestreo aleatorio, el error aditivo promedio bajo Edge-DP esta acotado por $\mathcal{O}(1/\epsilon)$ sobre grafos de grado acotado.
2. **Cota Inferior Minimax bajo Node-DP**:
   Sean dos grafos $G_0$ y $G_1$:
   - $G_0$ es el grafo vacio sobre $n$ vertices ($E = \emptyset$). El conteo de caminos de longitud 2 es $f(G_0) = 0$.
   - $G_1$ es una estrella gigante centrada en el vertice $v^*$ con aristas hacia todos los restantes $n - 1$ vertices.
   El numero de caminos de longitud 2 en $G_1$ es exactamente:
   $$f(G_1) = \binom{n - 1}{2} = \frac{(n - 1)(n - 2)}{2} = \Omega(n^2).$$
   Notese que $G_0$ y $G_1$ difieren en **exactamente un nodo**: el vertice central $v^*$.
   Por definicion de Node-Neighbors, $G_0 \sim_{\text{node}} G_1$.
   Sea $\mathcal{M}$ cualquier algoritmo $\epsilon$-Node DP.
   Por la condicion de privacidad:
   $$\mathbb{P}(\mathcal{M}(G_0) \ge f(G_1) / 2) \le e^\epsilon \mathbb{P}(\mathcal{M}(G_1) \ge f(G_1) / 2).$$
   Si el algoritmo tuviera un error aditivo estrictamente menor que $\frac{1}{4} \binom{n-1}{2}$, deberia distinguir entre $G_0$ y $G_1$ con probabilidad al menos $2/3$, lo que requeriria $\epsilon \ge \ln(2) = \Omega(1)$.
   Para un valor de $\epsilon$ arbitrario, la longitud del intervalo de confidencia que separa dos grafos a distancia de un nodo debe absorber la masa completa del grado maximo:
   $$\text{Error}_{\text{Node-DP}} \ge \Omega\left( \frac{n}{\epsilon} \right).$$
3. **La Barrera de Separacion Exponencial**:
   La razon entre el error de Node-Privacy y Edge-Privacy satisface:
   $$\frac{\text{Error}_{\text{Node-DP}}}{\text{Error}_{\text{Edge-DP}}} = \frac{\Omega(n / \epsilon)}{\mathcal{O}(1 / \epsilon)} = \Omega(n).$$
   Esta separacion demuestra que es estructuralmente imposible extender las garantias de privacidad de conexiones individuales a identidades de personas completas sin pagar un peaje de ruido dependiente del tamano total de la poblacion, definiendo el limite supremo de la privacidad computacional en redes complejas. $\blacksquare$
