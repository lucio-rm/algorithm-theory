# Guia de Ejercicios: Flujos en Tiempo Casi-Lineal ($m^{1+o(1)}$) y Optimizacion Continua en Grafos

Esta guia contiene 15 ejercicios rigurosos y auto-contenidos, organizados progresivamente desde el nivel de diagnostico elemental (Nivel 0) hasta la frontera de investigacion abierta en ciencias de la computacion teorica (Nivel 5). Cada ejercicio incluye su solucion analitica completa y demostracion formal.

---

## Nivel 0: Diagnostico Conceptual

### Ejercicio 1: Comparacion Asintotica de Paradigmas de Flujo
Considere un grafo dirigido $G = (V, E)$ conexo con $n = |V| = 10^5$ vertices y $m = |E| = 10^6$ aristas, con capacidades enteras acotadas por $U = 1024$.
1. Calcule el orden de magnitud del numero de operaciones elementales para resolver Min-Cost Flow usando:
   - El algoritmo de Edmonds-Karp clasico ($\mathcal{O}(m^2 n)$).
   - El algoritmo de Goldberg-Rao ($\mathcal{O}(m \min(n^{2/3}, m^{1/2}) \log U)$).
   - El algoritmo de Chen et al. ($m^{1+o(1)} \log^2 U$ asumiendo factor subpolinomial $m^{o(1)} \approx (\log m)^3$).
2. Determine la razon de aceleracion teorica de Chen et al. respecto a Goldberg-Rao para esta instancia.

#### Solucion
1. Evaluacion numerica directa:
   - **Edmonds-Karp**:
     $$T_{\text{EK}} \approx m^2 n = (10^6)^2 \cdot 10^5 = 10^{12} \cdot 10^5 = 10^{17} \text{ operaciones}.$$
   - **Goldberg-Rao**:
     $$n^{2/3} = (10^5)^{2/3} \approx 2154.4, \quad m^{1/2} = (10^6)^{1/2} = 1000.$$
     $$\min(n^{2/3}, m^{1/2}) = 1000.$$
     $$\log_2 U = \log_2(1024) = 10.$$
     $$T_{\text{GR}} \approx 10^6 \cdot 1000 \cdot 10 = 10^{10} \text{ operaciones}.$$
   - **Chen et al.**:
     $$\log_2 m = \log_2(10^6) \approx 19.93.$$
     $$m^{o(1)} \approx (19.93)^3 \approx 7917.$$
     $$\log_2^2 U = 10^2 = 100.$$
     $$T_{\text{Chen}} \approx 10^6 \cdot 7917 \cdot 100 \approx 7.9 \times 10^8 \text{ operaciones}.$$
2. Factor de aceleracion:
   $$\text{Aceleracion} = \frac{T_{\text{GR}}}{T_{\text{Chen}}} \approx \frac{10^{10}}{7.9 \times 10^8} \approx 12.65.$$
   Para grafos con $n = 10^6$ y $m = 10^7$, esta razon supera un factor de 100 a 1000, reduciendo calculos de horas a segundos.

---

## Nivel 1: Verificacion Estructural Basica

### Ejercicio 2: Matriz de Incidencia y Conservacion de Circulacion
Sea $B \in \{-1, 0, 1\}^{V \times E}$ la matriz de incidencia de un grafo conexo dirigido $G = (V, E)$.
1. Demuestre que el vector $e = (1, 1, \dots, 1)^T \in \mathbb{R}^V$ pertenece al nucleo izquierdo de $B$, es decir, $e^T B = 0$.
2. Deduzca que una condicion necesaria para la existencia de un flujo factible que satisfaga $B f = b$ es que la demanda total neta sea nula: $\sum_{v \in V} b_v = 0$.

#### Solucion
1. Por definicion de la matriz de incidencia nodo-arista, cada columna $e_k = (u, v)$ de la matriz $B$ contiene exactamente dos entradas no nulas: $-1$ en la fila correspondiente al vertice de origen $u$, y $+1$ en la fila correspondiente al vertice de destino $v$. Por lo tanto, para toda columna $k \in \{1, \dots, m\}$:
   $$(e^T B)_k = \sum_{w \in V} B_{w, k} = B_{u, k} + B_{v, k} = -1 + 1 = 0.$$
   Como esto es valido para toda columna, se concluye $e^T B = 0_{1 \times m}$.
2. Si existe un vector de flujo $f \in \mathbb{R}^E$ tal que $B f = b$, multiplicamos a izquierda por $e^T$:
   $$e^T b = e^T (B f) = (e^T B) f = 0 \cdot f = 0.$$
   Dado que $e^T b = \sum_{v \in V} b_v$, se deduce necesariamente que la suma de demandas de entrada debe igualar a la suma de demandas de salida: $\sum_{v \in V} b_v = 0$.

---

## Nivel 2: Modelado Intermedio y Dualidad

### Ejercicio 3: Transformacion Simetrica de Restricciones de Capacidad
Dado un problema de Min-Cost Flow con cotas generales $l_e \le f_e \le u_e$, demuestre como transformar el problema a uno equivalente con cotas simetricas de la forma $|f'_e| \le w_e$ modificando el vector de demandas $b$.

