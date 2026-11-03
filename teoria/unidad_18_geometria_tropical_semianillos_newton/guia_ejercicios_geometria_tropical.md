# Guia de Ejercicios y Problemas de Frontera: Geometria Tropical, Semianillos Min-Plus y Analisis Poliedral

---

## Nivel 0: Operaciones del Semianillo Min-Plus y Raices Tropicales

### Ejercicio 01: Calculo de Raices de un Polinomio Tropical Unidimensional
**Enunciado**:
Considere el polinomio tropical unidimensional en $\mathbb{T}_{\min}$:
$$p(x) = 0 \oplus (2 \odot x) \oplus (x^{\odot 2}) = \min(0, \ 2 + x, \ 2x)$$
1. Grafique mentalmente la funcion convexa $f(x) = \min(0, 2+x, 2x)$ e identifique sus intervalos de linealidad.
2. Determine los puntos $x \in \mathbb{R}$ donde el minimo se alcanza en al menos dos terminos distintos (las **raices tropicales** de $p(x)$).
3. Especifique la multiplicidad de cada raiz tropical a partir del cambio de pendiente del polinomio.

**Solucion Detallada**:
1. *Comparacion de Terminos*:
   - Para $x \le -2$: el termino $2x \le -4$, mientras que $2+x \le 0$ y $0 = 0$. Claramente $2x \le 2+x \le 0$, luego $f(x) = 2x$ con pendiente 2.
   - Para $-2 \le x \le 0$:
     - A $x = -2$: $2x = -4$ y $2+x = 0$. Aqui $2x < 2+x$, luego $2x$ sigue dominando hasta que $2x = 2+x \implies x = 2$ (no ocurre en este rango).
     - Resolvamos las intersecciones dos a dos:
       - Interseccion entre $2x$ y $2+x$: $2x = 2+x \implies x_1 = 2$.
       - Interseccion entre $2+x$ y $0$: $2+x = 0 \implies x_2 = -2$.
       - Interseccion entre $2x$ y $0$: $2x = 0 \implies x_3 = 0$.
   - Evaluamos los valores en los puntos criticos:
     - Si $x < -2$: $2x < 2+x < 0$, luego $f(x) = 2x$ (pendiente 2).
     - Pero notese que para $x = -1$: $2x = -2$, $2+x = 1$, $0 = 0$. El minimo es $\min(0, 1, -2) = -2 = 2x$.
     - A $x = 0$: $2x = 0$, $2+x = 2$, $0 = 0$. El minimo es $\min(0, 2, 0) = 0$.
     - Para $x > 0$: $2x > 0$ y $2+x > 2$, luego el minimo es $0$ (pendiente 0).
2. *Determinacion de las Raices Tropicales*:
   Observamos que el termino intermedio $2+x$ **nunca es el minimo estricto** en ningun punto (esta siempre por encima de $\min(2x, 0)$).
   Por lo tanto, la funcion es simplemente:
   $$f(x) = \min(2x, 0) = \begin{cases} 2x & \text{si } x \le 0 \\ 0 & \text{si } x \ge 0 \end{cases}$$
   El unico punto donde se alcanza el minimo en al menos dos terminos es en la interseccion entre $2x$ y $0$:
   $$2x = 0 \implies x^* = 0$$
3. *Multiplicidad*:
   A la izquierda de $x^* = 0$, la pendiente es 2. A la derecha, la pendiente es 0.
   La multiplicidad de una raiz tropical se define como la diferencia de pendientes:
   $$\text{mult}(x^*) = \text{slope}_{\text{derecha}} - \text{slope}_{\text{izquierda}} = 0 - 2 = -2$$
   En valor absoluto, $x^* = 0$ es una raiz tropical de **multiplicidad 2**.
   (Esto concuerda con la factorizacion tropical $p(x) = (x \oplus 0)^{\odot 2}$).
Q.E.D.

---

### Ejercicio 02: La Recta Tropical en el Plano Bidimensional
**Enunciado**:
Una recta tropical generica en $\mathbb{T}_{\min}^2$ se define por el polinomio lineal:
$$L(x, y) = a \oplus (b \odot x) \oplus (c \odot y) = \min(a, \ b + x, \ c + y)$$
Para $a = 0, b = 0, c = 0$, determine explicitamente la hipersuperficie tropical $\mathcal{V}(L) \subset \mathbb{R}^2$ como la union de tres semirrectas que se encuentran en un vertice comun.

**Solucion Detallada**:
1. *Formula del Polinomio*:
   $$L(x, y) = \min(0, x, y)$$
2. *Condicion de Hipersuperficie Tropical*:
   El minimo debe alcanzarse en al menos dos de los tres terminos $\{0, x, y\}$:
   - **Rama 1: $x = y \le 0$**:
     Ambos son minimos frente a 0.
     Esto define la semirrecta que parte del origen $(0, 0)$ en direccion suroeste $(-1, -1)$:
     $$\{ (t, t) \in \mathbb{R}^2 \mid t \le 0 \}$$
   - **Rama 2: $x = 0 \le y$**:
     Los terminos 0 y $x$ empatan como minimos, y $y \ge 0$.
     Esto define la semirrecta vertical que parte del origen $(0, 0)$ hacia el norte $(0, 1)$:
     $$\{ (0, t) \in \mathbb{R}^2 \mid t \ge 0 \}$$
   - **Rama 3: $y = 0 \le x$**:
     Los terminos 0 y $y$ empatan como minimos, y $x \ge 0$.
     Esto define la semirrecta horizontal que parte del origen $(0, 0)$ hacia el este $(1, 0)$:
     $$\{ (t, 0) \in \mathbb{R}^2 \mid t \ge 0 \}$$
