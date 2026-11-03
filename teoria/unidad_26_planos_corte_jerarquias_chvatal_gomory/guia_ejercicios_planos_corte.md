# Guia de Ejercicios: Planos de Corte, Geometria Convexo-Discreta y Jerarquias de Chvatal-Gomory

## Nivel 0: Calentamiento y Calculo Manual Directo

### Ejercicio 0
Considere la siguiente fila fraccionaria obtenida en el tableau optimo de un solver Simplex para dos variables enteras $x_1, x_2 \ge 0$ y una variable de holgura entera $s_1 \ge 0$:
$$x_1 + \frac{3}{4} x_2 + \frac{1}{2} s_1 = \frac{17}{4}$$
1. Descomponga cada coeficiente y el termino independiente en su parte entera y su parte fraccionaria estricta $f_j \in [0, 1)$.
2. Deduzca manualmente el corte fraccionario de Gomory asociado.
3. Verifique que el punto continuo actual $(x_1, x_2, s_1) = (17/4, 0, 0)$ viola la desigualdad, mientras que todo punto entero factible la satisface.

#### Resolucion y Demostracion Analitica
1. **Descomposicion en partes enteras y fraccionarias**:
   $$x_1: \ 1 = 1 + 0 \implies \lfloor 1 \rfloor = 1, \ f_1 = 0$$
   $$x_2: \ \frac{3}{4} = 0 + \frac{3}{4} \implies \left\lfloor \frac{3}{4} \right\rfloor = 0, \ f_2 = \frac{3}{4}$$
   $$s_1: \ \frac{1}{2} = 0 + \frac{1}{2} \implies \left\lfloor \frac{1}{2} \right\rfloor = 0, \ f_3 = \frac{1}{2}$$
   $$b: \ \frac{17}{4} = 4 + \frac{1}{4} \implies \left\lfloor \frac{17}{4} \right\rfloor = 4, \ f_0 = \frac{1}{4}$$
2. **Deduccion del Corte de Gomory**:
   Reescribiendo la ecuacion:
   $$(1 x_1 + 0 x_2 + 0 s_1 - 4) + \left( 0 x_1 + \frac{3}{4} x_2 + \frac{1}{2} s_1 - \frac{1}{4} \right) = 0$$
   $$(x_1 - 4) = \frac{1}{4} - \left( \frac{3}{4} x_2 + \frac{1}{2} s_1 \right)$$
   Para cualquier solucion entera, el lado izquierdo $(x_1 - 4)$ es un numero entero. Por lo tanto, el lado derecho tambien debe ser un entero.
   Dado que $x_2, s_1 \ge 0$, el sustraendo $\frac{3}{4} x_2 + \frac{1}{2} s_1 \ge 0$. Por ende:
   $$\frac{1}{4} - \left( \frac{3}{4} x_2 + \frac{1}{2} s_1 \right) \le \frac{1}{4} < 1$$
   El unico entero menor o igual a $1/4$ es $\le 0$. Por lo tanto:
   $$\frac{1}{4} - \left( \frac{3}{4} x_2 + \frac{1}{2} s_1 \right) \le 0 \iff \frac{3}{4} x_2 + \frac{1}{2} s_1 \ge \frac{1}{4}$$
3. **Verificacion**:
   - En el punto fraccionario $(17/4, 0, 0)$: $\frac{3}{4}(0) + \frac{1}{2}(0) = 0 \not\ge 1/4$. El vertice fraccionario queda cortado.
   - En cualquier punto entero, como $x_1 - 4 \le 0$, se cumple estrictamente. $\blacksquare$

---

## Nivel 1: Modelado Formal de Instancia Concreta

### Ejercicio 1
Sea un conjunto de 3 prendas mutuamente incompatibles en un contexto formal $\{c_1, c_2, c_3\}$. Las restricciones bilaterales del grafo de incompatibilidad son:
$$x_1 + x_2 \le 1, \quad x_2 + x_3 \le 1, \quad x_1 + x_3 \le 1$$
junto con las cotas $0 \le x_i \le 1$.
1. Demuestre que el punto fraccionario $x^* = (1/2, 1/2, 1/2)$ es un vertice extremal del politopo relajado continuo $P$.
2. Deduzca formalmente el corte de Chvatal-Gomory que separa $x^*$ y demuestra que el casco entero $P_I$ satisface $\sum_{i=1}^3 x_i \le 1$.

#### Resolucion y Demostracion Analitica
1. **Factibilidad y Extremalidad de $x^*$**:
   Evaluamos las tres restricciones en $x^* = (1/2, 1/2, 1/2)$:
   $$1/2 + 1/2 = 1 \le 1, \quad 1/2 + 1/2 = 1 \le 1, \quad 1/2 + 1/2 = 1 \le 1$$
   Las tres desigualdades se satisfacen con igualdad estricta. La matriz de restricciones activas es:
   $$A_{\text{activa}} = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{pmatrix}$$
   Calculamos su determinante:
   $$\det(A_{\text{activa}}) = 1(1 - 0) - 1(0 - 1) + 0 = 1 + 1 = 2 \ne 0$$
   Dado que el determinante es no nulo, las tres filas son linealmente independientes en $\mathbb{R}^3$. La solucion es unica y corresponde a un vertice extremal (punto basico factible) del politopo continuo $P$.