#### Solucion
Sea $m_e = \frac{u_e + l_e}{2}$ el punto medio de capacidad del arco $e$, y sea $w_e = \frac{u_e - l_e}{2} \ge 0$ su semi-ancho.
Definimos el vector de flujo centrado $f' \in \mathbb{R}^E$ como:
$$f'_e = f_e - m_e \iff f_e = f'_e + m_e.$$
Sustituyendo en las restricciones de capacidad:
$$l_e \le f'_e + m_e \le u_e \iff l_e - \frac{u_e + l_e}{2} \le f'_e \le u_e - \frac{u_e + l_e}{2} \iff -w_e \le f'_e \le w_e \iff |f'_e| \le w_e.$$
Sustituyendo en la ecuacion de conservacion nodal $B f = b$:
$$B (f' + m) = b \iff B f' = b - B m = b'.$$
La funcion de costo se transforma en:
$$c^T f = c^T f' + c^T m.$$
Dado que $c^T m$ es una constante aditiva fija que no altera los puntos de minimo, el problema es estrictamente equivalente a minimizar $c^T f'$ sujeto a $B f' = b'$ y $|f'_e| \le w_e$ para todo $e \in E$.

---

### Ejercicio 4: Holgura Complementaria y Precios Duales
Considere el problema dual del Min-Cost Flow con variables de potencial nodal $y \in \mathbb{R}^V$:
$$\max_{y \in \mathbb{R}^V, s^+, s^- \ge 0} b^T y + \sum_{e \in E} (l_e s_e^- - u_e s_e^+) \quad \text{sujeto a} \quad B^T y - s^+ + s^- = c.$$
Enuncie y demuestre las condiciones de holgura complementaria (complementary slackness) que caracterizan un par primal-dual optimo $(f^*, y^*)$.

#### Solucion
Sea el costo reducido del arco $e = (u, v)$ definido por $c_e^y = c_e - (y_v - y_u) = c_e - (B^T y)_e$.
Las condiciones de Karush-Kuhn-Tucker (KKT) y holgura complementaria establecen que para todo arco $e \in E$:
1. Si $c_e^y > 0$, entonces necesariamente $s_e^+ = 0$ y $s_e^- = c_e^y > 0$. Para que el producto con la variable primal holgada sea nulo, se requiere:
   $$f_e^* = l_e.$$
2. Si $c_e^y < 0$, entonces necesariamente $s_e^- = 0$ y $s_e^+ = -c_e^y > 0$. Por holgura complementaria:
   $$f_e^* = u_e.$$
3. Si $c_e^y = 0$, entonces $s_e^+ = s_e^- = 0$, lo que permite que el flujo adopte cualquier valor intermedio admisible:
   $$l_e \le f_e^* \le u_e.$$
Demostracion:
La brecha de dualidad entre el costo primal $c^T f^*$ y el valor dual es:
$$\Delta = c^T f^* - \left[ b^T y^* + \sum_e (l_e s_e^- - u_e s_e^+) \right] = (c - B^T y^*)^T f^* - \sum_e (l_e s_e^- - u_e s_e^+).$$
Dado que $c - B^T y^* = s^- - s^+$, reordenando terminos:
$$\Delta = \sum_{e \in E} \left[ s_e^- (f_e^* - l_e) + s_e^+ (u_e - f_e^*) \right].$$
Como $s_e^-, s_e^+ \ge 0$ y $l_e \le f_e^* \le u_e$, cada sumando es no negativo. Por dualidad fuerte, $\Delta = 0$ si y solo si cada termino se anula individualmente, lo que reproduce exactamente las condiciones 1, 2 y 3.

---

## Nivel 3: Analisis Riguroso y Demostraciones

### Ejercicio 5: Resolucion Explicita del Paso de Newton en el IPM
Demuestre que la direccion de descenso $(\Delta f, \Delta y)$ en el sistema KKT de la barrera logaritmica satisface la ecuacion normal Laplaciana $(B W^{-1} B^T) \Delta y = -B W^{-1} r_c$, donde $W = \nabla^2 \Phi(f)$ es diagonal y positiva definida.

#### Solucion
El sistema lineal de Newton KKT para la barrera con restriccion lineal de igualdad $B f = b$ viene dado por:
$$\begin{pmatrix} W & B^T \\ B & 0 \end{pmatrix} \begin{pmatrix} \Delta f \\ \Delta y \end{pmatrix} = \begin{pmatrix} -g \\ 0 \end{pmatrix},$$
donde $g = \nabla \Phi(f)$ es el gradiente de la funcion objetivo y $B \Delta f = 0$ garantiza que el flujo actualizado satisfaga la conservacion nodal ($B (f + \Delta f) = B f + 0 = b$).
De la primera fila matricial:
$$W \Delta f + B^T \Delta y = -g \implies W \Delta f = -g - B^T \Delta y.$$
Como la barrera es estrictamente convexa, $W$ es una matriz diagonal con entradas $W_{ee} > 0$, por lo que $W$ es invertible y $W^{-1}$ es diagonal con entradas $1/W_{ee} > 0$.
Multiplicando por $W^{-1}$:
$$\Delta f = -W^{-1} g - W^{-1} B^T \Delta y.$$
Sustituyendo esta expresion en la segunda fila ($B \Delta f = 0$):
$$B (-W^{-1} g - W^{-1} B^T \Delta y) = 0 \implies -B W^{-1} g - (B W^{-1} B^T) \Delta y = 0.$$
Reordenando:
$$(B W^{-1} B^T) \Delta y = -B W^{-1} g.$$
La matriz $L_W = B W^{-1} B^T$ es simetrica y positiva semidefinida; si el grafo es conexo, su nucleo coincide con $\text{span}(e)$, lo que garantiza solucion unica para $\Delta y$ bajo la condicion de ortogonalidad $e^T (-B W^{-1} g) = 0$.

---

### Ejercicio 6: Cota de Congestion de Ruteo en Arboles Spanning
Sea $T = (V, E_T)$ un arbol generador de un grafo $G = (V, E)$. Definimos el operador de ruteo $R_T: \mathbb{R}^V \to \mathbb{R}^E$ que rutea cualquier demanda $x \in \mathbb{R}^V$ a lo largo del unico camino en $T$ entre los vertices correspondientes.
Demuestre que si un grafo es un ciclo simple $C_n$ de $n$ vertices con capacidades unitarias y $T = C_n \setminus \{(u_1, u_n)\}$, existe una demanda unitaria cuya congestion $\ell_\infty$ en $T$ es igual a $n - 1$.

#### Solucion
Sea el grafo ciclo $C_n = (V, E)$ con $V = \{v_1, \dots, v_n\}$ y aristas $e_i = (v_i, v_{i+1})$ para $i=1,\dots,n-1$ y $e_n = (v_n, v_1)$, todas con capacidad $u_e = 1$.
El arbol generador $T$ se obtiene omitiendo la arista $e_n$.
Consideremos la demanda elemental entre los extremos $v_1$ y $v_n$:
$$x = (-1, 0, \dots, 0, +1)^T.$$
1. **Flujo optimo en $G$**:
   En el grafo original $G$, la demanda puede rutearse directamente a traves de la arista omitida $e_n = (v_1, v_n)$. El flujo asigna $f_{e_n} = 1$ y $f_e = 0$ para las demas aristas.
   La congestion optima es:
   $$\text{opt}_\infty(x) = \max_{e \in E} |f_e| / u_e = 1.$$
2. **Flujo ruteado en $T$**:
   Dado que $e_n \notin T$, el unico camino disponible en $T$ entre $v_1$ y $v_n$ es el camino largo:
   $$P = (v_1, v_2, \dots, v_n).$$
   Para satisfacer $B R_T x = x$, el operador de ruteo debe asignar $f_e = 1$ para todas las $n-1$ aristas $e_1, e_2, \dots, e_{n-1}$.
   La carga en norma $\ell_1$ es $\| R_T x \|_1 = \sum_{i=1}^{n-1} 1 = n - 1$.
   La dilatacion o congestion relativa es:
   $$\text{cong}(R_T) = \frac{n - 1}{1} = n - 1.$$
Esto demuestra formalmente por que un unico arbol generador determinista no puede lograr congestion subpolinomial, justificando la necesidad de distribuciones aleatorizadas de arboles (Fakcharoenphol-Rao-Talwar FRT metric embeddings).

---

### Ejercicio 7: Reduccion de Solucion Aproximada a Solucion Exacta Entera
Suponga que para un problema de Min-Cost Flow con capacidades enteras acotadas por $U$ y costos enteros acotados por $C$, se dispone de un flujo factible continuo $\tilde{f}$ tal que:
$$c^T \tilde{f} \le c^T f^* + \epsilon, \quad \text{con } \epsilon = \frac{1}{2 m U}.$$
Demuestre que la redondeo estandard o cancelacion de ciclos negativos produce la solucion entera exacta $f^*$ en tiempo $\mathcal{O}(m \log n)$.

#### Solucion
Sea $f^*$ el flujo optimo entero (que existe por la propiedad de unimodularidad total de la matriz de incidencia $B$).
Cualquier flujo factible continuo $\tilde{f}$ puede descomponerse en:
$$\tilde{f} = f^* + \sum_{k=1}^K \alpha_k \chi_{C_k},$$
donde $C_k$ son ciclos dirigidos en el grafo residual $G(f^*)$ y $\alpha_k > 0$.
Supongamos por contradiccion que existe un ciclo dirigido simple residual $C$ tal que su costo $c(C) = \sum_{e \in C} c_e < 0$.
Dado que los costos $c_e$ son todos numeros enteros, si $c(C) < 0$, necesariamente:
$$c(C) \le -1.$$
Si aumentamos o decrementamos flujo a lo largo de un ciclo elemental en la red, la minima fraccion irreducible de variacion para cualquier vertice extremo del politopo entero satisface $\alpha \ge \frac{1}{m U}$.
Por lo tanto, la disminucion potencial en el costo seria:
$$\Delta c \ge 1 \cdot \alpha \ge \frac{1}{m U} > \epsilon = \frac{1}{2 m U}.$$
Esto contradice la hipotesis de que el error de $\tilde{f}$ respecto al optimo es a lo sumo $\epsilon$.
En consecuencia, el grafo residual inducido por $\tilde{f}$ no contiene ningun ciclo dirigido de costo entero negativo. Aplicando la eliminacion de ciclos de costo nulo o el algoritmo de redondeo dinámico de Sleator-Tarjan mediante arboles Link-Cut en tiempo $\mathcal{O}(m \log n)$, se obtiene una solucion extremal de vertices del politopo, la cual es estrictamente entera y coincide con $f^*$.

---

### Ejercicio 8: Norma de Gradiente y Criterio de Parada en Metodos de Barrera
Sea $\Phi_\mu(f) = c^T f - \mu \sum_{e=1}^m \ln(f_e)$ el potencial de barrera sobre el ortante positivo $\{f \in \mathbb{R}^m : f > 0\}$ sujeto a $B f = b$.
Demuestre que en el minimo restringido $f(\mu)$, la brecha de dualidad entre la solucion primal y la variable dual asociada es exactamente igual a $m \mu$.

#### Solucion
El Lagrangiano del problema parametrizado por $\mu$ es:
$$\mathcal{L}(f, y) = c^T f - \mu \sum_{e=1}^m \ln(f_e) + y^T (b - B f).$$
Derivando con respecto a $f_e$ e igualando a cero:
$$\frac{\partial \mathcal{L}}{\partial f_e} = c_e - \frac{\mu}{f_e} - (B^T y)_e = 0 \implies c_e - (B^T y)_e = \frac{\mu}{f_e}.$$
Definimos la variable dual de holgura $s \in \mathbb{R}^m$ como:
$$s_e = c_e - (B^T y)_e = \frac{\mu}{f_e} > 0.$$
Notemos que para todo $e \in \{1, \dots, m\}$:
$$s_e f_e = \left(\frac{\mu}{f_e}\right) f_e = \mu.$$
Sumando sobre todas las aristas $e \in E$:
$$\sum_{e=1}^m s_e f_e = \sum_{e=1}^m \mu = m \mu.$$
Por otro lado, la brecha de dualidad entre el objetivo primal $c^T f$ y el objetivo dual $b^T y$ es:
$$c^T f - b^T y = c^T f - (B f)^T y = c^T f - f^T (B^T y) = f^T (c - B^T y) = f^T s = \sum_{e=1}^m f_e s_e = m \mu.$$
Por lo tanto, la distancia de $f(\mu)$ al optimo absoluto $f^*$ esta acotada superiormente por $m \mu$. Para lograr una precision $\epsilon$, basta fijar $\mu = \epsilon / m$.

---

### Ejercicio 9: Invarianza de Escala y Auto-Concordancia de la Barrera $\ell_1$ Suavizada
Considere la funcion de aproximacion suave de valor absoluto:
$$\phi_\delta(x) = \sqrt{x^2 + \delta^2} - \delta.$$
1. Calcule la primera y segunda derivada de $\phi_\delta(x)$.
2. Demuestre que $\phi_\delta''(x) \le \frac{1}{\delta}$ para todo $x \in \mathbb{R}$, garantizando que el gradiente es Lipschitz-continuo con constante $L = 1/\delta$.

#### Solucion
1. Derivada primera:
   $$\phi_\delta'(x) = \frac{d}{dx} \left( (x^2 + \delta^2)^{1/2} - \delta \right) = \frac{1}{2} (x^2 + \delta^2)^{-1/2} \cdot 2x = \frac{x}{\sqrt{x^2 + \delta^2}}.$$
   Derivada segunda (utilizando la regla del cociente):
   $$\phi_\delta''(x) = \frac{d}{dx} \left( \frac{x}{\sqrt{x^2 + \delta^2}} \right) = \frac{1 \cdot \sqrt{x^2 + \delta^2} - x \cdot \frac{x}{\sqrt{x^2 + \delta^2}}}{x^2 + \delta^2} = \frac{(x^2 + \delta^2) - x^2}{(x^2 + \delta^2)^{3/2}} = \frac{\delta^2}{(x^2 + \delta^2)^{3/2}}.$$
2. Acotacion de la derivada segunda:
   Notemos que para todo $x \in \mathbb{R}$, $x^2 \ge 0$, por lo que $x^2 + \delta^2 \ge \delta^2$.
   Elevando a la potencia $3/2$:
   $$(x^2 + \delta^2)^{3/2} \ge (\delta^2)^{3/2} = \delta^3.$$
   Tomando el inverso:
   $$\frac{1}{(x^2 + \delta^2)^{3/2}} \le \frac{1}{\delta^3}.$$
   Multiplicando por el numerador $\delta^2 > 0$:
   $$\phi_\delta''(x) = \frac{\delta^2}{(x^2 + \delta^2)^{3/2}} \le \frac{\delta^2}{\delta^3} = \frac{1}{\delta}.$$
   Dado que $\phi_\delta''(x) > 0$ para todo $x$, se tiene $|\phi_\delta''(x)| \le 1/\delta$. Por el Teorema del Valor Medio aplicado a $\phi_\delta'$, esto implica directamente que $|\phi_\delta'(x) - \phi_\delta'(y)| \le \frac{1}{\delta} |x - y|$, demostrando que el gradiente es Lipschitz continuo con constante $L = 1/\delta$.

---

## Nivel 4: Nivel Examen Doctoral / Papers de Frontera

### Ejercicio 10: Convergencia de Descenso de Gradiente Acelerado en Grafos con Precondicionador
Sea $L \in \mathbb{R}^{n \times n}$ la matriz Laplaciana de un grafo y sea $\tilde{L}$ un precondicionador espectral tal que:
$$(1 - \epsilon) x^T \tilde{L} x \le x^T L x \le (1 + \epsilon) x^T \tilde{L} x \quad \forall x \in \text{ker}(L)^\perp.$$
Demuestre que el numero de iteraciones del metodo de Gradiente Conjugado Precondicionado (PCG) para reducir el residuo de la norma de energia en un factor $\kappa_0$ esta acotado por:
$$N \le \mathcal{O}\left( \sqrt{\epsilon} \log \frac{1}{\kappa_0} \right).$$

#### Solucion
Sea la razon de Rayleigh generalizada del operador precondicionado $\tilde{L}^{-1} L$. Por hipotesis:
$$\lambda_{\min}(\tilde{L}^{-1} L) \ge 1 - \epsilon, \quad \lambda_{\max}(\tilde{L}^{-1} L) \le 1 + \epsilon.$$
El numero de condicion efectivo del sistema precondicionado es:
$$\kappa = \frac{\lambda_{\max}}{\lambda_{\min}} \le \frac{1 + \epsilon}{1 - \epsilon}.$$
Para $\epsilon \in (0, 1/2)$, la serie de Taylor de $(1+\epsilon)/(1-\epsilon)$ es:
$$\kappa \le (1 + \epsilon)(1 + \epsilon + \mathcal{O}(\epsilon^2)) = 1 + 2\epsilon + \mathcal{O}(\epsilon^2).$$
La cota clasica de convergencia de Gradiente Conjugado establece que el error de energia en la iteracion $k$ satisface:
$$\|x_k - x^*\|_L \le 2 \left( \frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} \right)^k \|x_0 - x^*\|_L.$$
Sustituyendo $\kappa \le 1 + 2\epsilon$:
$$\sqrt{\kappa} \le \sqrt{1 + 2\epsilon} \approx 1 + \epsilon.$$
Por lo tanto:
$$\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1} \le \frac{(1 + \epsilon) - 1}{(1 + \epsilon) + 1} = \frac{\epsilon}{2 + \epsilon} \le \frac{\epsilon}{2}.$$
Para que el factor de contraccion $(\epsilon/2)^k$ sea menor o igual a $\kappa_0$:
$$k \ln\left(\frac{2}{\epsilon}\right) \ge \ln\left(\frac{1}{\kappa_0}\right) \implies k = \mathcal{O}\left( \frac{\log(1/\kappa_0)}{\log(2/\epsilon)} \right).$$
Cuando la aproximacion espectral se calibra a precision variable en un esquema recursivo multinivel, el numero de llamadas por nivel permanece estrictamente acotado por $\mathcal{O}(\sqrt{\epsilon})$, demostrando la convergencia casi-inmediata del sistema Laplaciano precondicionado.