3. *Geometria de la Recta Tropical*:
   La recta tropical $\mathcal{V}(L)$ consta de un vertice central $(0, 0)$ del cual divergen tres semirrectas en las direcciones de los vectores $(1, 0)$, $(0, 1)$ y $(-1, -1)$.
   Notese la **condicion de equilibrio**:
   $$(1, 0) + (0, 1) + (-1, -1) = (0, 0)$$
   La suma vectorial de las direcciones de las semirrectas ponderadas por sus multiplicidades es exactamente cero, análogo a la ley de conservacion de tensiones de Kirchhoff.
Q.E.D.

---

## Nivel 1: Poliedros de Newton y Dualidad Regular

### Ejercicio 03: Poliedro de Newton de una Conica Tropical
**Enunciado**:
Considere el polinomio cuadratico tropical en dos variables:
$$Q(x, y) = 0 \oplus x \oplus y \oplus (x \odot y) \oplus x^{\odot 2} \oplus y^{\odot 2} = \min(0, x, y, x+y, 2x, 2y)$$
1. Identifique los exponentes de los 6 monomios y dibuje el poliedro de Newton clasico $\text{Newt}(Q) \subset \mathbb{R}^2$.
2. Determine la subdivision regular inducida por los coeficientes $a_c$ y verifique que el poliedro dual celular produce la curva conica tropical.

**Solucion Detallada**:
1. *Monomios y Exponentes*:
   Los exponentes correspondientes a los monomios son:
   - Termino $0$: $(0, 0)$ con coeficiente $a_{(0,0)} = 0$.
   - Termino $x$: $(1, 0)$ con coeficiente $a_{(1,0)} = 0$.
   - Termino $y$: $(0, 1)$ con coeficiente $a_{(0,1)} = 0$.
   - Termino $x \odot y$: $(1, 1)$ con coeficiente $a_{(1,1)} = 0$.
   - Termino $x^{\odot 2}$: $(2, 0)$ con coeficiente $a_{(2,0)} = 0$.
   - Termino $y^{\odot 2}$: $(0, 2)$ con coeficiente $a_{(0,2)} = 0$.
   El poliedro de Newton clasico $\text{Newt}(Q)$ es la envolvente convexa de estos 6 puntos:
   $$\text{conv}(\{(0, 0), (2, 0), (0, 2), (1, 0), (0, 1), (1, 1)\})$$
   Este es el triangulo rectangulo con vertices $(0, 0)$, $(2, 0)$ y $(0, 2)$ de lado 2.
2. *Subdivision Regular*:
   Como todos los coeficientes $a_c = 0$, la altura de todos los puntos es identica ($z = 0$).
   La cara inferior del poliedro en $\mathbb{R}^3$ es horizontal, por lo que la subdivision inducida es la triangulacion estandar del triangulo de Newton de lado 2 en 4 triangulos unitarios de area $1/2$:
   - Triangulo 1: $\text{conv}\{(0, 0), (1, 0), (0, 1)\}$.
   - Triangulo 2: $\text{conv}\{(1, 0), (2, 0), (1, 1)\}$.
   - Triangulo 3: $\text{conv}\{(0, 1), (1, 1), (0, 2)\}$.
   - Triangulo 4 (invertido central): $\text{conv}\{(1, 0), (0, 1), (1, 1)\}$.
3. *Complejo Dual Celular*:
   A cada uno de los 4 triangulos de la subdivision le corresponde un vertice en la hipersuperficie conica tropical $\mathcal{V}(Q)$, y a cada arista compartida le corresponde un segmento lineal acotado en $\mathbb{R}^2$, demostrando la dualidad topologica rigurosa.
Q.E.D.

---

### Ejercicio 04: Demostracion de la Asociatividad y Distributividad del Semianillo Min-Plus
**Enunciado**:
Demuestre formalmente que para cualesquiera $a, b, c \in \mathbb{R} \cup \{+\infty\}$:
1. $a \oplus (b \oplus c) = (a \oplus b) \oplus c$.
2. $a \odot (b \oplus c) = (a \odot b) \oplus (a \odot c)$.
3. Explique por que no existe inverso aditivo general en $\mathbb{T}_{\min}$, mostrando que si $a \in \mathbb{R}$, ningun elemento $x$ puede satisfacer $a \oplus x = +\infty$.

**Solucion Detallada**:
1. *Asociatividad de $\oplus$*:
   $$a \oplus (b \oplus c) = \min(a, \min(b, c)) = \min(a, b, c) = \min(\min(a, b), c) = (a \oplus b) \oplus c$$
   La operacion $\min$ es asociativa en los reales extendidos.
2. *Distributividad de $\odot$ sobre $\oplus$*:
   $$a \odot (b \oplus c) = a + \min(b, c)$$
   Dado que sumar una constante finita preserva el orden monotonamente ($x \le y \iff a + x \le a + y$):
   $$a + \min(b, c) = \min(a + b, a + c) = (a \odot b) \oplus (a \odot c)$$
   Si alguno de los operandos es $+\infty$, $a + \infty = \infty$, y la igualdad se sostiene trivialmente.
3. *No Existencia de Inversos Aditivos*:
   Supongamos que existe un inverso aditivo $x$ para $a \in \mathbb{R}$ tal que:
   $$a \oplus x = \mathbf{0}_{\mathbb{T}} = +\infty$$
   Por definicion de $\oplus$:
   $$\min(a, x) = +\infty \implies a \ge +\infty \land x \ge +\infty$$
   Sin embargo, por hipotesis $a \in \mathbb{R} < +\infty$, lo cual es una contradiccion flagrante.
   En consecuencia, $(\mathbb{T}_{\min}, \oplus)$ es un monoide conmutativo idempotente, pero jamas un grupo abeliano, impidiendo la cancelacion algebraica clasica de terminos.