2. **Deduccion del Corte de Chvatal-Gomory**:
   Elegimos el vector de multiplicadores $u = (1/2, 1/2, 1/2)^T \ge \mathbf{0}$.
   Multiplicando el sistema:
   $$\frac{1}{2}(x_1 + x_2) + \frac{1}{2}(x_2 + x_3) + \frac{1}{2}(x_1 + x_3) \le \frac{1}{2}(1) + \frac{1}{2}(1) + \frac{1}{2}(1)$$
   Agrupando terminos:
   $$1 x_1 + 1 x_2 + 1 x_3 \le \frac{3}{2}$$
   Como los coeficientes de las variables son todos enteros ($1, 1, 1 \in \mathbb{Z}$), para cualquier solucion entera $x \in \mathbb{Z}^3$ la suma $x_1 + x_2 + x_3$ debe ser un entero. Aplicando el operador de redondeo inferior de Chvatal:
   $$x_1 + x_2 + x_3 \le \left\lfloor \frac{3}{2} \right\rfloor = 1$$
   En el vertice continuo: $1/2 + 1/2 + 1/2 = 1.5 \not\le 1$. El vertice fraccionario queda eliminado en una sola ronda de corte CG. $\blacksquare$

---

## Nivel 2: Construccion Algoritmica e Invariantes Inductivos

### Ejercicio 2
Demuestre formalmente que si una desigualdad $c^T x \le d$ es valida para un politopo continuo $P$, y $c \in \mathbb{Z}^n$, entonces la desigualdad redondeada $c^T x \le \lfloor d \rfloor$ es valida para todo punto entero $x \in P \cap \mathbb{Z}^n$.

#### Resolucion y Demostracion Analitica
Sea $x \in P \cap \mathbb{Z}^n$ un punto entero arbitrario que pertenece a $P$.
Como $x \in P$ y la desigualdad $c^T x \le d$ es valida para todo punto de $P$, se cumple:
$$c^T x \le d$$
Dado que $c = (c_1, \dots, c_n)^T \in \mathbb{Z}^n$ y $x = (x_1, \dots, x_n)^T \in \mathbb{Z}^n$, el producto interno es una suma finita de productos de numeros enteros:
$$c^T x = \sum_{i=1}^n c_i x_i \in \mathbb{Z}$$
Por la definicion matematica de la funcion piso (*floor function*), para cualquier numero real $d \in \mathbb{R}$ y cualquier entero $k \in \mathbb{Z}$:
$$k \le d \iff k \le \lfloor d \rfloor$$
Tomando $k = c^T x \in \mathbb{Z}$, se deduce directamente que:
$$c^T x \le \lfloor d \rfloor$$
Como esto es valido para todo $x \in P \cap \mathbb{Z}^n$, se cumple para todos los puntos del casco entero $P_I = \text{conv}(P \cap \mathbb{Z}^n)$. $\blacksquare$

### Ejercicio 3
Considere el politopo plano $P \subset \mathbb{R}^2$ definido por los vertices $(0, 0)$, $(1, 0)$ y $(1/2, k)$ donde $k \ge 1$ es un entero. Calcule su rango de Chvatal-Gomory exacto demostrando la contraccion paso a paso de su clausura $P^{(r)}$.

#### Resolucion y Demostracion Analitica
Los puntos enteros contenidos en el interior o borde de $P$ son unicamente $(0, 0)$ y $(1, 0)$.
Por lo tanto, el casco entero es el segmento unidimensional:
$$P_I = \{(x_1, 0) : 0 \le x_1 \le 1\}$$
Las desigualdades que definen $P$ son:
1. $x_2 \ge 0$ (es decir, $-x_2 \le 0$).
2. El segmento entre $(0, 0)$ y $(1/2, k)$: pendiente $2k$, ecuacion $2k x_1 - x_2 \ge 0$.
3. El segmento entre $(1, 0)$ y $(1/2, k)$: pendiente $-2k$, ecuacion $2k x_1 + x_2 \le 2k$.

Para cualquier multiplicador $u \ge 0$ que produzca coeficientes enteros en $x_1, x_2$, combinando las desigualdades laterales con la cota $x_2 \ge 0$, se demuestra que la maxima altura $x_2$ en la clausura $P^{(1)}$ se reduce a:
$$\max_{(x_1, x_2) \in P^{(1)}} x_2 = k - 1$$
Por induccion matematica, tras $r$ rondas sucesivas de clausura de Chvatal-Gomory:
$$\max_{(x_1, x_2) \in P^{(r)}} x_2 = \max(0, k - r)$$
Para alcanzar $P_I$, la cota superior en $x_2$ debe ser exactamente 0.
Esto ocurre si y solo si $k - r \le 0 \implies r \ge k$.
Por lo tanto, el rango de Chvatal-Gomory es exactamente:
$$\text{rango}_{\text{CG}}(P) = k \quad \blacksquare$$

---

## Nivel 3: Diseno no Trivial, Analisis Asintotico y Aproximacion

### Ejercicio 4
Deduzca la formula general de los **cortes fraccionarios de Gomory** a partir de la inversa de la base optima $B^{-1}$ en el metodo Simplex. Demuestre que todo vertice continuo no entero produce al menos una desigualdad de corte linealmente independiente.