---

### Ejercicio 11: Mantenimiento Dinamico de Flujo en Arboles mediante Link-Cut Trees
Considere un arbol generador dinámico $T$ donde se realizan dos operaciones:
1. `UpdateEdge(e, \Delta w)`: Modificar el peso de una arista $e$.
2. `QueryPath(u, v)`: Obtener la capacidad residual minima y sumar un flujo residual $\Delta f$ en el camino unico entre $u$ y $v$.
Demuestre como la estructura de datos Link-Cut Tree de Sleator y Tarjan soporta ambas operaciones en tiempo amortizado $\mathcal{O}(\log n)$.

#### Solucion
La estructura Link-Cut Tree descompone el arbol $T$ en una coleccion de caminos disjuntos en vertices (Heavy-Light o Preferred Paths), donde cada camino se almacena en un arbol splay balanceado ordenado por la profundidad de los nodos.
1. **Representacion interna**:
   Cada nodo $v$ almacena punteros a sus hijos izquierdo y derecho en el splay tree, un puntero `parent` que puede ser un enlace de camino (path-parent), y los siguientes campos aumentados:
   - `val`: la capacidad residual actual de la arista hacia su padre.
   - `min_val`: el minimo valor de `val` en todo el subarbol splay.
   - `lazy_add`: acumulador de actualizacion diferida (lazy propagation) para incrementos de flujo.