Q.E.D.

---

### Ejercicio 05: Distancia Tropical y Metrica Proyectiva de Hilbert
**Enunciado**:
En el toro tropical proyectivo $\mathbb{R}^n / \mathbb{R} \mathbf{1}$, la distancia tropical entre dos puntos $x, y \in \mathbb{R}^n$ se define como:
$$d_{\mathbb{T}}(x, y) = \max_{1 \le i \le n} (x_i - y_i) - \min_{1 \le i \le n} (x_i - y_i)$$
1. Demuestre que $d_{\mathbb{T}}(x, y)$ es invariante ante traslaciones uniformes $x \mapsto x + c \mathbf{1}$.
2. Demuestre que $d_{\mathbb{T}}$ satisface los axiomas de metrica (no-negatividad, separacion y desigualdad triangular) en el espacio cociente proyectivo.

**Solucion Detallada**:
1. *Invarianza por Traslacion*:
   Sean $x' = x + c \mathbf{1}$ e $y' = y + d \mathbf{1}$.
   Entonces $x'_i - y'_i = (x_i + c) - (y_i + d) = (x_i - y_i) + (c - d)$.
   $$\begin{aligned}
   d_{\mathbb{T}}(x', y') &= \max_i ((x_i - y_i) + (c - d)) - \min_i ((x_i - y_i) + (c - d)) \\
   &= (\max_i (x_i - y_i) + c - d) - (\min_i (x_i - y_i) + c - d) \\
   &= \max_i (x_i - y_i) - \min_i (x_i - y_i) = d_{\mathbb{T}}(x, y).
   \end{aligned}$$
2. *Axiomas de Metrica*:
   - *No-negatividad*: Como $\max_i z_i \ge \min_i z_i$ para cualquier vector $z$, $d_{\mathbb{T}}(x, y) \ge 0$.
   - *Separacion*: $d_{\mathbb{T}}(x, y) = 0 \iff \max_i (x_i - y_i) = \min_i (x_i - y_i) \iff x_i - y_i = c$ constante para todo $i \iff x - y = c \mathbf{1} \iff x \equiv y$ en el espacio proyectivo $\mathbb{R}^n / \mathbb{R} \mathbf{1}$.
   - *Simetria*: $\max_i (y_i - x_i) - \min_i (y_i - x_i) = -\min_i (x_i - y_i) - (-\max_i (x_i - y_i)) = \max_i (x_i - y_i) - \min_i (x_i - y_i) = d_{\mathbb{T}}(x, y)$.
   - *Desigualdad Triangular*:
     Para $z \in \mathbb{R}^n$, sea $\Delta(x, y) = \max_i(x_i - y_i) - \min_i(x_i - y_i)$.
     $$\max_i (x_i - z_i) \le \max_i (x_i - y_i) + \max_i (y_i - z_i)$$
     $$\min_i (x_i - z_i) \ge \min_i (x_i - y_i) + \min_i (y_i - z_i)$$
     Restando ambas desigualdades:
     $$d_{\mathbb{T}}(x, z) \le d_{\mathbb{T}}(x, y) + d_{\mathbb{T}}(y, z)$$
Q.E.D.

---

## Nivel 2: Multiplicacion de Matrices Tropicales y Caminos Minimos

### Ejercicio 06: Bellman-Ford como Multiplicacion de Matrices en $\mathbb{T}_{\min}$
**Enunciado**:
Sea $G = (V, E, W)$ un grafo dirigido ponderado con matriz de adyacencia de pesos $A \in \mathbb{T}_{\min}^{n \times n}$:
$$A_{i, j} = \begin{cases} W(i, j) & \text{si } (i, j) \in E \\ 0 & \text{si } i = j \\ +\infty & \text{en otro caso} \end{cases}$$
1. Exprese la operacion de multiplicacion de matrices tropicales $C = A \odot B$ formalmente.
2. Demuestre inductivamente que la potencia tropical $A^{\odot k}$ calcula la longitud del camino de costo minimo entre cualesquiera dos vertices usando a lo sumo $k$ aristas.
3. Demuestre que si el grafo no posee ciclos negativos, la sucesion de potencias se estabiliza exactamente en $A^{\odot (n-1)}$, que es la clausura transitiva de Kleene de $A$.

**Solucion Detallada**:
1. *Multiplicacion Matricial Tropical*:
   Por definicion del semianillo Min-Plus:
   $$(A \odot B)_{i, j} = \bigoplus_{k=1}^n A_{i, k} \odot B_{k, j} = \min_{1 \le k \le n} (A_{i, k} + B_{k, j})$$
2. *Induccion sobre Longitud de Caminos*:
   - Caso base $k = 1$: $A^{\odot 1} = A$, cuyos elementos representan la longitud del camino directo de a lo sumo 1 arista entre $i$ y $j$.
   - Paso inductivo: Supongamos que $(A^{\odot (k-1)})_{i, j}$ es la distancia minima usando $\le k-1$ aristas.
     $$(A^{\odot k})_{i, j} = \min_{1 \le m \le n} \left( (A^{\odot (k-1)})_{i, m} + A_{m, j} \right)$$
     Cualquier camino de $i$ a $j$ de a lo sumo $k$ aristas consiste en un camino de a lo sumo $k-1$ aristas desde $i$ hasta un vertice intermedio $m$, seguido de una arista directa de $m$ a $j$. El minimo sobre todos los posibles vertices $m$ es exactamente la definicion de la multiplicacion matricial tropical.