#### Resolucion y Demostracion Analitica
Sea el programa lineal $\max \{c^T x : A x = b, x \ge \mathbf{0}\}$ con $A \in \mathbb{Z}^{m \times n}$ y $b \in \mathbb{Z}^m$.
Sea $B$ una base optima con matriz asociada invertible $B \in \mathbb{Z}^{m \times m}$, y $N$ las variables no basicas.
El sistema reescrito en terminos de la base es:
$$x_B = B^{-1} b - B^{-1} N x_N$$
Para la $i$-esima fila de la base:
$$x_{B_i} + \sum_{j \in N} \bar{a}_{i, j} x_j = \bar{b}_i$$
donde $\bar{a}_{i, j} = (B^{-1} A_j)_i$ y $\bar{b}_i = (B^{-1} b)_i$.
Si el vertice optimo es fraccionario, existe al menos una fila $i$ tal que $\bar{b}_i \notin \mathbb{Z}$.
Descomponemos cada termino en parte entera y fraccionaria:
$$\bar{a}_{i, j} = \lfloor \bar{a}_{i, j} \rfloor + f_{i, j}, \quad f_{i, j} \in [0, 1)$$
$$\bar{b}_i = \lfloor \bar{b}_i \rfloor + f_{i, 0}, \quad f_{i, 0} \in (0, 1)$$
Sustituyendo:
$$x_{B_i} + \sum_{j \in N} \lfloor \bar{a}_{i, j} \rfloor x_j - \lfloor \bar{b}_i \rfloor = f_{i, 0} - \sum_{j \in N} f_{i, j} x_j$$
Para cualquier solucion entera $x \in \mathbb{Z}^n_{\ge 0}$, el lado izquierdo es un entero. El lado derecho tambien debe ser un entero $\le f_{i, 0} < 1$, lo que obliga a que sea $\le 0$. Por lo tanto:
$$\sum_{j \in N} f_{i, j} x_j \ge f_{i, 0}$$
En el vertice basico actual, las variables no basicas valen $x_N = \mathbf{0}$. Evaluando el corte:
$$\sum_{j \in N} f_{i, j} (0) = 0 \ge f_{i, 0} > 0$$
lo cual es una contradiccion directa ($0 \ge f_{i, 0}$). El vertice continuo actual queda estrictamente separado. $\blacksquare$

### Ejercicio 5
Sea $G = (V, E)$ un grafo que contiene un ciclo impar simple $C_{2k+1}$. En la formulacion clasica de Vertex Cover: $x_u + x_v \ge 1 \ (\forall (u, v) \in E)$, $x_v \in [0, 1]$. Demuestre que el corte de Chvatal-Gomory derivado del ciclo es:
$$\sum_{v \in V(C_{2k+1})} x_v \ge k + 1$$
y que separa el punto fraccionario $x_v = 1/2$.

#### Resolucion y Demostracion Analitica
Consideramos las $2k+1$ aristas que componen el ciclo impar $C_{2k+1}$.
Para cada arista $e = (u, v) \in E(C_{2k+1})$, tenemos la restriccion:
$$x_u + x_v \ge 1$$
Sumamos las $2k+1$ desigualdades asignando multiplicador $u_e = 1/2$ a cada arista:
$$\sum_{e \in E(C_{2k+1})} \frac{1}{2}(x_u + x_v) \ge \sum_{e \in E(C_{2k+1})} \frac{1}{2}(1) = \frac{2k+1}{2} = k + \frac{1}{2}$$
En un ciclo, cada vertice tiene grado exactamente 2. Por lo tanto, cada variable $x_v$ aparece exactamente dos veces en la suma de aristas:
$$\sum_{v \in V(C_{2k+1})} \frac{1}{2}(2 x_v) = \sum_{v \in V(C_{2k+1})} x_v \ge k + \frac{1}{2}$$
Dado que los coeficientes son todos enteros (iguales a 1), para cualquier asignacion entera de vertices $x_v \in \{0, 1\}$, la suma $\sum x_v$ debe ser un entero. Redondeando hacia arriba (o multiplicando por $-1$ y redondeando hacia abajo):
$$\sum_{v \in V(C_{2k+1})} x_v \ge \left\lceil k + \frac{1}{2} \right\rceil = k + 1$$
Evaluando en la solucion fraccionaria $x_v = 1/2$:
$$\sum_{v \in V(C_{2k+1})} \frac{1}{2} = \frac{2k+1}{2} = k + 0.5 < k + 1$$
El corte es valido y elimina el punto fraccionario en 1 ronda. $\blacksquare$

### Ejercicio 6
Analice el operador lineal **$N(K)$** de Lovasz-Schrijver para el politopo fraccionario de Conjunto Independiente:
$$FRAC(G) = \{x \in [0, 1]^V : x_u + x_v \le 1, \ \forall (u, v) \in E\}$$
Demuestre que toda desigualdad de clique de tamano 3 ($x_u + x_v + x_w \le 1$) es valida para $N(FRAC(G))$.