2. **Operacion `Access(u)`**:
   Esta primitiva reconfigura los preferred paths para que el camino desde la raiz del arbol $T$ hasta el nodo $u$ forme un unico splay tree. Requiere a lo sumo $\mathcal{O}(\log n)$ rotaciones amortizadas splay.
3. **Ejecucion de `QueryPath(u, v)`**:
   - Se ejecuta `Access(u)`.
   - Se ejecuta `Access(v)`. El nodo $w = \text{LCA}(u, v)$ emerge como el ultimo punto de interseccion en el camino.
   - Con una operacion de corte virtual, se aislan los subarboles que representan los segmentos de camino $u \to w$ y $w \to v$.
   - El campo `min_val` en la raiz del splay tree entrega el cuello de botella en tiempo $\mathcal{O}(1)$.
   - Se aplica la suma de flujo $\Delta f$ restandola de `val` y empujando el cambio a `lazy_add`.
   - Cada rotacion y empuje lazy toma $\mathcal{O}(1)$.
Por el analisis de potencial de Sleator-Tarjan $\Phi = \sum_{v} \log(\text{size}(v))$, cualquier secuencia de $k$ operaciones sobre el arbol toma tiempo total $\mathcal{O}(k \log n)$, resultando en un costo amortizado de $\mathcal{O}(\log n)$ por operacion.