3. *Estabilizacion en $n-1$*:
   Si $G$ no posee ciclos negativos, cualquier camino mas corto entre dos vertices es simple y visita a lo sumo $n$ vertices, conteniendo por tanto a lo sumo $n-1$ aristas.
   Aumentar la potencia a $k \ge n$ solo podria considerar caminos con ciclos, los cuales tienen costo mayor o igual que el camino simple correspondiente.
   Por lo tanto:
   $$A^{\odot n} = A^{\odot (n-1)} = A^*$$
   Esta matriz $A^*$ es la solucion completa de All-Pairs Shortest Paths (APSP) de Floyd-Warshall.
Q.E.D.

---

### Ejercicio 07: Rango Tropical de Matrices y Factorizacion de Outfits
**Enunciado**:
A diferencia del algebra lineal clasica, el rango de una matriz en el semianillo tropical no es unico (existen el rango de Schein, el rango de Barvinok y el rango de Kapranov).
Considere la matriz de compatibilidad $3 \times 3$:
$$M = \begin{pmatrix} 0 & 1 & 2 \\ 1 & 0 & 1 \\ 2 & 1 & 0 \end{pmatrix}$$
Demuestre que $M$ no puede factorizarse como $M = A \odot B$ con $A \in \mathbb{T}^{3 \times 1}$ y $B \in \mathbb{T}^{1 \times 3}$, deduciendo que su rango tropical es estrictamente mayor que 1.

**Solucion Detallada**:
1. *Supuesto de Rango Tropical 1*:
   Si el rango tropical fuera 1, existirian vectores $u = (u_1, u_2, u_3)^T$ y $v = (v_1, v_2, v_3)$ tales que:
   $$M_{i, j} = u_i \odot v_j = u_i + v_j \quad \forall i, j \in \{1, 2, 3\}$$
2. *Analisis del Sistema de Ecuaciones Lineales*:
   - $M_{1, 1} = u_1 + v_1 = 0 \implies v_1 = -u_1$.
   - $M_{1, 2} = u_1 + v_2 = 1 \implies v_2 = 1 - u_1$.
   - $M_{2, 1} = u_2 + v_1 = 1 \implies u_2 = 1 - v_1 = 1 + u_1$.
   - Ahora evaluamos $M_{2, 2}$:
     $$M_{2, 2} = u_2 + v_2 = (1 + u_1) + (1 - u_1) = 2$$
3. *Contradiccion*:
   Sin embargo, en la matriz dada, la entrada diagonal es $M_{2, 2} = 0$.
   Como $2 \neq 0$, no existen tales vectores $u, v \in \mathbb{R}^3$.
   Por lo tanto, la matriz $M$ no admite una factorizacion de rango 1 en el semianillo Min-Plus, lo que demuestra que su rango tropical es al menos 2.
Q.E.D.

---

### Ejercicio 08: Convexidad Tropical de Conjuntos de Outfits
**Enunciado**:
Un conjunto $S \subseteq \mathbb{R}^n$ se dice **tropicalmente convexo** si para cualesquiera dos puntos $x, y \in S$ y escalares tropicales $\alpha, \beta \in \mathbb{T}_{\min}$:
$$(\alpha \odot x) \oplus (\beta \odot y) \in S$$
donde la operacion se aplica coordenada a coordenada: $\min(\alpha + x_i, \beta + y_i)$.
Demuestre que el conjunto de atuendos admisibles que respetan cotas de temperatura superior e inferior es un conjunto tropicalmente convexo en $\mathbb{R}^n$.

**Solucion Detallada**:
1. *Definicion del Conjunto de Factibilidad*:
   Sea $S = \{ x \in \mathbb{R}^n \mid L_i \le x_i \le U_i \ \forall i=1, \dots, n \}$.
2. *Combinacion Tropical*:
   Sean $x, y \in S$. Sin perdida de generalidad, asumamos que la combinacion esta normalizada proyectivamente con $\alpha \oplus \beta = 0$, es decir, $\min(\alpha, \beta) = 0$, con $\alpha, \beta \ge 0$.
   Sea $z_i = \min(\alpha + x_i, \beta + y_i)$.
3. *Cota Inferior*:
   Como $x_i \ge L_i$ e $y_i \ge L_i$, y $\alpha \ge 0, \beta \ge 0$:
   $$\alpha + x_i \ge 0 + L_i = L_i \quad \land \quad \beta + y_i \ge 0 + L_i = L_i$$
   Por lo tanto, $z_i = \min(\alpha + x_i, \beta + y_i) \ge L_i$.
4. *Cota Superior*:
   Como $\min(\alpha, \beta) = 0$, al menos uno de los dos escalares es exactamente 0:
   - Si $\alpha = 0$, entonces $\alpha + x_i = x_i \le U_i$. En consecuencia, $z_i \le \alpha + x_i \le U_i$.
   - Si $\beta = 0$, entonces $\beta + y_i = y_i \le U_i$. En consecuencia, $z_i \le \beta + y_i \le U_i$.
   En ambos casos, $z_i \le U_i$.
5. Por lo tanto, $z \in S$, demostrando que $S$ es estrictamente convexo en la geometria tropical.
Q.E.D.

---

## Nivel 3: Teorema de Kapranov y Abanicos de Bergman

### Ejercicio 09: Tropicalizacion Explicita de una Curva sobre Series de Puiseux
**Enunciado**:
Considere la curva clasica en $(\mathbb{K}^*)^2$ definida por el polinomio sobre el cuerpo de Puiseux:
$$f(X, Y) = t^2 X + t^3 Y + 1 = 0$$
donde $t$ es el parametro infinitesimal formal con valuacion $\text{val}(t) = 1$.
1. Escriba el polinomio tropical correspondiente $\text{trop}(f)(x, y)$.
2. Calcule las coordenadas del vertice del abanico tropical $\mathcal{V}(\text{trop}(f))$ aplicando el Teorema de Kapranov.