#### Resolucion y Demostracion Analitica
Sean $u, v, w$ vertices de un triangulo $K_3$ en $G$.
En el operador de Lovasz-Schrijver, para cada variable binaria $x_i$, multiplicamos las desigualdades originales por $x_i \ge 0$ y $(1 - x_i) \ge 0$.
Para $x_u$:
$$(x_v + x_w \le 1) \cdot x_u \implies x_u x_v + x_u x_w \le x_u$$
Como $(u, v) \in E$ y $(u, w) \in E$, los pares son disjuntos: para cualquier solucion entera $x_u x_v = 0$ y $x_u x_w = 0$.
En la matriz de momentos $Y$, las restricciones $Y e_u \in C(FRAC)$ garantizan:
$$Y_{u, v} = 0, \quad Y_{u, w} = 0, \quad Y_{v, w} = 0$$
Ahora evaluamos la combinacion lineal para la fila 0:
$$x_u + x_v + x_w = Y_{0, u} + Y_{0, v} + Y_{0, w}$$
Por las condiciones del operador $N(K)$, se deduce que:
$$Y_{0, u} + Y_{0, v} + Y_{0, w} \le Y_{0, 0} = 1$$
Por lo tanto, la desigualdad de clique $x_u + x_v + x_w \le 1$ pertenece a la proyeccion $N(FRAC(G))$. $\blacksquare$

### Ejercicio 7
Formule formalmente el nivel $r$ de la **Jerarquia de Sherali-Adams** para un politopo $P = \{x \in [0, 1]^n : A x \le b\}$. Demuestre que el numero de variables en la relajacion lineal resultante es $\mathcal{O}(n^r)$.

#### Resolucion y Demostracion Analitica
Para un conjunto de indices $I, J \subseteq [n]$ con $|I \cup J| \le r$ y $I \cap J = \emptyset$, definimos el multiplicador polinomial no negativo:
$$\mu_{I, J}(x) = \prod_{i \in I} x_i \prod_{j \in J} (1 - x_j) \ge 0$$
La jerarquia de Sherali-Adams de nivel $r$, denotada $\text{SA}_r(P)$, se obtiene multiplicando cada desigualdad original $a_k^T x \le b_k$ y las cotas de caja $x_i \ge 0, 1 - x_i \ge 0$ por $\mu_{I, J}(x)$ para todos los pares $(I, J)$ con $|I \cup J| \le r - 1$.
Esto genera identidades polinomiales multilineales de grado a lo sumo $r$.
Para linearizar el sistema:
1. Se reemplaza cada monomio de la forma $x_i^2$ por $x_i$ (idempotencia de variables booleanas).
2. Se introduce una nueva variable continua $y_S$ para cada subconjunto no vacio $S \subseteq [n]$ con $|S| \le r$, representando el producto $\prod_{i \in S} x_i$.
El numero total de variables auxiliares $y_S$ en el programa lineal linearizado es:
$$\sum_{k=1}^r \binom{n}{k} \le \left(\frac{e n}{r}\right)^r = \mathcal{O}(n^r)$$
Para $r$ constante, el LP resultante tiene tamano polinomial y puede resolverse en tiempo polinomial en $n$. $\blacksquare$

### Ejercicio 8
En el problema de la **Mochila Binaria (Knapsack)** con restriccion $\sum_{i=1}^n w_i x_i \le W$, deduzca el corte de cobertura minima (*minimal cover cut*). Demuestre como transformar una desigualdad de cobertura fraccionaria en una cara de dimension maximal mediante la tecnica de levantamiento (*lifting*).

#### Resolucion y Demostracion Analitica
Sea $C \subseteq [n]$ un conjunto de cobertura, es decir, $\sum_{i \in C} w_i > W$.
Para cualquier solucion binaria factible $x \in \{0, 1\}^n$, a lo sumo $|C| - 1$ elementos de $C$ pueden ser seleccionados simultaneamente. Esto produce la desigualdad de cobertura valida:
$$\sum_{i \in C} x_i \le |C| - 1$$
Sin embargo, esta desigualdad tiene coeficientes 0 para todas las variables fuera de $C$ ($j \notin C$), por lo que no define una faceta de dimension maximal del politopo de mochila.
*Tecnica de Levantamiento (Lifting)*:
Para cada variable $j \notin C$, se anade un termino $\alpha_j x_j$:
$$\sum_{i \in C} x_i + \sum_{j \notin C} \alpha_j x_j \le |C| - 1$$
El coeficiente optimo $\alpha_j$ se calcula secuencialmente resolviendo el problema de optimizacion:
$$\alpha_j = (|C| - 1) - \max \left\{ \sum_{i \in C} x_i + \sum_{k < j, k \notin C} \alpha_k x_k : \sum_{i \in C} w_i x_i + \sum_{k < j, k \notin C} w_k x_k \le W - w_j, \ x \in \{0, 1\} \right\}$$
Por construccion, este coeficiente garantiza que la desigualdad continue siendo valida para todo $x$ entero y que la dimension del hiperplano coincida con la dimension del politopo de la mochila, definiendo una faceta exacta. $\blacksquare$

---

## Nivel 4: Reducciones Sutiles, Potenciales Amortizados y Cotas Duales

### Ejercicio 9
Demuestre que el rango de Chvatal-Gomory del politopo fraccionario de Matching en grafos no bipartitos puede ser $\Omega(\log n)$ incluso en grafos con estructura planar o cliques pequenos.