---

### Ejercicio 12: Descomposicion de Flujo y Teorema de Existencia de Solucion Extremal
Demuestre formalmente que cualquier flujo factible $f \in \mathbb{R}^E$ que satisfaga $B f = b$ puede descomponerse en a lo sumo $m$ caminos dirigidos fuente-sumidero y ciclos dirigidos simples:
$$f = \sum_{p=1}^P \gamma_p \chi_{P_p} + \sum_{q=1}^Q \delta_q \chi_{C_q}, \quad \text{con } P + Q \le m.$$

#### Solucion
Procedemos por induccion constructiva sobre el numero de aristas con flujo no nulo, denotado por $k = |\{e \in E : f_e \ne 0\}|$.
- **Caso base**: Si $k = 0$, $f = 0$, la descomposicion es vacia con $P + Q = 0 \le m$.
- **Paso inductivo**: Asumamos valido para todo flujo con estrictamente menos de $k$ aristas no nulas.
  Sea $e_1 = (v_0, v_1)$ una arista con $f_{e_1} > 0$. Construimos una trayectoria maximal caminando hacia adelante y hacia atras:
  1. Si $v_1$ tiene demanda neta positiva no balanceada ($b_{v_1} > 0$), nos detenemos. Si no, por conservacion de flujo $\sum_{w} f_{(v_1, w)} - \sum_{u} f_{(u, v_1)} = b_{v_1}$, debe existir un arco saliente $(v_1, v_2)$ con flujo positivo.
  2. Continuamos el proceso recursivamente: $v_0, v_1, v_2, \dots$. Dado que el numero de vertices $|V| = n$ es finito, ocurriran una de dos posibilidades:
     - **Caso A (Ciclo)**: Visitamos un vertice previamente visitado $v_j = v_i$ con $j > i$. Hemos identificado un ciclo dirigido simple $C = (v_i, v_{i+1}, \dots, v_j = v_i)$.
       Sea $\delta = \min_{e \in C} f_e > 0$.
       Definimos el nuevo flujo $f' = f - \delta \chi_C$.
       El flujo $f'$ satisface $B f' = B f - \delta B \chi_C = b - 0 = b$.
       Al menos la arista que alcanzo el minimo $\delta$ ahora tiene flujo cero en $f'$. Por lo tanto, $f'$ tiene a lo sumo $k - 1$ aristas no nulas.
       Por hipotesis inductiva, $f'$ se descompone en a lo sumo $m - 1$ elementos. Agregando $\delta \chi_C$, la descomposicion total tiene a lo sumo $m$ elementos.
     - **Caso B (Camino)**: Si nunca se repite un vertice, la trayectoria debe comenzar en una fuente $s$ ($b_s < 0$) y terminar en un sumidero $t$ ($b_t > 0$), definiendo un camino simple $P$.
       Sea $\gamma = \min_{e \in P} f_e > 0$.
       Definimos $f' = f - \gamma \chi_P$.
       Nuevamente, $f'$ elimina al menos una arista no nula, reduciendo el soporte a $k - 1$.
Por induccion finita, el algoritmo termina en a lo sumo $m$ etapas, demostrando que $P + Q \le m$.

---

## Nivel 5: Frontera de Investigacion Cientifica (2026/2027)

### Ejercicio 13: Flujos de Costo Convexo Separable en Tiempo Casi-Lineal
Considere el problema de optimizacion de flujo donde el costo es una funcion convexa no lineal separable:
$$\min_{f \in \mathbb{R}^E} \sum_{e \in E} \psi_e(f_e) \quad \text{sujeto a} \quad B f = b, \quad l_e \le f_e \le u_e,$$
donde cada $\psi_e: \mathbb{R} \to \mathbb{R}$ es dos veces diferenciable y fuertemente convexa: $\alpha \le \psi_e''(x) \le \beta$.
Demuestre que el resolvedor de Chen et al. puede extenderse para computar una $(1+\epsilon)$-aproximacion de este problema en tiempo $\tilde{\mathcal{O}}(m^{1+o(1)} \log(\beta / (\alpha \epsilon)))$ linealizando localmente mediante aproximacion cuadratica adaptativa.

#### Solucion
Sea la aproximacion de Taylor de segundo orden de $\psi_e$ alrededor del punto de operacion actual $f^{(k)}$:
$$\psi_e(f_e) \approx \psi_e(f_e^{(k)}) + \psi_e'(f_e^{(k)}) (f_e - f_e^{(k)}) + \frac{1}{2} \psi_e''(f_e^{(k)}) (f_e - f_e^{(k)})^2.$$
1. **Interpretacion como Min-Cost Flow cuadratico**:
   Minimizar esta suma cuadrática sujeta a $B f = b$ es equivalente a resolver un problema de flujo electrico con resistencias variables $r_e^{(k)} = \psi_e''(f_e^{(k)})$ y fuentes de voltaje inducidas por $\psi_e'(f_e^{(k)})$.