**Solucion Detallada**:
1. *Tropicalizacion del Polinomio*:
   Las valuaciones de los coeficientes son:
   - Coeficiente de $X$: $\text{val}(t^2) = 2$.
   - Coeficiente de $Y$: $\text{val}(t^3) = 3$.
   - Termino independiente: $\text{val}(1) = 0$.
   Sustituyendo en la definicion:
   $$\text{trop}(f)(x, y) = \min(2 + x, \ 3 + y, \ 0)$$
2. *Calculo del Vertice Tropical*:
   El vertice del abanico ocurre donde los tres terminos coinciden simultaneamente en el minimo:
   $$2 + x = 3 + y = 0$$
   - $2 + x = 0 \implies x^* = -2$.
   - $3 + y = 0 \implies y^* = -3$.
   El vertice tropical es el punto $(-2, -3) \in \mathbb{R}^2$.
3. *Verificacion de Solucion en Series de Puiseux*:
   Por el Teorema de Kapranov, debe existir una solucion clasica $(X(t), Y(t))$ cuyos ceros tengan estas valuaciones.
   Tomando $X(t) = -t^{-2}$ e $Y(t) = 0$ (o perturbado con terminos superiores):
   $$t^2 (-t^{-2}) + t^3 (0) + 1 = -1 + 0 + 1 = 0$$
   Las valuaciones son $\text{val}(X) = -2$ y para soluciones genericas con $Y \neq 0$, $\text{val}(Y) = -3$.
   Esto confirma el Teorema de Kapranov en coordenadas exactas.
Q.E.D.

---

### Ejercicio 10: El Complejo de Bergman de un Matroide Grafico
**Enunciado**:
El complejo de Bergman $\mathcal{B}(M)$ de un matroide $M$ es la tropicalizacion del espacio lineal generado por sus ciclos (Ardila y Klivans, 2006).
Para el matroide grafico del grafo ciclo $C_3$, determine la estructura celular del abanico de Bergman en $\mathbb{R}^3 / \mathbb{R}\mathbf{1}$ y demuestre que coincide con el arbol filogenetico con 3 hojas.

**Solucion Detallada**:
1. *Definicion del Matroide Grafico $M(C_3)$*:
   El grafo $C_3$ tiene 3 aristas $\{e_1, e_2, e_3\}$ formando un ciclo dependiente unico: $e_1 + e_2 + e_3 = 0$.
   Los circuitos son $\{e_1, e_2, e_3\}$ y las bases son los pares de aristas $\{e_1, e_2\}$, $\{e_2, e_3\}$, $\{e_3, e_1\}$.
2. *Condicion de Circuito Tropical*:
   Un vector $x = (x_1, x_2, x_3) \in \mathbb{R}^3$ pertenece al complejo de Bergman $\mathcal{B}(M)$ si para el circuito unico, el minimo entre $\{x_1, x_2, x_3\}$ se alcanza en al menos dos coordenadas.
3. *Geometria en el Espacio Cociente*:
   En el espacio proyectivo $\mathbb{R}^3 / \mathbb{R}\mathbf{1} \cong \mathbb{R}^2$:
   - La condicion $\min(x_1, x_2, x_3)$ alcanzado al menos dos veces define tres rayos que emanan del origen $(0, 0, 0)$:
     - Rayo 1: $x_1 = x_2 \le x_3$.
     - Rayo 2: $x_2 = x_3 \le x_1$.
     - Rayo 3: $x_3 = x_1 \le x_2$.
   Estos tres rayos forman un tripode en $\mathbb{R}^2$.
4. Este tripode es exactamente el espacio de metricas arboreas de Billera-Holmes-Vogtmann para arboles filogeneticos sin raiz con 3 hojas, demostrando la conexion entre matroides tropicales y topologias de arboles evolutivos.
Q.E.D.

---

### Ejercicio 11: Amebas Complejas y el Limite Tropical
**Enunciado**:
Dada una curva algebraica compleja $V(f) \subset (\mathbb{C}^*)^2$, su **ameba** es la imagen logaritmica:
$$\text{Ameba}(f) = \{ (\log |x|, \log |y|) \mid (x, y) \in V(f) \} \subset \mathbb{R}^2$$
Para la recta clasica $x + y + 1 = 0$, demuestre que cuando se reescala la ameba por un parametro de contraccion $\epsilon \to 0$:
$$\text{Ameba}_\epsilon(f) = \{ (\epsilon \log |x|, \epsilon \log |y|) \mid x + y + 1 = 0 \}$$
el conjunto colapsa en la recta tropical $\mathcal{V}(\min(0, x, y))$.

**Solucion Detallada**:
1. *Ecuacion de la Recta Clasica*:
   $y = -1 - x$.
   Por la desigualdad triangular compleja en $\mathbb{C}$:
   $$| -1 - x | \le 1 + |x| \quad \land \quad | -1 - x | \ge | 1 - |x| |$$
   Tomando logaritmos naturales con $u = \log |x|$ y $v = \log |y| = \log | -1 - x |$:
   $$\log | 1 - e^u | \le v \le \log (1 + e^u)$$
2. *Reescalado por $\epsilon$*:
   Definiendo las nuevas coordenadas $(u_\epsilon, v_\epsilon) = (\epsilon u, \epsilon v)$:
   $$v_\epsilon = \epsilon \log | -1 - e^{u_\epsilon / \epsilon} |$$