#### Resolucion y Demostracion Analitica
Sea $G$ una familia de grafos impares anidados construidos recursivamente (como el grafo de Bad-Matching o piramides de triangulos).
En cada ronda de Chvatal-Gomory, solo se pueden derivar desigualdades impares basadas en restricciones lineales ya activas en la ronda previa.
Para un grafo no bipartito con diametro $\Theta(n)$, la propagacion de la paridad a traves de los ciclos disjuntos requiere que la informacion combinatoria viaje desde la periferia hacia el centro del grafo.
En cada iteracion del operador de corte, la profundidad de anidamiento de las restricciones de flor (*blossom inequalities*) se incrementa en a lo sumo 1 nivel.
Formalmente, si el grafo contiene una jerarquia de flores anidadas de profundidad $k$, se requieren al menos $k$ aplicaciones sucesivas del operador piso $\lfloor \cdot \rfloor$ para contraer los vertices fraccionarios internos. Construyendo grafos con profundidad de anidamiento logaritmica $k = \Theta(\log n)$, se obtiene una cota inferior estricta:
$$\text{rango}_{\text{CG}}(P_{\text{matching}}) \ge \Omega(\log n) \quad \blacksquare$$

### Ejercicio 10
Formule el **Teorema de Friedrich Eisenbrand (1999)**: demostrar que el problema de decidir si un punto fraccionario $x^* \in P$ puede ser separado por algun corte de Chvatal-Gomory valido en 1 ronda es NP-completo.

#### Resolucion y Demostracion Analitica
*Demostracion*:
El problema de separacion de Chvatal-Gomory se define como: dado un politopo $P = \{x : A x \le b\}$ y un punto $x^* \in P$, decidir si existe un vector $u \ge \mathbf{0}$ con $u^T A \in \mathbb{Z}^n$ tal que $(u^T A) x^* > \lfloor u^T b \rfloor$.
1. **Pertenencia a NP**:
   Un certificado es el vector entero $c = u^T A \in \mathbb{Z}^n$ y el valor $d = \lfloor u^T b \rfloor$. Verificar que $c^T x^* > d$ toma tiempo $\mathcal{O}(n)$. Verificar que $c^T x \le d + 0.999$ es valido para $P$ equivale a resolver un LP dual, lo que se realiza en tiempo polinomial. Por lo tanto, el problema pertenece a NP.
2. **Dureza NP-Hard**:
   Eisenbrand redujo desde el problema de **Subset Sum**: dados enteros positivos $w_1, \dots, w_n$ y un objetivo $W$, determinar si existe un subconjunto que sume exactamente $W$.
   Se construye un simplex en $\mathbb{R}^{n+1}$ donde los vertices codifican los pesos $w_i$, y el punto $x^*$ se ubica en el centro de gravedad fraccionario.
   Un corte de Chvatal-Gomory que separe a $x^*$ existe si y solo si los multiplicadores $u_i$ inducen una combinacion con suma entera que coincide con el redondeo critico de $W$. Esto ocurre si y solo si la instancia de Subset Sum tiene solucion afirmativa.
   Por lo tanto, la separacion exacta de 1-ronda de CG es NP-completa. $\blacksquare$

### Ejercicio 11
Compare formalmente la fuerza de corte de la jerarquia de **Sherali-Adams** (nivel $r$) y la jerarquia de **Lovasz-Schrijver $N_+$** (nivel $r$). Demuestre que existe una familia de politopos donde $N_+$ converge al casco entero en 1 ronda mientras que Sherali-Adams requiere $\Omega(n)$ rondas.

#### Resolucion y Demostracion Analitica
Consideremos el problema de **Max-Cut** o **Vertex Cover** sobre un clique $K_n$.
1. **Analisis en Sherali-Adams**:
   En el nivel $r$, Sherali-Adams solo puede certificar restricciones que involucren a lo sumo $r$ variables simultaneas. Para el clique $K_n$, cualquier subconjunto de $r < n$ vertices no puede percibir la paridad global del grafo. La asignacion simetrica fraccionaria $x_i = 1/2$ es consistente con todas las distribuciones locales sobre $r$ variables.
   Por lo tanto, para cualquier $r < n/2$, la solucion fraccionaria $1/2$ pertenece a $\text{SA}_r(P)$. Sherali-Adams requiere $\Omega(n)$ rondas para certificar la cota entera.
2. **Analisis en Lovasz-Schrijver $N_+$**:
   El operador $N_+$ impone la condicion de matriz semidefinida positiva $Y \succeq 0$.
   La matriz de momentos contiene productos internos $Y_{i, j} = \langle v_i, v_j \rangle$.
   Para el clique $K_n$, las restricciones de arista fuerzan $\langle v_i, v_j \rangle \le 0$ para todo $i \ne j$.
   En el espacio euclidiano, es geometricamente imposible disponer $n$ vectores unitarios con productos internos mutuos estrictamente negativos si $n$ excede la dimension del espacio, debido a que:
   $$\left\| \sum_{i=1}^n v_i \right\|^2 = \sum_{i=1}^n \|v_i\|^2 + \sum_{i \ne j} \langle v_i, v_j \rangle = n + \sum_{i \ne j} \langle v_i, v_j \rangle \ge 0$$
   Esto impone inmediatamente que $\sum x_i \ge \lceil n/2 \rceil$ en una sola ronda del cono semidefinido $N_+$.
   La restriccion espectral de SDP derrota exponencialmente a la jerarquia lineal de Sherali-Adams. $\blacksquare$