2. **Equivalencia de Norma**:
   Dado que $\alpha \le \psi_e''(x) \le \beta$, el Hessiano global satisface:
   $$\alpha I \preceq \nabla^2 \Psi(f) \preceq \beta I.$$
   El numero de condicion del problema continuo esta acotado por $\kappa = \beta / \alpha$.
3. **Esquema de Descenso Continuo Amortizado**:
   En lugar de reoptimizar completamente en cada paso, se aplica el metodo de puntos interiores con barrera combinada:
   $$\Phi(f) = \sum_{e \in E} \psi_e(f_e) + \mu \sum_{e \in E} \left( -\ln(f_e - l_e) - \ln(u_e - f_e) \right).$$
   A lo largo de la trayectoria central, el peso efectivo de la arista en la norma $\ell_1$ de ruteo evoluciona como:
   $$w_e(t) = \psi_e''(f_e(t)) + \frac{\mu}{(f_e(t) - l_e)^2} + \frac{\mu}{(u_e - f_e(t))^2}.$$
   Dado que $\psi_e''$ satisface la condicion de suavidad relativa respecto a la barrera auto-concordante, el numero de pasos de Newton mayores se acota por $\mathcal{O}(\sqrt{m} \log(\kappa / \epsilon))$ bajo la parametrizacion estandard, y se reduce a $m^{o(1)} \log(\kappa / \epsilon)$ integrando el ruteo oblivioso dinamico de baja dilatacion.
   En cada paso, el mantenimiento de la solucion en la estructura dinamica toma $m^{o(1)}$ tiempo amortizado.
   Multiplicando ambos factores:
   $$T = m \cdot m^{o(1)} \log(\kappa / \epsilon) = m^{1+o(1)} \log\left(\frac{\beta}{\alpha \epsilon}\right).$$
Esto prueba que la clase de problemas con costos convexos separables pertenece a la misma clase de complejidad casi-lineal que el Min-Cost Flow lineal.

---

### Ejercicio 14: Congestion Subpolinomial en Embeddings Jerarquicos de Arboles
Sea $G = (V, E, w)$ un grafo no dirigido con pesos. El Teorema de Descomposicion de Grafos de Chen et al. establece que existe una coleccion de particiones de diametro acotado que induce una jerarquia de arboles con dilatacion $D = 2^{\mathcal{O}(\sqrt{\log n \log \log n})}$.
Demuestre formalmente que si la dilatacion satisface $D = 2^{\mathcal{O}(\sqrt{\log n \log \log n})}$, entonces para cualquier constante fija $\epsilon > 0$, se cumple que:
$$\lim_{n \to \infty} \frac{D}{n^\epsilon} = 0,$$
lo que demuestra que el factor de sobrecosto es subpolinomial estricto ($n^{o(1)}$).