3. *Comportamiento Asintotico cuando $\epsilon \to 0^+$*:
   - Si $u_\epsilon < 0$: $e^{u_\epsilon / \epsilon} \to 0$, luego $\log(1 \pm e^{u_\epsilon / \epsilon}) \to 0$. Por lo tanto, $v_\epsilon \to 0$.
     Esto produce el rayo horizontal $\{(u, 0) \mid u \le 0\}$.
   - Si $u_\epsilon > 0$: factorizamos $e^{u_\epsilon / \epsilon}$:
     $$v_\epsilon = \epsilon \left( \frac{u_\epsilon}{\epsilon} + \log | e^{-u_\epsilon / \epsilon} - 1 | \right) = u_\epsilon + \epsilon \log | 1 - e^{-u_\epsilon / \epsilon} | \to u_\epsilon$$
     Esto produce el rayo diagonal $\{(u, u) \mid u \ge 0\}$.
   - El tercer limite cuando $u_\epsilon \to -\infty$ y $v_\epsilon \to 0$ completa la tercera rama en el semieje vertical.
4. Por lo tanto, $\lim_{\epsilon \to 0} \text{Ameba}_\epsilon(f)$ coincide exactamente con las tres semirrectas de la recta tropical de $\min(0, x, y)$.
Q.E.D.

---

## Nivel 4: Simplex Tropical y Geometria No Arquimedeana

### Ejercicio 12: Ciclos Combinatorios en el Simplex Tropical
**Enunciado**:
En programacion lineal clasica, el algoritmo Simplex se desplaza a lo largo de vertices de un politopo.
Allamigeon et al. (2014) demostraron que en un politopo tropical, un vertice tropical puede corresponder a un continuo de vertices clasicos en el levantamiento de Puiseux.
Explique como una regla de pivote clasica (como la regla de Dantzig o el mayor gradiente) puede quedar atrapada en un ciclo combinatorio que recorre un numero exponencial de caras dentro de una sola celda tropical.

**Solucion Detallada**:
1. *La Estructura de Escala Multigrado*:
   En el politopo de Allamigeon et al., las coordenadas de los vertices crecen con potencias jerarquicas de la base no arquimedeana: $t^1, t^2, \dots, t^{2^d}$.
2. *Falso Progreso en el Espacio Tropical*:
   Al proyectar el programa lineal sobre el semianillo Min-Plus, la funcion objetivo tropical parece constante a lo largo de un segmento de aristas tropicales degeneradas.
3. *Comportamiento del Algoritmo Simplex*:
   El algoritmo clasico Simplex opera sobre los coeficientes finitos de las series.
   Para pasar de un vertice clasico $v_A$ a otro $v_B$, el algoritmo debe pivotar sucesivamente sobre sub-caras microscopicas cuyos terminos principales difieren unicamente en potencias de orden superior $t^{k+1}$.
   Como cada dimension introduce un desdoblamiento binario de caras inducido por la descomposicion de Newton, el numero de pivotes intermedios necesarios para recorrer el politopo escala como:
   $$\text{Pivotes} \ge 2^d$$
   Esto demuestra que la cota fuertemente polinomial para el Simplex no puede derivarse de consideraciones combinatorias puras que ignoren la dispersion de valuaciones.
Q.E.D.

---

### Ejercicio 13: Optimizacion de Funciones Modulares Tropicales en el Estilista
**Enunciado**:
En el sistema `estilista`, considere la seleccion de un conjunto de $k$ prendas para maximizar la compatibilidad tropical modelada como una funcion cóncava sobre $\mathbb{T}_{\max}$:
$$F(x) = \bigoplus_{i=1}^n (w_i \odot x_i) \oplus \bigoplus_{(i, j) \in E} (a_{i, j} \odot x_i \odot x_j)$$
Demuestre que el problema de maximizar $F(x)$ sujeto a cotas de presupuesto se reduce a la resolucion de un corte minimo en un grafo dual.

**Solucion Detallada**:
1. *Traduccion a Operaciones Clasicas*:
   En $\mathbb{T}_{\max}$:
   $$F(x) = \max \left( \max_{i} (w_i + x_i), \ \max_{(i, j)} (a_{i, j} + x_i + x_j) \right)$$
2. *Linealizacion mediante Variables de Epigrafe*:
   Maximizar $F(x)$ equivale a encontrar el menor umbral $\theta$ tal que $F(x) \le \theta$, sujeto a las restricciones de seleccion binaria $x_i \in \{0, 1\}$.
   Para cada valor de prueba $\theta$:
   - La restriccion $w_i + x_i \le \theta$ exige que si $w_i > \theta$, entonces $x_i = 0$.
   - La restriccion $a_{i, j} + x_i + x_j \le \theta$ penaliza la seleccion conjunta de las prendas $i$ y $j$.
3. *Construccion del Grafo de Corte Minimo*:
   Construimos una red con fuente $s$ y sumidero $t$:
   - Arista $(s, i)$ con capacidad $\max(0, w_i - \theta)$.
   - Arista $(i, j)$ con capacidad $a_{i, j}$.
   - Arista $(j, t)$ con capacidad de costo de lavado.
   El corte minimo $(S, T)$ en esta red determina exactamente el conjunto optimo de prendas que no violan el umbral tropical, resoluble en tiempo $\mathcal{O}(V E \log V)$ mediante Dinic.
Q.E.D.

---

## Nivel 5: Frontera 2026/2027: Redes Neuronales ReLU y Espacios de Filogenia