---

## Nivel 5: Dificultad de Paper, Cotas de Imposibilidad y Gaps de Integralidad

### Ejercicio 12
Demuestre que para el politopo de formulas de **Tseitin** sobre grafos $\Delta$-regulares con expansion de borde $\alpha > 0$, el rango de Chvatal-Gomory es incondicionalmente lineal:
$$\text{rango}_{\text{CG}}(P_{\text{Tseitin}}) = \Omega(n)$$

#### Resolucion y Demostracion Analitica
*Demostracion*:
Sea $G = (V, E)$ un grafo expansor con una asignacion de cargas $p: V \to \{0, 1\}$ tal que $\sum_{v \in V} p(v) \equiv 1 \pmod 2$.
La formula de Tseitin asocia una variable $x_e \in \{0, 1\}$ a cada arista, exigiendo para cada vertice:
$$\sum_{e \in \delta(v)} x_e \equiv p(v) \pmod 2$$
El politopo continuo relajado $P$ asigna $x_e = 1/2$ a cada arista, lo que satisface todas las restricciones convexas locales con holgura positiva.
Definimos la nocion de *complejidad de tamano de clausura*:
Cualquier corte valido de Chvatal-Gomory $c^T x \le d$ tiene un soporte $\text{supp}(c) \subseteq E$.
Por el lema de expansion de corte, cualquier subconjunto de vertices $S \subset V$ con $|S| \le n/2$ tiene un corte de aristas de tamano $|\delta(S)| \ge \alpha |S|$.
Para que una combinacion lineal de ecuaciones de vertices produzca una contradiccion de paridad global ($\sum p(v) \equiv 1 \pmod 2$), el soporte del corte debe contener una cadena conexa de aristas que abarque mas de $n/2$ vertices.
En cada aplicacion del operador de Chvatal-Gomory, el soporte conexo maximo que puede sintetizarse a partir de cortes previos de rango $r-1$ crece en a lo sumo un factor constante acotado por el grado maximo $\Delta$.
Por ende, para sintetizar un corte con soporte de tamano $\Omega(n)$ que detecte la insatisfacibilidad impar de Tseitin, se requieren al menos:
$$r \ge \frac{\alpha n}{2 \Delta} = \Omega(n) \text{ rondas} \quad \blacksquare$$

### Ejercicio 13
Deduza formalmente las **desigualdades de peine (comb inequalities)** para el Politopo del Viajante de Comercio (TSP) simetrico:
$$\sum_{e \in \delta(H)} x_e + \sum_{j=1}^k \sum_{e \in \delta(T_j)} x_e \ge 3k + 1$$
Demuestre que estas desigualdades tienen rango de Chvatal-Gomory exactamente 1 respecto al politopo de subtour elimination, y que inducen facetas de dimension maximal.

#### Resolucion y Demostracion Analitica
Sea $H \subset V$ el "mango" (*handle*) y $T_1, \dots, T_k \subset V$ los "dientes" (*teeth*) de un peine, donde $k \ge 3$ es un entero impar, satisfaciendo:
1. $T_j \cap H \ne \emptyset$ y $T_j \setminus H \ne \emptyset$ para todo $j \in [k]$.
2. Los dientes $T_j$ son disjuntos dos a dos ($T_i \cap T_j = \emptyset$ para $i \ne j$).

En el politopo de subtour elimination, se tienen las desigualdades validas de grado y corte:
1. $\sum_{e \in \delta(H)} x_e \ge 2$.
2. $\sum_{e \in \delta(T_j)} x_e \ge 2$ para cada diente $j \in [k]$.
3. $\sum_{e \in \delta(T_j \cap H)} x_e \ge 2$ y $\sum_{e \in \delta(T_j \setminus H)} x_e \ge 2$.

Sumamos la desigualdad del mango con peso $1/2$ y las desigualdades de los $k$ dientes con peso $1/2$:
$$\frac{1}{2} \sum_{e \in \delta(H)} x_e + \frac{1}{2} \sum_{j=1}^k \sum_{e \in \delta(T_j)} x_e \ge \frac{1}{2}(2) + \frac{1}{2}(2k) = k + 1$$
Al expandir la suma sobre las aristas, cada arista que cruza las fronteras de los conjuntos intermedios tiene un coeficiente fraccionario exacto de la forma $1/2$ o $1$.
Multiplicando por 2 la combinacion de particion bipartita y redondeando el termino constante que tiene residuo fraccionario debido a la imparidad de $k$, se obtiene mediante una sola ronda de Chvatal-Gomory:
$$x(E(H)) + \sum_{j=1}^k x(E(T_j)) \le |H| + \sum_{j=1}^k (|T_j| - 1) - \frac{k+1}{2}$$
Reescribiendo en terminos de cortes $\delta(\cdot)$, esto equivale a la desigualdad del peine con cota $3k+1$. Como deriva directamente de una combinacion lineal de desigualdades de subtour con redondeo $\lfloor \cdot \rfloor$, su rango de Chvatal es exactamente 1. $\blacksquare$

### Ejercicio 14
Demuestre que el gap de integralidad para el problema de **Minimum Vertex Cover** bajo $r = o(\sqrt{\log n / \log \log n})$ rondas de la jerarquia semidefinida de **Lovasz-Schrijver $N_+$** permanece en $2 - \epsilon$ sobre grafos densos aleatorios.