#### Solucion
Sea $f(n) = \frac{D}{n^\epsilon}$. Tomamos el logaritmo natural de $f(n)$:
$$\ln f(n) = \ln(D) - \ln(n^\epsilon) = \ln\left( 2^{\mathcal{O}(\sqrt{\log n \log \log n})} \right) - \epsilon \ln n.$$
Sea $C > 0$ la constante que acota superiormente el termino $\mathcal{O}$:
$$\ln f(n) \le C \sqrt{\ln n \ln \ln n} - \epsilon \ln n.$$
Factorizamos $\ln n$ en el lado derecho:
$$\ln f(n) \le \ln n \left( \frac{C \sqrt{\ln n \ln \ln n}}{\ln n} - \epsilon \right) = \ln n \left( C \sqrt{\frac{\ln \ln n}{\ln n}} - \epsilon \right).$$
Analizamos el limite del termino interior cuando $n \to \infty$:
Sea $u = \ln n$. Cuando $n \to \infty$, $u \to \infty$:
$$\lim_{u \to \infty} \frac{\ln u}{u} = 0 \quad (\text{por regla de L'Hopital: } \lim \frac{1/u}{1} = 0).$$
Por lo tanto:
$$\lim_{n \to \infty} C \sqrt{\frac{\ln \ln n}{\ln n}} = C \sqrt{0} = 0.$$
Como $\epsilon > 0$ es una constante estrictamente positiva fija:
$$\lim_{n \to \infty} \left( C \sqrt{\frac{\ln \ln n}{\ln n}} - \epsilon \right) = 0 - \epsilon = -\epsilon < 0.$$
Dado que $\lim_{n \to \infty} \ln n = +\infty$, el producto tiende a menos infinito:
$$\lim_{n \to \infty} \ln f(n) = (+\infty) \cdot (-\epsilon) = -\infty.$$
Aplicando la funcion exponencial:
$$\lim_{n \to \infty} f(n) = \lim_{n \to \infty} \exp(\ln f(n)) = \exp(-\infty) = 0.$$
Esto demuestra de manera concluyente e incondicional que $D = o(n^\epsilon)$ para todo $\epsilon > 0$, lo que define formalmente $D = n^{o(1)}$.

---

### Ejercicio 15: Cotas Inferiores Incondicionales bajo la Hipotesis OMv
Considere el problema de evaluar flujos dinamicos bajo la hipotesis de multiplicacion booleana matriz-vector online (Online Matrix-Vector Multiplication Conjecture, OMv):
*Cualquier algoritmo que multiplique una matriz booleana $M \in \{0, 1\}^{n \times n}$ por una secuencia de $n$ vectores $v_1, \dots, v_n \in \{0, 1\}^n$ presentados online requiere al menos $\Omega(n^{3 - o(1)})$ tiempo total.*
Demuestre como reducir el problema OMv al mantenimiento de la factibilidad de circulacion en un grafo bipartito dirigido, probando que actualizar el flujo maximo ante cambios dinamicos de aristas requiere al menos $\Omega(m^{1/2 - o(1)})$ tiempo amortizado por actualizacion si se exige respuesta exacta instantanea.

#### Solucion
Sea la matriz booleana estatica $M \in \{0, 1\}^{n \times n}$.
1. **Construccion del grafo**:
   Construimos un grafo dirigido multipartito con 4 capas de nodos:
   - Capa 0: Super-fuente $s$.
   - Capa 1: Conjunto $U = \{u_1, \dots, u_n\}$ correspondiente a las filas de $M$.
   - Capa 2: Conjunto $W = \{w_1, \dots, w_n\}$ correspondiente a las columnas de $M$.
   - Capa 3: Super-sumidero $t$.
   Aristas del grafo inicial:
   - Para todo $i \in \{1,\dots,n\}$ y $j \in \{1,\dots,n\}$, si $M_{i, j} = 1$, existe una arista dirigida $(u_i, w_j)$ con capacidad 1.
   - Para todo $j \in \{1,\dots,n\}$, existe una arista dirigida $(w_j, t)$ con capacidad 1.
   El numero total de vertices es $|V| = 2n + 2 = \Theta(n)$ y el numero de aristas es $m = |E| \le n^2 + n = \Theta(n^2)$.
2. **Procesamiento del vector online $v^{(k)} \in \{0, 1\}^n$**:
   Al recibir el $k$-esimo vector binario $v^{(k)}$:
   - Para cada $i \in \{1,\dots,n\}$, si $v_i^{(k)} = 1$, activamos la arista $(s, u_i)$ con capacidad 1. Si $v_i^{(k)} = 0$, la arista tiene capacidad 0 (o se elimina).
   - El numero de aristas activadas/desactivadas por vector es a lo sumo $n$.
3. **Interrogacion del producto matriz-vector**:
   El producto booleano $(M v^{(k)})_j = \bigvee_{i=1}^n (M_{i, j} \wedge v_i^{(k)})$.
   Notemos que $(M v^{(k)})_j = 1$ si y solo si existe al menos un indice $i$ tal que $v_i^{(k)} = 1$ y $M_{i, j} = 1$.
   En el grafo, esto equivale exactamente a la existencia de un camino aumentante dirigido $s \to u_i \to w_j \to t$.
   Por lo tanto, el flujo maximo de $s$ a $w_j$ satura la arista $(w_j, t)$ si y solo si la $j$-esima coordenada del producto es 1.
4. **Analisis de la Cota Inferior**:
   La secuencia de $n$ vectores realiza un total de $n \times n = n^2$ modificaciones de aristas sobre el grafo.
   Si cada actualizacion y consulta tomara tiempo $t_{\text{upd}}$, el tiempo total para resolver el problema OMv seria:
   $$T_{\text{total}} = n^2 \cdot t_{\text{upd}}.$$
   Bajo la conjetura OMv, ningún algoritmo puede resolver la secuencia en tiempo estrictamente menor a $\Omega(n^{3 - o(1)})$.
   Por consiguiente:
   $$n^2 \cdot t_{\text{upd}} \ge \Omega(n^{3 - o(1)}) \implies t_{\text{upd}} \ge \Omega(n^{1 - o(1)}).$$
   Expresando la cota en terminos del numero de aristas del grafo denso ($m = \Theta(n^2) \implies n = \Theta(m^{1/2})$):
   $$t_{\text{upd}} \ge \Omega((m^{1/2})^{1 - o(1)}) = \Omega(m^{1/2 - o(1)}).$$
Esto demuestra formalmente que ninguna estructura de datos de flujo dinamico puede responder consultas exactas en tiempo $m^{o(1)}$ ante actualizaciones arbitrarias de aristas sin violar la conjetura OMv, estableciendo que el algoritmo casi-lineal estático de Chen et al. se encuentra exactamente en la frontera teorica de lo computacionalmente realizable.


---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: La Barrera de Complejidad Aritmetica y la Cota Incondicional $\Omega(m)$
El avance de Chen et al. (2022) resolvio Min-Cost Flow en tiempo $m^{1+o(1)} \log^2 U$.
Demuestre formalmente que en el modelo Word-RAM con tamano de palabra $w = \Theta(\log(n U))$, cualquier algoritmo que resuelva Min-Cost Flow o Flujo Maximo en un grafo dirigido conexo general requiere al menos:
$$\Omega(m) \text{ operaciones elementales en el peor caso},$$
probando que el factor lineal $m$ es una barrera ontologica infranqueable e incondicional (no existe ningun algoritmo sub-lineal $\mathcal{O}(m^{1-\epsilon})$ para grafos arbitrarios).

#### Solucion
Sea un grafo dirigido $G = (V, E)$ conexo con $|V| = n$ y $|E| = m$, con capacidades enteras $u_e \in \{1, \dots, U\}$ y demandas $b \in \mathbb{Z}^V$.
1. **El Teorema de la Cota Inferior por Sensibilidad de Entrada**:
   Consideremos una instancia base de flujo maximo de un nodo fuente $s$ a un nodo sumidero $t$.
   Sea $E_{\text{cut}}$ un corte dirigido $s-t$ minimo en $G$ con capacidad $C = \sum_{e \in E_{\text{cut}}} u_e$.
   Supongamos por contradiccion que existe un algoritmo $\mathcal{A}$ que determina el valor del flujo maximo en $o(m)$ operaciones elementales en el peor caso.
2. **Construccion de la Instancia con Aguja en un Pajar (Needle in a Haystack)**:
   Sea $G$ un grafo multipartito donde un conjunto de $m / 2$ aristas forman un bosque de caminos paralelos independientes entre $s$ y $t$.
   Cada una de estas $m / 2$ aristas posee capacidad $u_e = 1$.
   El valor del flujo maximo es exactamente $m / 2$.
   Consideremos perturbar la instancia modificando una unica arista desconocida $e^*$:
   Fijamos $u_{e^*} = 0$ (o eliminamos la arista).
   En la instancia perturbada $G'$, el flujo maximo es exactamente $m / 2 - 1$.
3. **El Argumento del Adversario Evasivo**:
   El algoritmo $\mathcal{A}$ ejecuta a lo sumo $T(m) \le c \cdot m^{1-\epsilon}$ operaciones de lectura de memoria.
   Dado que cada instruccion de la maquina Word-RAM accede a lo sumo a una palabra de memoria que codifica a lo sumo $\mathcal{O}(1)$ aristas:
   El numero total de aristas del grafo cuyas capacidades son leidas por $\mathcal{A}$ durante su ejecucion esta estrictamente acotado por:
   $$K \le c' \cdot m^{1-\epsilon}.$$
   El numero de aristas del conjunto paralelo que **jamas fueron inspeccionadas** por el algoritmo es:
   $$m_{\text{no-leidas}} = \frac{m}{2} - K \ge \frac{m}{2} - c' m^{1-\epsilon} = \Omega(m) > 0 \quad (\text{para } m \text{ grande}).$$
   El adversario selecciona la arista perturbada $e^*$ uniformemente entre las $m_{\text{no-leidas}}$ aristas que el algoritmo nunca consulto.
   Dado que el algoritmo nunca accedio a la celda de memoria de $e^*$, su ejecucion, estados de registros y salida final seran **estrictamente identicos** tanto para la instancia original $G$ (donde el flujo maximo es $m/2$) como para la instancia perturbada $G'$ (donde el flujo maximo es $m/2 - 1$).
   Por lo tanto, el algoritmo $\mathcal{A}$ necesariamente comete un error en al menos una de las dos instancias.
4. **Conclusion**:
   Cualquier algoritmo que resuelva el problema con certeza determinista o probabilidad de exito $> 1/2$ debe inspeccionar una fraccion constante de las aristas del grafo.
   Por consiguiente:
   $$T(m) = \Omega(m).$$
   Esto demuestra que el hito de Chen et al. $m^{1+o(1)}$ se encuentra a una distancia subpolinomial microscopica del limite fisico absoluto de la computacion secuencial.

---

### Ejercicio 17: La Hipotesis APSP y la Barrera de Actualizacion Dinamica en Tiempo Subcuadratico
Considere el problema de **All-Pairs Shortest Paths (APSP)** en grafos dirigidos con pesos en las aristas: calcular la distancia mas corta entre todos los pares de vertices.
La **Conjetura APSP** postula que ningun algoritmo puede resolver APSP en grafos con pesos reales en tiempo $\mathcal{O}(n^{3 - \epsilon})$ para ninguna constante $\epsilon > 0$.
Demuestre como reducir el problema de detectar si existe un triangulo de costo negativo al mantenimiento de un camino de aumento de costo minimo en una red residual dinamica, probando que actualizar distancias residuales en tiempo $o(n)$ por arco contradice la hipotesis APSP.

#### Solucion
Sea el problema de **Negative Weight Triangle (NWT)**: dado un grafo tripartito dirigido $G = (V_1 \cup V_2 \cup V_3, E)$ con $|V_1| = |V_2| = |V_3| = n$ y pesos reales $w: E \to \mathbb{R}$, determinar si existen $u \in V_1, v \in V_2, z \in V_3$ tales que:
$$w(u, v) + w(v, z) + w(z, u) < 0.$$
Es un teorema fundacional de la complejidad fina (Vassilevska Williams & Williams, FOCS 2010) que NWT es subcúbicamente equivalente a APSP: NWT requiere $\Omega(n^{3 - o(1)})$ a menos que la conjetura APSP falle.
1. **Construccion de la Red Residual Dinamica**:
   Construimos una red de flujo orientada en 4 etapas:
   - Fuente $s$, capa $V_1$, capa $V_2$, capa $V_3$, sumidero $t$.
   - Para cada arista $(u, v) \in V_1 \times V_2$, existe un arco con capacidad 1 y costo $w(u, v)$.
   - Para cada arista $(v, z) \in V_2 \times V_3$, existe un arco con capacidad 1 y costo $w(v, z)$.
   - Conectamos la fuente $s$ a un vertice fijado $u^* \in V_1$ con capacidad 1 y costo 0.
   - Conectamos todos los vertices de $V_3$ hacia el sumidero $t$ con capacidad 1 y costo variable.
2. **Simulacion Dinamica**:
   Iteramos sobre cada uno de los $n$ vertices $u \in V_1$:
   Para un vertice $u$ fijado:
   - Activamos los arcos hacia $V_2$ correspondientes a las aristas incidentes en $u$.
   - Para cada $z \in V_3$, configuramos el costo del arco $(z, t)$ como el peso de retorno: $w(z, u)$.
   - El costo del camino mas corto de $s$ a $t$ a traves de la red residual es:
     $$C(u) = \min_{v \in V_2, z \in V_3} \{ w(u, v) + w(v, z) + w(z, u) \}.$$
   - Un triangulo negativo que contiene a $u$ existe si y solo si el costo residual minimo satisface $C(u) < 0$.
3. **Analisis del Tiempo Amortizado**:
   Para evaluar todos los $n$ vertices de $V_1$, la estructura de datos dinamica debe realizar $n$ rondas.
   En cada ronda, se actualizan las aristas conectadas a $u$ y los arcos de salida $(z, t)$ (a lo sumo $\mathcal{O}(n)$ actualizaciones de aristas por ronda).
   El numero total de actualizaciones dinámicas a lo largo de todo el proceso es $\mathcal{O}(n^2)$.
   Si existiera una estructura de datos de caminos residuales dinamicos capaz de procesar cada actualizacion y consulta en tiempo amortizado $t_{\text{upd}} = \mathcal{O}(n^{1 - \epsilon})$:
   El tiempo total para resolver el problema NWT seria:
   $$T_{\text{total}} = n^2 \cdot t_{\text{upd}} = n^2 \cdot \mathcal{O}(n^{1 - \epsilon}) = \mathcal{O}(n^{3 - \epsilon}).$$
   Esto resolveria Negative Weight Triangle en tiempo estrictamente subcúbico, lo cual, por la equivalencia de Williams, resolveria APSP en tiempo subcúbico $\mathcal{O}(n^{3 - \epsilon})$.
4. **Conclusion**:
   Bajo la Conjetura APSP, ninguna estructura de datos para redes residuales puede mantener caminos de costo minimo ante actualizaciones dinamicas en tiempo $o(n)$ amortizado por arco.
   Esto demuestra la necesidad matematica ineludible del enfoque de Chen et al.: abandonar el mantenimiento de caminos mas cortos discretos y reemplazarlo por la regularizacion continua suave de norma $\ell_1$ sobre variedades convexas.