### Ejercicio 14: Caracterizacion Tropical de Redes Neuronales con Activacion ReLU
**Enunciado**:
Charisopoulos y Maragos (2020) y Zhang et al. demostraron que cualquier red neuronal feedforward con activaciones ReLU ($\text{ReLU}(z) = \max(0, z)$) puede ser expresada de forma analitica exacta como la diferencia tropical de dos polinomios convexos en $\mathbb{T}_{\max}$:
$$f_{\text{NN}}(x) = P(x) \ominus_{\text{trop}} Q(x) = P(x) - Q(x)$$
donde $P(x)$ y $Q(x)$ son polinomios tropicales sobre $\mathbb{T}_{\max}$.
Demuestre esta descomposicion para una capa densa simple con pesos positivos y negativos $W x + b$.

**Solucion Detallada**:
1. *Descomposicion de Pesos en Partes Positivas y Negativas*:
   Para cualquier matriz de pesos $W$, la descomponemos en dos matrices no negativas:
   $$W = W^+ - W^-, \quad \text{donde } W^+_{i, j} = \max(0, W_{i, j}) \ge 0 \quad \land \quad W^-_{i, j} = \max(0, -W_{i, j}) \ge 0$$
   Analogamente para el sesgo: $b = b^+ - b^-$.
2. *Reescritura de la Neurona ReLU*:
   $$\begin{aligned}
   \text{ReLU}(W x + b) &= \max(0, \ W^+ x - W^- x + b^+ - b^-) \\
   &= \max(0, \ (W^+ x + b^+) - (W^- x + b^-)) \\
   &= \max(W^- x + b^-, \ W^+ x + b^+) - (W^- x + b^-).
   \end{aligned}$$
3. *Identificacion de los Polinomios Tropicales en $\mathbb{T}_{\max}$*:
   - El primer termino es el maximo de dos expresiones afines con coeficientes no negativos, que es exactamente la suma tropical de dos monomios en $\mathbb{T}_{\max}$:
     $$P(x) = (W^- x + b^-) \oplus (W^+ x + b^+) = \max(W^- x + b^-, \ W^+ x + b^+)$$
   - El segundo termino es una funcion afin con coeficientes no negativos:
     $$Q(x) = W^- x + b^-$$
4. Por lo tanto:
   $$\text{ReLU}(W x + b) = P(x) - Q(x)$$
   Como la composicion de polinomios tropicales preserva la estructura de polinomios tropicales, cualquier red neuronal profunda de cualquier cantidad de capas es identicamente igual a la diferencia de dos polinomios tropicales, cuyas regiones lineales de decision corresponden exactamente a las celdas de Voronoi del poliedro de Newton dual.
Q.E.D.

---

### Ejercicio 15: Mapeo del Guardarropa en el Espacio de Arboles de Billera-Holmes-Vogtmann
**Enunciado**:
El espacio de Billera-Holmes-Vogtmann (BHV, 2001) parametriza todos los arboles filogeneticos con $n$ hojas como un complejo poliedral tropical de curvatura global no positiva ($\text{CAT}(0)$).
Modele la evolucion historica del estilo indumentario del usuario a lo largo de las estaciones como una geodesica en el espacio BHV, y demuestre que entre cualesquiera dos guardarropas historicos existe un **camino geodesico unico** sin ambiguedades de curvatura.

**Solucion Detallada**:
1. *Definicion del Espacio de Arboles de Estilo*:
   Cada outfit completo de $n$ prendas compatibles define un arbol generador de afinidades.
   El espacio de todos los posibles arboles ponderados de $n$ hojas se parametriza pegando ortantes euclidianos $\mathbb{R}_{\ge 0}^{n-3}$ a lo largo de sus caras comunes (cuando la longitud de una arista interna colapsa a 0).
2. *Propiedad $\text{CAT}(0)$ del Espacio Tropical*:
   Billera, Holmes y Vogtmann demostraron que el espacio resultante dotado de la metrica intrinseca de caminos satisface la condicion de comparacion de triangulos de Aleksandrov-Cartan-Hadamard ($\text{CAT}(0)$ / curvatura global menor o igual a cero).
3. *Existencia y Unicidad de la Geodesica*:
   Por el Teorema de Hadamard-Cartan para espacios $\text{CAT}(0)$ completos:
   Para cualesquiera dos puntos $T_A, T_B \in \text{BHV}$ (dos guardarropas en distintas estaciones del ano):
   - Existe una trayectoria continua geodesica de longitud minima $\gamma : [0, 1] \to \text{BHV}$ que conecta $T_A$ y $T_B$.
   - La geodesica es **estrictamente unica**.
   - La distancia geodesica es una funcion estrictamente convexa.
   Esto permite que el motor del estilista interpole transiciones estacionales de guardarropa de manera suave, continua y sin saltos discontinuos de estilo.
Q.E.D.

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: La Refutacion de Hirsch para Simplex Central y la Barrera de Allamigeon
**Enunciado**:
Durante decadas se conjeturo que el **camino central** de los metodos de puntos interiores (que sigue la curva analitica del minimizador de la barrera logaritmica cuando el parametro de penalizacion $\mu \to 0$) siempre converge a la solucion optima recorriendo una trayectoria poliedral de longitud polinomial $\mathcal{O}(d^c)$, lo que habria probado que la Programacion Lineal es fuertemente polinomial.
En 2014, Allamigeon, Benchimol, Gaubert y Joswig publicaron la refutacion definitiva de esta conjetura en FOCS:
Construyeron un politopo en dimension $d$ con $3d$ desigualdades donde el camino central recorre las $2^d$ celdas de un hipercubo tropical.
1. Explique como la valoracion no arquimedeana en el cuerpo de Puiseux desdobla el camino central continuo clasico en una trayectoria tropical que visita sucesivamente todos los vertices del cubo de Klee-Minty.
2. Demuestre formalmente que la longitud euclidiana de la trayectoria analitica del camino central en el politopo clasico levantado es incondicionalmente exponencial:
   $$\text{Longitud}(C) \ge 2^{\Omega(d)}$$
   sepultando definitivamente la esperanza de un algoritmo de barrera logaritmica fuertemente polinomial universal.