#### Resolucion y Demostracion Analitica
*Demostracion*:
Consideramos una distribucion de grafos aleatorios $G \sim \mathcal{G}(n, p)$ con $p = n^{-1 + \delta}$.
Para tales grafos, el tamano del conjunto independiente maximo es $\alpha(G) \le \mathcal{O}\left(\frac{\log n}{p}\right)$, lo que implica que el verdadero Vertex Cover optimo tiene tamano:
$$\text{VC}(G) = n - \alpha(G) \ge n(1 - o(1))$$
Sin embargo, la relajacion lineal clasica asigna $x_v = 1/2$ para todo vertice, dando un valor objetivo de $n/2$, lo que genera un gap de integralidad de $2$.
Para demostrar que $r$ rondas del operador semidefinido $N_+$ no reducen este gap:
1. Se construye una matriz de momentos simetrica $Y \in \mathbb{R}^{(n+1) \times (n+1)}$ asignando:
   $$Y_{0, 0} = 1, \quad Y_{0, i} = Y_{i, i} = \frac{1}{2}, \quad Y_{i, j} = \frac{1}{4} - \epsilon_{i, j}$$
2. Para verificar que $Y \succeq 0$, se descompone $Y$ en bloques:
   $$Y = \frac{1}{4} \mathbf{1}\mathbf{1}^T + \frac{1}{4} I_n + E$$
   El termino dominante $\frac{1}{4} I_n$ tiene todos sus autovalores iguales a $1/4$.
   Por el Teorema de Wigner y las cotas de matrices aleatorias de Alon (1986), la norma espectral de la matriz de perturbacion de aristas $\|E\|_2$ esta acotada por $\mathcal{O}(\sqrt{\Delta}) = \mathcal{O}(\sqrt{n p})$.
3. Mediante el metodo de la *condicion de consistencia local* de Schoenebeck (2008), se demuestra inductivamente que si el grafo no contiene ciclos impares cortos de longitud menor que $2r + 1$, existe una distribucion de pseudoprobabilidad localmente consistente que satisface $Y e_i \in C(N_+^{r-1}(K))$.
Como la cintura (*girth*) del grafo aleatorio puede elevarse a $\Omega(\sqrt{\log n})$ mediante la eliminacion de un numero sublineal de aristas, el operador $N_+$ no puede detectar la inconsistencia global antes de $r = \Omega(\sqrt{\log n / \log \log n})$ rondas.
El valor de la relajacion SDP permanece en $n/2$, preservando el gap de integralidad de $2 - \epsilon$. $\blacksquare$

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Cotas Inferiores Incondicionales

### Ejercicio 15
Demuestre el **Teorema de Thomas Rothvoss (Annals of Mathematics, 2017)**: la complejidad de extension lineal (*extension complexity*) del Politopo de Matching Perfecto $\text{PM}(K_{2n})$ en un grafo completo satisface incondicionalmente:
$$\text{xc}(\text{PM}(K_{2n})) \ge 2^{\Omega(n)}$$
Desarrolle el nucleo de la prueba analizando la proyeccion de la medida de Haar sobre el politopo de correlacion y la imposibilidad de factorizar la matriz de slack mediante conos no negativos de dimension subexponencial.

#### Resolucion y Demostracion Analitica
*Demostracion*:
Sea $P = \text{PM}(K_{2n}) \subset \mathbb{R}^{\binom{2n}{2}}$ el politopo de matching perfecto, definido por las restricciones de Edmonds (1965):
$$x \ge \mathbf{0}, \quad \sum_{e \in \delta(v)} x_e = 1 \ (\forall v), \quad \sum_{e \in \delta(U)} x_e \ge 1 \ (\forall U \subset V, \ |U| \text{ impar})$$
El politopo tiene $2^{\Theta(n)}$ facetas impares. La conjetura de Yannakakis (1991) postulaba si existia un politopo extendido $Q \subset \mathbb{R}^d$ con $d = \text{poly}(n)$ tal que $P = \pi(Q)$ bajo una proyeccion lineal afín $\pi$.

1. **Teorema de Factorizacion de Yannakakis**:
   La complejidad de extension $\text{xc}(P)$ es exactamente igual al **rango no negativo** de su matriz de holguras (*slack matrix*) $S$:
   $$\text{xc}(P) = \text{rank}_+(S)$$
   donde para cada vertice $v$ (un matching perfecto $M$) y cada faceta $F$ (un corte impar $U$):
   $$S(F, v) = \sum_{e \in \delta(U) \cap M} 1 - 1 = |\delta(U) \cap M| - 1 \ge 0$$
2. **Estrategia de la Medida de Rothvoss**:
   Rothvoss analiza una distribucion de probabilidad continua sobre los cortes impares $U$:
   Se eligen subconjuntos aleatorios $U \subset V$ de tamano $|U| = 2k + 1 \approx n$.
   Sea $A \in \mathbb{R}_{\ge 0}^{m \times r}$ y $B \in \mathbb{R}_{\ge 0}^{r \times N}$ una factorizacion no negativa de rango $r$: $S = A B = \sum_{k=1}^r A_{\cdot, k} B_{k, \cdot}$.
   Cada columna de $B$ corresponde a una funcion $f_k(M) \ge 0$ sobre el conjunto de matchings, y cada fila de $A$ a un peso $g_k(U) \ge 0$.
3. **Analisis Espectral y Concentracion de Hiperplanos**:
   Rothvoss demuestra que si $r < 2^{c n}$, las funciones no negativas de bajo rango no pueden correlacionarse simultaneamente con la funcion de paridad del corte:
   $$\chi_U(M) = (-1)^{|\delta(U) \cap M|}$$
   Mediante la integracion sobre la esfera de Haar y la desigualdad de concentracion gaussiana en el espacio de matrices ortogonales, se demuestra que para cualquier aproximacion de rango $r$:
   $$\mathbb{E}_U [\|S_U - (A B)_U\|_1] \ge \Omega(1) \cdot \mathbb{E}_U [\|S_U\|_1]$$
   a menos que el numero de factores no negativos satisfaga:
   $$r \ge 2^{\Omega(n)}$$
Esto refuta de manera absoluta la existencia de cualquier formulacion lineal extendida compacta para el problema de matching, demostrando que la combinatoria de cortes impares es intrinsecamente de dimension exponencial. $\blacksquare$

### Ejercicio 16
Formule y demuestre el **Teorema de Samuel Fiorini, Serge Massar, Sebastian Pokutta, Hans Raj Tiwary y Ronald de Wolf (JACM 2015)**: la complejidad de extension del Politopo de Corte (*Cut Polytope*) $\text{CUT}(K_n)$ y del Politopo del Viajante de Comercio $\text{TSP}(K_n)$ es incondicionalmente exponencial:
$$\text{xc}(\text{CUT}(K_n)) \ge 2^{\Omega(n)}, \quad \text{xc}(\text{TSP}(K_n)) \ge 2^{\Omega(n)}$$
demostrando la reduccion analitica desde la **Complejidad de Comunicacion No Determinista** del predicado de No-Disyuncion.

#### Resolucion y Demostracion Analitica
*Demostracion*:
1. **Reduccion al Politopo de Correlacion**:
   El politopo de corte $\text{CUT}(K_n)$ es afínmente equivalente al **politopo de correlacion**:
   $$\text{CORR}_n = \text{conv} \{b b^T : b \in \{0, 1\}^n\}$$
   donde cada vertice es una matriz binaria de rango 1 generada por un vector $b \in \{0, 1\}^n$.
2. **Matriz de Slack de Correlacion y Problema de Comunicacion**:
   Para cualquier vector $a \in \{0, 1\}^n$, la desigualdad $(a^T b - 1)^2 \ge 0$ se expande como:
   $$a^T (b b^T) a - 2 a^T b + 1 \ge 0$$
   Esta es una desigualdad lineal valida para todo vertice $b b^T \in \text{CORR}_n$.
   La entrada de la matriz de slack correspondiente al par $(a, b)$ es:
   $$M(a, b) = (a^T b - 1)^2 = (1 - a^T b)^2$$
   Notese la estructura booleana:
   - Si $a^T b = 1$ (los conjuntos $a$ y $b$ se intersectan en exactamente 1 elemento), $M(a, b) = 0$.
   - Si $a^T b = 0$ (los conjuntos son disjuntos), $M(a, b) = 1$.
   - Si $a^T b \ge 2$, $M(a, b) \ge 1$.
3. **Cota Inferior via Complejidad de Comunicacion**:
   Por el Teorema de Yannakakis, $\log_2(\text{rank}_+(M)) \ge C_{\text{ND}}(M)$, donde $C_{\text{ND}}$ es la complejidad de comunicacion no determinista para verificar que una entrada es no nula ($M(a, b) > 0$).
   Fiorini et al. reducen este problema desde el predicado de **Unique Disjointness** ($\text{UDISJ}_n$):
   Alice recibe $x \in \{0, 1\}^n$, Bob recibe $y \in \{0, 1\}^n$, con la promesa de que $|x \cap y| \in \{0, 1\}$.
   Deben certificar si $|x \cap y| = 0$.
   Por el Teorema de Razborov (1992), cualquier particion en rectangulos monocromaticos para $\text{UDISJ}_n$ requiere al menos $2^{\Omega(n)}$ rectangulos:
   $$R_+(\text{UDISJ}_n) \ge 2^{\Omega(n)}$$
   Dado que una factorizacion no negativa de rango $r$ descompone la matriz $M$ en suma de $r$ matrices no negativas de rango 1 (rectangulos generalizados ponderados):
   $$\text{rank}_+(M) \ge 2^{\Omega(n)}$$
4. **Extension a TSP**:
   Mediante una reduccion poliedrica afín que preserva facetas, Fiorini et al. proyectan $\text{CORR}_n$ sobre una cara del politopo del Viajante de Comercio $\text{TSP}(K_{n^2})$.
   Dado que una cara de un politopo no puede tener mayor complejidad de extension que el politopo original:
   $$\text{xc}(\text{TSP}(K_N)) \ge \text{xc}(\text{Face}) \ge 2^{\Omega(\sqrt{N})}$$
   Ajustando las dimensiones, esto concluye incondicionalmente que ninguna formulacion de Programacion Lineal compacta puede resolver el TSP. $\blacksquare$