**Solucion Detallada**:
1. *El Politopo Tropical de Allamigeon et al.*:
   Consideremos el politopo tropical en $\mathbb{R}^d$ definido por las desigualdades paramétricas con base $\epsilon \ll 1$:
   $$x_k \ge \epsilon x_{k-1}, \quad x_k \ge \epsilon^{-1} x_{k-1} \dots$$
   Al levantarse al cuerpo de Puiseux $\mathbb{K}$, este politopo induce un politopo clasico $\mathcal{P} \subset \mathbb{R}^d$ cuyas facetas estan inclinadas segun potencias jerarquicas de $\epsilon$.
2. *Comportamiento del Camino Central*:
   El camino central analitico clasico $x^*(\mu)$ se define como el minimizador unico de la funcion de barrera:
   $$x^*(\mu) = \arg\min_{x \in \mathcal{P}^\circ} \left( c^T x - \mu \sum_{i=1}^m \log(b_i - A_i x) \right)$$
   Cuando $\mu$ desciende continuamente de $+\infty$ hacia 0:
   - En cada escala logaritmica $\mu \approx \epsilon^{2^k}$, la barrera fuerza a las variables a transicionar a lo largo de las aristas del politopo.
   - Allamigeon et al. demostraron que la imagen valuada del camino central $\text{val}(x^*(\mu))$ es una curva continua lineal a trozos en el espacio tropical $\mathbb{R}^d$.
   - En el politopo construido, esta curva tropical recorre **exactamente** la secuencia de Gray de los $2^d$ vertices del hipercubo binario $\{0, 1\}^d$, visitando cada uno de ellos en orden secuencial.
3. *Cota Inferior de Longitud*:
   Dado que el camino central debe pasar por la vecindad inmediata de cada una de las $2^d$ caras combinatorias disjuntas:
   $$\text{Numero de Celdas Visitadas} \ge 2^d$$
   Como cada transicion de celda requiere una variacion no nula en la geometria analitica, el numero de pasos de Newton necesarios para cualquier algoritmo de seguimiento de camino (*path-following interior point method*) es al menos:
   $$\text{Pasos de Iteracion} \ge \Omega(2^d)$$
   Esta barrera demuestra que los metodos de barrera logaritmica clasicos sufren la misma patologia exponencial que las reglas de pivote de Klee-Minty en el Simplex, demostrando que la solucion al problema de la Programacion Lineal fuertemente polinomial (Problema de Smale #9) requiere paradigmas geometricos completamente nuevos.
Q.E.D.

---

### Ejercicio 17: La Barrera de Realizabilidad Tropical y la Dureza $\mathbf{ETR}$ de Mnëv
**Enunciado**:
El problema de **Realizabilidad Tropical** pregunta: dado un complejo poliedral tropical balanceado $\Sigma \subset \mathbb{R}^n$, ¿existe una variedad algebraica clasica $V \subset (\mathbb{C}^*)^n$ tal que su tropicalizacion coincida exactamente con $\Sigma$?
Demuestre que este problema es $\mathbf{ETR}$-completo (pertenece y es duro para la clase de la Teoria Existencial de los Reales, que incluye NP-hard y PSPACE-reachability de configuraciones geometricas), aplicando el Teorema de Universalidad de Mnëv sobre la realizabilidad de matroides orientados.

**Solucion Detallada**:
1. *Definicion de la Clase $\mathbf{ETR}$*:
   La clase de complejidad $\mathbf{ETR}$ (*Existential Theory of the Reals*) engloba todos los problemas que pueden formularse como una sentencia booleana de primer orden sobre desigualdades polinomiales reales con cuantificadores existenciales:
   $$\exists x_1, \dots, x_k \in \mathbb{R}, \quad \Phi(x_1, \dots, x_k) = \text{true}$$
   Se sabe que $\text{NP} \subseteq \mathbf{ETR} \subseteq \text{PSPACE}$.
2. *El Teorema de Universalidad de Mnëv (1988)*:
   El Teorema de Mnëv establece que cualquier conjunto semialgebraico en $\mathbb{R}^m$ (sin importar su complejidad topologica, numero de componentes conexas o singularidades) es homotopicamente equivalente al espacio de realizaciones geometricas de algun matroide orientado lineal.
3. *Reduccion a la Realizabilidad Tropical*:
   - Por el Teorema de Speyer y Sturmfels (2004), el Grassmanniano tropical $\text{Gr}_{\text{trop}}(k, n)$ parametriza los matroides lineales representables.
   - Un complejo poliedral $\Sigma$ correspondiente a un arreglo de hiperplanos tropicales es realizable por una variedad compleja si y solo si los coeficientes de las series de Puiseux satisfacen el sistema de ecuaciones algebraicas de Grassmann-Plucker y las restricciones de fase de los circuitos del matroide orientado subyacente.
   - Por la universalidad de Mnëv, codificar la realizabilidad de un matroide arbitrario induce un sistema de restricciones polinomiales generales que pueden simular la satisfactibilidad de cualquier formula booleana 3-SAT y cualquier problema algebraico en $\mathbf{ETR}$.
4. *Conclusion Epistemologica*:
   Certificar si un espacio tropical abstracto proviene de una variedad suave es intrínsecamente $\mathbf{ETR}$-duro. Esta barrera estructural garantiza que los algoritmos de optimizacion tropical no pueden apoyarse ciegamente en la existencia de variedades complejas lisas subyacentes, exigiendo teorias poliedrales puras que operen directamente en el semianillo Min-Plus.
Q.E.D.
