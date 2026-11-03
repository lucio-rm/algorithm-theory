# Guia de Ejercicios y Problemas de Frontera: Logica Monadica de Segundo Orden (MSO), Teorema del Arbol de Rabin y Juegos de Borel

---

## Nivel 0: Formulas MSO Basicas y Automatas sobre Palabras Infinitas

### Ejercicio 01: Evaluacion de Formulas en la Logica $S1S$
**Enunciado**:
La logica monadica de segundo orden con un sucesor ($S1S$) formaliza propiedades sobre el orden de los numeros naturales $(\mathbb{N}, 0, \text{succ}, <)$.
1. Escriba una formula formal en $S1S$ que exprese que un subconjunto $X \subseteq \mathbb{N}$ contiene infinitos elementos.
2. Escriba una formula en $S1S$ que exprese que un subconjunto $X \subseteq \mathbb{N}$ contiene exclusivamente numeros pares, utilizando unicamente la relacion sucesor y cuantificacion de segundo orden sin introducir la operacion suma $+$ primitivamente.

**Solucion Detallada**:
1. *Subconjunto Infinito*:
   Un conjunto $X$ es infinito si y solo si para todo numero natural $n$, existe algun elemento $m \in X$ estrictamente mayor que $n$:
   $$\text{Infinito}(X) :\equiv \forall n, \exists m, (n < m \land m \in X)$$
   donde la relacion $x < y$ se define en $S1S$ diciendo que $y$ pertenece a todo conjunto cerrado bajo sucesores que contiene al sucesor de $x$:
   $$x < y :\equiv \forall Z, \left( (\text{succ}(x) \in Z \land \forall z, (z \in Z \to \text{succ}(z) \in Z)) \to y \in Z \right)$$
2. *Conjunto de Numeros Pares*:
   Podemos caracterizar al conjunto de todos los pares $\text{Even} \subseteq \mathbb{N}$ como el menor conjunto que contiene al cero y contiene a $\text{succ}(\text{succ}(n))$ si contiene a $n$:
   $$\text{EsPar}(E) :\equiv 0 \in E \land \forall x, (x \in E \leftrightarrow \text{succ}(\text{succ}(x)) \in E) \land \forall x, (\text{succ}(0) \notin E)$$
   Entonces, la afirmacion de que un conjunto arbitrario $X$ solo contiene pares es simplemente:
   $$\forall x, (x \in X \to x \in E)$$
   donde $E$ es el conjunto caracterizado precedentemente.
Q.E.D.

---

### Ejercicio 02: Automata de Buchi para la Propiedad "Infinitamente a Menudo Limpia"
**Enunciado**:
Disene un automata no determinista de Buchi (NBA) sobre el alfabeto $\Sigma = \{L, S\}$ (donde $L$ representa dia con ropa limpia y $S$ dia con ropa sucia) que acepte exactamente aquellas trazas infinitas $\alpha \in \Sigma^\omega$ donde la ropa limpia se usa infinitamente a menudo:
$$\mathbf{G}\mathbf{F} L \equiv \{ \alpha \in \Sigma^\omega \mid \text{la letra } L \text{ aparece infinitas veces en } \alpha \}$$
Especifique la tupla formal $(Q, \Sigma, q_0, \delta, F)$ y justifique la aceptacion.

**Solucion Detallada**:
1. *Definicion del Automata*:
   - Estados: $Q = \{q_0, q_1\}$.
   - Estado inicial: $q_0$.
   - Estados de aceptacion de Buchi: $F = \{q_1\}$.
   - Transiciones $\delta$:
     - $\delta(q_0, S) = \{q_0\}$ (permanecer en espera ante ropa sucia).
     - $\delta(q_0, L) = \{q_0, q_1\}$ (transicion no determinista: al ver $L$, puede pasar al estado de testigo de aceptacion $q_1$).
     - $\delta(q_1, S) = \{q_0\}$ (tras certificar $L$, vuelve a $q_0$ si ve $S$).
     - $\delta(q_1, L) = \{q_1\}$ (permanece en aceptacion si sigue viendo $L$).
2. *Condicion de Aceptacion de Buchi*:
   Una ejecucion infinita $\rho = r_0 r_1 r_2 \dots$ es aceptada si $\text{Inf}(\rho) \cap F \neq \emptyset$, es decir, el estado $q_1$ es visitado infinitas veces.
   - Si $L$ aparece un numero finito de veces, existe un indice $k$ tal que para todo $t > k$, la letra es $S$. A partir de ese momento, el automata queda atrapado en el estado $q_0$, visitando $q_1$ a lo sumo un numero finito de veces, por lo que la traza es rechazada.
   - Si $L$ aparece infinitas veces, existe una corrida no determinista que transiciona a $q_1$ exactamente en cada aparicion de $L$, visitando $q_1$ infinitas veces y aceptando la traza.
Q.E.D.

---

## Nivel 1: Automatas de Rabin, Paridad y Complementacion

### Ejercicio 03: La Asimetria de Complementacion de Automatas de Buchi
**Enunciado**:
Considere el lenguaje sobre $\{a, b\}^\omega$:
$$\mathcal{L} = \{ \alpha \in \{a, b\}^\omega \mid \text{la letra } a \text{ aparece un numero finito de veces} \} = \mathbf{F}\mathbf{G} b$$
1. Construya un automata de Buchi no determinista (NBA) de 2 estados que acepte $\mathcal{L}$.
2. Demuestre que **ningun** automata de Buchi determinista (DBA) puede aceptar este lenguaje, demostrando que los DBAs son estrictamente menos expresivos que los NBAs.

**Solucion Detallada**:
1. *Construccion del NBA*:
   - Estados $Q = \{q_0, q_1\}$, inicial $q_0$, aceptador $F = \{q_1\}$.
   - Transiciones:
     - Desde $q_0$: con $a$ o $b$, puede quedarse en $q_0$. Con $b$, puede adivinar que no habra mas $a$ y saltar a $q_1$.
     - Desde $q_1$: con $b$, transiciona a $q_1$. Con $a$, no hay transicion (muere).
   Si $a$ aparece un numero finito de veces, el automata espera hasta la ultima $a$ y salta a $q_1$, permaneciendo en $q_1$ para siempre y siendo aceptado.
2. *Demostracion de Imposibilidad Determinista*:
   Supongamos que existe un DBA $\mathcal{D} = (Q, \Sigma, q_0, \delta, F)$ que reconoce $\mathcal{L}$.
   - La palabra $w_1 = b^\omega$ pertenece a $\mathcal{L}$, luego la corrida determinista visita algun estado de $F$. Sea $u_1 = b^{k_1}$ un prefijo finito tal que $\delta(q_0, u_1) \in F$.
   - La palabra $w_2 = u_1 a b^\omega$ pertenece a $\mathcal{L}$, luego tras la letra $a$, debe visitar nuevamente $F$. Sea $u_2 = u_1 a b^{k_2}$ tal que $\delta(q_0, u_2) \in F$.
   - Iterando inductivamente para todo $m \ge 1$, construimos prefijos finitos $u_m = u_{m-1} a b^{k_m}$ tales que $\delta(q_0, u_m) \in F$.
   - Consideremos la palabra infinita limite:
     $$w_\infty = u_1 a b^{k_2} a b^{k_3} a b^{k_4} \dots$$
     Por construccion, $w_\infty$ contiene infinitas letras $a$, luego $w_\infty \notin \mathcal{L}$.
     Sin embargo, la corrida unica y determinista de $\mathcal{D}$ sobre $w_\infty$ pasa por los estados $\delta(q_0, u_m) \in F$ para cada $m$, visitando $F$ infinitas veces.
     En consecuencia, $\mathcal{D}$ acepta erroneamente $w_\infty$, lo cual es una contradiccion.
   Por lo tanto, ningun DBA puede reconocer $\mathbf{F}\mathbf{G} b$.
Q.E.D.

---

### Ejercicio 04: Equivalencia entre Condiciones de Paridad y Condiciones de Rabin
**Enunciado**:
Demuestre formalmente que cualquier condicion de paridad $\Omega : Q \to \{0, \dots, d\}$ puede ser convertida de manera equivalente en una condicion de aceptacion de Rabin de tamano a lo sumo $\lceil d/2 \rceil$.

**Solucion Detallada**:
1. *Definicion de Paridad*:
   Un conjunto de estados infinitos $U = \text{Inf}(\rho)$ satisface la condicion de paridad si la maxima prioridad en $U$ es par:
   $$\max_{q \in U} \Omega(q) \text{ es par}$$
2. *Construccion de los Pares de Rabin*:
   Para cada prioridad par $2k \le d$, definimos el par de Rabin $(L_k, U_k)$ como:
   - $U_k = \{ q \in Q \mid \Omega(q) = 2k \}$ (estados con prioridad par exacta $2k$).
   - $L_k = \{ q \in Q \mid \Omega(q) > 2k \}$ (estados con prioridad estrictamente superior a $2k$).
3. *Verificacion de Equivalencia*:
   - Asumamos que $\max_{q \in U} \Omega(q) = 2k$ (par).
     Entonces, ningun estado de $U$ tiene prioridad $> 2k$, luego $U \cap L_k = \emptyset$. Ademas, existe al menos un estado en $U$ con prioridad $2k$, luego $U \cap U_k \neq \emptyset$. El par $(L_k, U_k)$ se satisface.
   - Reciprocamente, asumamos que para algun $k$, $U \cap L_k = \emptyset$ y $U \cap U_k \neq \emptyset$.
     Como $U \cap L_k = \emptyset$, ningun estado en $U$ supera $2k$. Como $U \cap U_k \neq \emptyset$, la maxima prioridad observada en $U$ es exactamente $2k$, que es un numero par.
   Por lo tanto, la condicion de paridad es semanticamente identica a la condicion de Rabin con $\lfloor d/2 \rfloor + 1$ pares.
Q.E.D.

---

### Ejercicio 05: Especificacion en Calculo $\mu$ Modal de Recurrencia Fuerte
**Enunciado**:
En el calculo $\mu$ modal, formalice la especificacion: "En todo camino de ejecucion del guardarropa, es siempre posible alcanzar un estado donde una campera este limpia, y se garantiza que el usuario nunca quedara sin calzado apto".
Escriba la formula utilizando los operadores modales $\mathbf{AX}, \mathbf{EX}, \mu, \nu$ y compruebe su monotonicidad sintactica.

**Solucion Detallada**:
1. *Propiedad de Seguridad*: "Nunca quedar sin calzado apto" es una propiedad global de invariancia invariante temporal:
   $$\phi_{\text{seguridad}} = \nu Z. (\text{CalzadoApto} \land \mathbf{AX} Z)$$
2. *Propiedad de Liveness Alcanzable*: "Siempre es posible alcanzar una campera limpia" significa que desde cualquier estado alcanzable, existe una trayectoria finita que llega a $\text{CamperaLimpia}$:
   $$\psi_{\text{alcanzable}} = \mu Y. (\text{CamperaLimpia} \lor \mathbf{EX} Y)$$
   Exigir esto en todo estado alcanzable requiere envolverlo en un punto fijo maximo:
   $$\phi_{\text{liveness}} = \nu W. (\psi_{\text{alcanzable}} \land \mathbf{AX} W)$$
3. *Formula Combinada*:
   $$\Phi = \nu X. \left( \text{CalzadoApto} \land (\mu Y. (\text{CamperaLimpia} \lor \mathbf{EX} Y)) \land \mathbf{AX} X \right)$$
4. *Monotonicidad Sintactica*:
   Todas las variables de punto fijo ($X$ e $Y$) aparecen bajo un numero par de negaciones (cero negaciones). Por el Teorema de Knaster-Tarski, la funcion semantica asociada es un operador monótono en el reticulo completo $(\mathcal{P}(V), \subseteq)$, garantizando que el punto fijo existe y se calcula en tiempo polinomial sobre la cantidad de estados del grafo.
Q.E.D.

---

## Nivel 2: Resolucion de Juegos de Paridad y Algoritmo de Zielonka

### Ejercicio 06: Resolucion Paso a Paso de un Juego de Paridad Finito
**Enunciado**:
Considere el juego de paridad con 4 vertices $V = \{1, 2, 3, 4\}$:
- Vertices del Jugador 0 (circulos): $V_0 = \{1, 3\}$.
- Vertices del Jugador 1 (cuadrados): $V_1 = \{2, 4\}$.
- Aristas dirigidas: $E = \{(1, 2), (2, 1), (2, 3), (3, 4), (4, 3), (4, 1)\}$.
- Prioridades: $\Omega(1) = 2$, $\Omega(2) = 1$, $\Omega(3) = 4$, $\Omega(4) = 3$.
Determine analiticamente los conjuntos ganadores $W_0$ y $W_1$, y exhiba las estrategias posicionales ganadoras $\sigma_0$ y $\sigma_1$.

**Solucion Detallada**:
1. *Analisis de Prioridades*:
   - Prioridad 4 (par, maxima global): vertice 3.
   - Prioridad 3 (impar): vertice 4.
   - Prioridad 2 (par): vertice 1.
   - Prioridad 1 (impar): vertice 2.
2. *Subjuego entre Vertices 3 y 4*:
   - En el vertice 3 ($V_0$), el Jugador 0 solo puede ir a 4: $(3, 4)$.
   - En el vertice 4 ($V_1$), el Jugador 1 puede elegir ir a 3 o ir a 1.
     - Si el Jugador 1 elige ir a 3: la partida entra en el ciclo $3 \to 4 \to 3 \to \dots$. Las prioridades visitadas son $\{3, 4\}$. La maxima prioridad es $\max(3, 4) = 4$ (par). Por lo tanto, el Jugador 0 gana este ciclo.
     - Para evitar perder, el Jugador 1 elegira la arista $(4, 1)$.
3. *Subjuego entre Vertices 1 y 2*:
   - Desde 1 ($V_0$), el Jugador 0 va a 2.
   - Desde 2 ($V_1$), el Jugador 1 puede elegir ir a 1 o ir a 3.
     - Si va a 1: ciclo $1 \to 2 \to 1 \dots$ con prioridades $\{1, 2\}$. La maxima es 2 (par), ganando el Jugador 0.
     - Si va a 3: el juego pasa a 3, forzando a ir a 4, donde la maxima prioridad sigue siendo 4 (par).
4. *Conclusion de Regiones Ganadoras*:
   Cualquiera sea la eleccion del Jugador 1, el Jugador 0 puede forzar que la prioridad maxima infinita sea 4 o 2, ambas pares.
   - $W_0 = \{1, 2, 3, 4\}$.
   - $W_1 = \emptyset$.
   - Estrategia ganadora del Jugador 0: $\sigma_0(1) = 2$, $\sigma_0(3) = 4$.
Q.E.D.

---

### Ejercicio 07: Complejidad Amortizada del Algoritmo Recursivo de Zielonka
**Enunciado**:
El algoritmo de Zielonka (1998) resuelve juegos de paridad mediante atraccion de dominios y recursion sobre la maxima prioridad $d$.
Demuestre que el tiempo de ejecucion en el peor caso satisface la cota de recurrencia:
$$T(n, d) \le T(n, d-1) + T(n - |A|, d) + \mathcal{O}(m)$$
y deduzca que $T(n, d) = \mathcal{O}(m \cdot n^d)$.

**Solucion Detallada**:
1. *Mecanica del Algoritmo*:
   Sea $p = d$ la maxima prioridad presente en el juego, y sea $i = p \bmod 2$ el jugador favorecido por $p$.
   - Paso 1: Sea $U = \{ v \in V \mid \Omega(v) = p \}$. Se calcula el atractor del Jugador $i$ hacia $U$, denotado $A = \text{Attr}_i(U)$. El calculo del atractor insume tiempo $\mathcal{O}(m)$ mediante busqueda hacia atras tipo BFS/DFS inverso.
   - Paso 2: Se resuelve recursivamente el subjuego sobre el grafo restringido $G' = G \setminus A$, cuya maxima prioridad es a lo sumo $d - 1$. Esto insume tiempo $T(n - |A|, d - 1) \le T(n, d-1)$.
   - Paso 3: Sea $(W'_0, W'_1)$ la solucion en $G'$. Si el conjunto ganador del oponente $W'_{1-i}$ es vacio, entonces el Jugador $i$ gana en todo el grafo, retornando $W_i = V$.
   - Paso 4: Si $W'_{1-i} \neq \emptyset$, el Jugador $1-i$ puede ganar definitivamente en $B = \text{Attr}_{1-i}(W'_{1-i})$. Se elimina $B$ del grafo y se resuelve un segundo llamado recursivo sobre $G \setminus B$, que tiene a lo sumo $n - |B|$ vertices pero puede reintroducir la prioridad $d$.
2. *Resolucion de la Cota de Peor Caso*:
   En el peor caso (construcciones adversarias de Friedmann, 2011), $|A| = 1$ o $|B| = 1$, provocando la recurrencia:
   $$T(n, d) \le T(n, d-1) + T(n-1, d) + \mathcal{O}(m)$$
   Esta es la recurrencia de los coeficientes binomiales $\binom{n+d}{d}$, cuya asintotica satisface:
   $$T(n, d) = \mathcal{O}\left( m \cdot \left(\frac{n+d}{d}\right)^d \right) = \mathcal{O}(m \cdot n^d)$$
Q.E.D.

---

### Ejercicio 08: Demostracion de la Determinacion Posicional de Juegos de Paridad
**Enunciado**:
Demuestre que en todo juego de paridad finito, los jugadores no necesitan recordar la historia pasada de jugadas: para cada jugador existe una estrategia ganadora que es una funcion pura del vertice actual $\sigma_i : V_i \to V$.

**Solucion Detallada**:
1. *Induccion sobre el Numero de Aristas y Prioridades*:
   Procedemos por induccion sobre el par $(d, |E|)$, donde $d$ es la maxima prioridad y $|E|$ es la cantidad de aristas.
   - Si $d = 0$, todos los vertices tienen prioridad 0 (par). El Jugador 0 gana cualquier juego que no este vacio. Cualquier estrategia sin ciclos de autodestruccion es ganadora y puramente posicional.
2. *Paso Inductivo*:
   Sea $p$ la maxima prioridad. Sin perdida de generalidad, asumamos que $p$ es par (favorece al Jugador 0).
   Sea $U = \{v \in V \mid \Omega(v) = p\}$, y sea $A = \text{Attr}_0(U)$ su atractor.
   Por definicion de atractor, en $A$ el Jugador 0 posee una estrategia posicional $\sigma_{\text{attr}} : A \cap V_0 \to A$ que garantiza alcanzar $U$ en un numero finito de pasos, independientemente de lo que haga el Jugador 1.
3. *Restriccion al Subgrafo Complementario*:
   Consideremos el juego $G \setminus A$. En este grafo, la prioridad $p$ ha sido eliminada por completo, luego su maxima prioridad es a lo sumo $p - 1$.
   Por hipotesis inductiva, el juego $G \setminus A$ esta determinado posicionalmente con estrategias $(\sigma'_0, \sigma'_1)$ y particion $(W'_0, W'_1)$.
4. *Ensamblaje de Estrategias Posicionales*:
   - Si $W'_1 = \emptyset$, el Jugador 0 gana en todo el juego combinando:
     $$\sigma_0(v) = \begin{cases} \sigma_{\text{attr}}(v) & \text{si } v \in A \cap V_0 \\ \sigma'_0(v) & \text{si } v \in W'_0 \cap V_0 \end{cases}$$
     Esta funcion esta bien definida en cada nodo individual sin mirar el historial.
   - Si $W'_1 \neq \emptyset$, el atractor $B = \text{Attr}_1(W'_1)$ permite al Jugador 1 forzar la victoria en $B$ con una estrategia posicional que nunca sale de $B$.
   Por lo tanto, la determinacion es siempre libre de memoria.
Q.E.D.

---

## Nivel 3: Algoritmo Cuasi-Polinomial y Teorema de Rabin

### Ejercicio 09: Codificacion de Testigos en el Algoritmo Cuasi-Polinomial de Calude et al.
**Enunciado**:
En el algoritmo cuasi-polinomial (STOC 2017), un testigo para el Jugador 0 es una secuencia de contadores que registra cuantas veces cada prioridad impar ha ocurrido desde la ultima ocurrencia de una prioridad par mayor.
Demuestre que truncar estos contadores a un valor umbral $b = \lceil \log_2 n \rceil$ es suficiente para garantizar la correccion del algoritmo sin perder falsos negativos.

**Solucion Detallada**:
1. *Principio del Palomar en Ciclos de Grafos*:
   El grafo del juego posee $n = |V|$ vertices. Cualquier camino simple puede tener a lo sumo $n$ pasos antes de repetir un vertice y formar un ciclo.
2. *Compresion Logaritmica de Contadores*:
   Sea $c_k$ el contador de ocurrencias de la prioridad impar $k$.
   Calude et al. demostraron que si una prioridad impar $k$ ocurre mas de $2^b$ veces sin ser purgada por una prioridad par superior, la trayectoria ha completado necesariamente un ciclo dominado por prioridades impares.
   Fijando el tamano del contador a:
   $$b = \lceil \log_2 n \rceil$$
   el valor maximo que el contador puede registrar es $2^b \ge n$.
3. *Espacio de Estados Cuasi-Polinomial*:
   El numero de palabras de longitud $d/2$ con letras en $\{0, 1, \dots, b\}$ y suma acotada por $b$ satisface la cota combinatoria de estrellas y barras:
   $$N_{\text{testigos}} = \binom{b + \lfloor d/2 \rfloor}{\lfloor d/2 \rfloor} \le n^{\mathcal{O}(\log d)}$$
   Al reemplazar el juego de paridad original por un juego de alcanzabilidad sobre $V \times \text{Testigos}$, el tamano del nuevo grafo es cuasi-polinomial, resoluble en tiempo lineal sobre su tamano mediante BFS hacia atras:
   $$\text{Tiempo Total} = \mathcal{O}(m \cdot n^{\mathcal{O}(\log d)})$$
Q.E.D.

---

### Ejercicio 10: Teorema del Arbol de Rabin y el Lema de Complementacion
**Enunciado**:
La dificultad matematica suprema del Teorema de Rabin (1969) radica en demostrar que la clase de lenguajes de arboles infinitos aceptados por automatas de Rabin es cerrada bajo **complementacion**: si $\mathcal{L}$ es aceptado por $\mathcal{A}$, entonces $\Sigma^\omega \setminus \mathcal{L}$ es aceptable por algun automata de Rabin $\mathcal{B}$.
Explique como la determinacion de juegos de paridad sobre grafos infinitos de arboles proporciona una demostracion moderna y constructiva del lema de complementacion de Rabin sin construir la torre de arboles de Safra.

**Solucion Detallada**:
1. *Formulacion del Juego de Aceptacion*:
   Dado un automata de arboles $\mathcal{A}$ y un arbol de entrada $T : \{0, 1\}^* \to \Sigma$, la pregunta de si $\mathcal{A}$ acepta $T$ equivale a la existencia de una corrida aceptadora.
   Esto se modela como un juego de paridad entre dos jugadores:
   - El **Automata (Verificador)** elige transiciones no deterministas $(q_L, q_R) \in \Delta(q, T(u))$.
   - El **Camino (Pathfinder)** elige hacia que rama del arbol descender (0 para izquierda o 1 para derecha).
2. *Dualidad por Determinacion*:
   Por el Teorema de Determinacion Posicional (Mostowski/Emerson-Jutla), en cualquier juego de paridad, si el Verificador no tiene una estrategia ganadora, entonces el Pathfinder posee una **estrategia ganadora posicional**.
3. *Construccion del Automata Complementario*:
   Un arbol $T$ **no** pertenece a $\mathcal{L}(\mathcal{A})$ si y solo si el Pathfinder gana el juego de aceptacion.
   Una estrategia posicional para el Pathfinder asigna a cada nodo del arbol una direccion de avance y una prioridad testigo.
   Por lo tanto, el automata complementario $\mathcal{B}$ no determinista simplemente adivina la estrategia ganadora del Pathfinder sobre el arbol $T$ y verifica que en todas las ramas inducidas, la prioridad maxima infinita es impar.
   Esto reduce la complementacion a un cambio de prioridades $\Omega'(q) = \Omega(q) + 1$, cerrando la prueba de decidibilidad de $S2S$.
Q.E.D.

---

### Ejercicio 11: Teorema de Determinacion de Borel de Donald Martin (Nivel $\mathbf{\Sigma}_1^0$)
**Enunciado**:
Demuestre el Teorema de Martin para el caso base donde el conjunto objetivo $A \subseteq X^\omega$ es un **conjunto abierto** en la topologia producto (juegos de alcanzabilidad infinita / clase $\mathbf{\Sigma}_1^0$).

**Solucion Detallada**:
1. *Caracterizacion de Conjuntos Abiertos*:
   Un conjunto $A \subseteq X^\omega$ es abierto si y solo si es la union de cilindros basicos generados por secuencias finitas. Existe un conjunto de prefijos finitos $W \subseteq X^*$ tal que:
   $$A = \{ \alpha \in X^\omega \mid \exists k, \alpha_{0 \dots k-1} \in W \}$$
   El Jugador I gana si en algun momento finito la partida alcanza un prefijo en $W$.
2. *Definicion de Posiciones Cuasi-Ganadoras*:
   Decimos que una posicion finita $u \in X^*$ es ganadora para el Jugador I en $k$ pasos si:
   - Para $k = 0$: $u \in W$.
   - Para $k+1$: si es turno del Jugador I, existe $x$ tal que $ux$ es ganadora en $k$ pasos. Si es turno del Jugador II, para todo $y$, $uy$ es ganadora en $k$ pasos.
   Sea $W^* = \bigcup_{k \ge 0} W_k$ el conjunto de todas las posiciones ganadoras finitas.
3. *Dicotomia*:
   - Caso 1: La posicion inicial vacia $\epsilon \in W^*$. Entonces existe un entero $k$ tal que el Jugador I puede forzar alcanzar $W$ en a lo sumo $k$ turnos. El Jugador I posee una estrategia ganadora.
   - Caso 2: $\epsilon \notin W^*$. Entonces, en cada turno donde juegue el Jugador II, por definicion de $W^*$, el Jugador II siempre puede elegir una jugada $y$ tal que $uy \notin W^*$. Como $W \subseteq W^*$, la partida nunca ingresara a $W$. Por lo tanto, la partida infinita resultante $\alpha$ satisface $\alpha \notin A$, lo que significa que el Jugador II gana.
   Uno y solo uno de los dos casos se cumple, demostrando la determinacion estricta para juegos abiertos $\mathbf{\Sigma}_1^0$.
Q.E.D.

---

## Nivel 4: Sintesis Reactiva y Separacion de Jerarquias Modales

### Ejercicio 12: Sintesis de Controladores Reactivos para el Guardarropa
**Enunciado**:
Modele el sistema del guardarropa como una planta con conjunto de estados $S$, entradas del entorno $I$ (clima previsto, invitaciones sociales inesperadas) y acciones de control $O$ (lavar prendas, reservar outfits, ventilar).
Formule la sintesis de una politica reactiva que satisfaga la formula de LTL:
$$\phi = \mathbf{G}(\text{Lluvia} \to \mathbf{X} \text{PilotoImpermeable}) \land \mathbf{G}\mathbf{F} \text{RopaLimpia}$$
como la solucion de un juego de paridad de dos jugadores sobre el producto de automatas.

**Solucion Detallada**:
1. *Conversion de LTL a Automata Determinista de Paridad (DPW)*:
   La formula LTL $\phi$ se traduce mediante la construccion de Piterman-Safra a un automata determinista de paridad de palabras $\mathcal{A}_\phi = (Q_\phi, 2^{I \cup O}, q_0, \delta_\phi, \Omega_\phi)$ con prioridades en $\{0, 1, 2\}$.
2. *Construccion del Grafo de Juego de Paridad (Planta $\times$ Especificacion)*:
   Definimos el grafo de juego $\mathcal{G} = (V_0, V_1, E, \Omega)$:
   - Vertices del Entorno $V_1 = S \times Q_\phi$: el entorno elige el evento climatico $i \in I$.
   - Vertices del Controlador $V_0 = S \times Q_\phi \times I$: el controlador observa $i$ y elige la accion de ropa $o \in O$.
   - Transiciones:
     - Desde $(s, q) \in V_1$: aristas hacia $(s, q, i)$ para cada $i \in I$.
     - Desde $(s, q, i) \in V_0$: aristas hacia $(s', q') \in V_1$, donde $s' = \text{TransicionPlanta}(s, i, o)$ y $q' = \delta_\phi(q, i \cup o)$.
   - Funcion de prioridad: $\Omega(s, q) = \Omega_\phi(q)$.
3. *Sintesis del Controlador*:
   Resolvemos el juego de paridad con el algoritmo de Calude et al.
   Si el estado inicial $(s_0, q_0) \in W_0$, la estrategia posicional $\sigma_0(s, q, i) = o$ es exactamente la funcion de transicion de un controlador reactivo de estados finitos que garantiza la realizacion de $\phi$ ante cualquier secuencia de climas posibles.
Q.E.D.

---

### Ejercicio 13: Teorema de Bradfield sobre la Separacion de la Jerarquia del Calculo $\mu$
**Enunciado**:
El Teorema de Bradfield (1996) demostro que la jerarquia de alternancia de puntos fijos del calculo $\mu$ modal es **estrictamente infinita**: para cada $n \ge 1$, existen propiedades temporales expresables con $n$ alternancias de $\mu$ y $\nu$ que no pueden ser expresadas con $n-1$ alternancias.
Explique la conexion entre este teorema y el numero de prioridades $d$ en los juegos de paridad.

**Solucion Detallada**:
1. *Definicion de Alternancia de Puntos Fijos*:
   La profundidad de alternancia de una formula del $\mu$-calculo mide el anidamiento de puntos fijos minimos $\mu$ dentro de puntos fijos maximos $\nu$ donde las variables estan mutuamente vinculadas por dependencias semanticas.
2. *Correspondencia con Juegos de Paridad*:
   Emerson y Jutla demostraron que una formula con profundidad de alternancia $k$ se traduce directamente a un juego de paridad con exactamente $k$ prioridades:
   $$\text{Prioridades } \{0, 1, \dots, k-1\}$$
3. *Consecuencia del Teorema de Bradfield*:
   Bradfield construyo grafos de paridad sinteticos basados en arboles de alternancia de modales tales que cualquier automata de paridad que los reconozca requiere obligatoriamente al menos $k$ prioridades distintas.
   Esto demuestra que no existe ningun "truco logico universal" que permita colapsar todos los juegos de paridad a 2 o 3 prioridades (como si ocurre en LTL donde los operadores $\mathbf{G}$ y $\mathbf{F}$ colapsan en automatas de Rabin simples). La cota de tiempo cuasi-polinomial $n^{\mathcal{O}(\log d)}$ depende intrinsecamente de este parametro $d$ no colapsable.
Q.E.D.

---

## Nivel 5: Frontera 2026/2027: Paridad con Costos Energeticos y Arboles Universales

### Ejercicio 14: Verificacion de Equidad Fuerte (Streett Fairness) en Guardarropas Multi-Agente
**Enunciado**:
En un guardarropa compartido por multiples personas, la condicion de equidad de Streett impone $k$ restricciones de la forma:
$$\bigwedge_{j=1}^k (\mathbf{G}\mathbf{F} \text{Solicita}_j \implies \mathbf{G}\mathbf{F} \text{ObtienePrenda}_j)$$
Demuestre que este juego de Streett con $k$ pares de equidad puede resolverse en tiempo $n^{\mathcal{O}(k)}$ mediante transformacion a un juego de paridad con $2k+1$ prioridades.

**Solucion Detallada**:
1. *Condicion de Aceptacion de Streett*:
   Una partida es ganadora para el usuario si para cada par $(E_j, F_j)$, si el conjunto de estados de solicitud $E_j$ se visita infinitamente a menudo, entonces el conjunto de estados de concesion $F_j$ tambien debe visitarse infinitamente a menudo.
2. *Estructura del Indexador de Ultima Visita (LVI)*:
   Para convertir la condicion de Streett a paridad sin perder la memoria cero, se agrega un componente de memoria finita de permutaciones: el **Latest Appearance Record (LAR)** de tamano $k!$.
   Sin embargo, Chatterjee y Doyen demostraron que evaluando directamente la estructura del juego, basta rastrear que par de Streett ha sido satisfecho mas recientemente, asignando prioridades intercaladas:
   - Prioridad $2j$: cuando se visita $F_j$.
   - Prioridad $2j-1$: cuando se visita $E_j$ sin visitar $F_j$.
3. *Resolucion Cuasi-Polinomial*:
   El juego de paridad resultante tiene tamano de estados $|V| \cdot 2^k$ y $d = 2k+1$ prioridades.
   Aplicando el algoritmo de Calude et al., el tiempo total de resolucion es:
   $$\text{Tiempo} = \mathcal{O}\left( (|V| \cdot 2^k)^{\mathcal{O}(\log(2k))} \right) = n^{\mathcal{O}(k)}$$
   garantizando que ningun miembro del hogar sufra inanicion de indumentaria.
Q.E.D.

---

### Ejercicio 15: Juegos de Paridad con Restricciones de Energia (Energy Parity Games)
**Enunciado**:
Considere un juego de paridad donde cada arista $e = (u, v)$ posee ademas un peso entero $w(e) \in \{-W, \dots, W\}$ que representa el gasto o recarga de energia de la bateria de una maquina lavadora automatica.
El Jugador 0 debe satisfacer la condicion de paridad y simultaneamente garantizar que el nivel de energia acumulado permanezca siempre no-negativo:
$$\forall k \ge 0, \quad E_0 + \sum_{i=0}^{k-1} w(v_i, v_{i+1}) \ge 0$$
Demuestre que este problema es decidible y reside en la clase $\text{NP} \cap \text{co-NP}$.

**Solucion Detallada**:
1. *Acotacion de la Capacidad de Energia*:
   Chatterjee y Doyen (2012) demostraron que si existe una estrategia ganadora que mantiene la energia no-negativa, entonces existe una estrategia ganadora que nunca necesita almacenar mas de $n \cdot W$ unidades de energia en ningun momento (cualquier energia por encima de este umbral puede ser disipada sin afectar la alcanzabilidad).
2. *Grafo de Estados Aumentado*:
   Construimos el grafo producto $\mathcal{G}_{\text{energia}} = V \times \{0, 1, \dots, n W\}$.
   En este grafo aumentado, el tamano de vertices es:
   $$|V_{\text{energia}}| = n^2 \cdot W$$
   Las transiciones reflejan el cambio de energia: de $(u, E)$ a $(v, E + w(u, v))$. Si $E + w(u, v) < 0$, la transicion conduce a un sumidero perdedor inmediato para el Jugador 0.
3. *Complejidad $\text{NP} \cap \text{co-NP}$*:
   Sobre el grafo aumentado, el problema es un juego de paridad estandar.
   Un certificado no determinista para el Jugador 0 consiste en exhibir la estrategia posicional $\sigma_0 : V \times \{0, \dots, nW\} \to V$ y la funcion de rango de atractor. Verificar que una estrategia posicional es ganadora insume tiempo polinomial calculando componentes fuertemente conexas y verificando ciclos elementales.
   Analogamente para el Jugador 1, su certificado de victoria (estrategia para forzar vaciado de energia o paridad impar) es verificable en tiempo polinomial.
   Por lo tanto, el problema pertenece a $\text{NP} \cap \text{co-NP}$.
Q.E.D.

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: El Teorema de Incompletitud de Martin y la Barrera de la Teoria de Conjuntos
**Enunciado**:
Harvey Friedman (1971) y Donald Martin demostraron un fenomeno epistemologico asombroso en los fundamentos de la matematica:
**La determinacion de todos los juegos de Borel en el espacio de Baire no puede ser demostrada dentro de la Teoria de Conjuntos de Zermelo ($Z$), requiriendo obligatoriamente el Axioma de Reemplazo de Zermelo-Fraenkel ($\text{ZF}$) iterado sobre una cantidad infinita de cardinales transfinitos**.
1. Explique por que la demostracion inductiva de Martin sobre los niveles de la jerarquia de Borel $\mathbf{\Sigma}_\alpha^0$ requiere construir sucesivos juegos auxiliares en arboles de cubrimiento de tamano cardinal estrictamente creciente $\aleph_0 < \aleph_1 < \dots < \aleph_\alpha$.
2. Demuestre formalmente que para un juego en el nivel de Borel $\alpha < \omega_1$, la existencia de la estrategia ganadora requiere la existencia de al menos $\alpha$ iteraciones del conjunto potencia $\mathcal{P}(\mathcal{P}(\dots \mathcal{P}(\mathbb{N})))$, constituyendo una barrera estructural de computabilidad y teoria de modelos absoluta.

**Solucion Detallada**:
1. *Mecanica del Metodo de Desenrollado de Martin (Unraveling)*:
   Para demostrar que un juego con conjunto ganador $A \in \mathbf{\Sigma}_\alpha^0$ esta determinado, Martin demostro que el juego original $G(A)$ puede ser proyectado sobre un juego auxiliar $G^*$ definido en un espacio de estados mas amplio donde el conjunto objetivo es **abierto** ($\mathbf{\Sigma}_1^0$).
   - Como vimos en el Ejercicio 11, los juegos abiertos estan determinados constructivamente en tiempo finito.
   - La proyeccion desde el juego auxiliar abierto al juego de Borel de nivel $\alpha$ requiere un sistema de cuasi-estrategias homogeneas.
   - En cada escalon inductivo de la jerarquia de Borel $\alpha \to \alpha + 1$, el tamano del espacio de jugadas del juego auxiliar requiere tomar el conjunto potencia del nivel anterior:
     $$|X_{\alpha+1}| = 2^{|X_\alpha|}$$
2. *La Demostracion de Independencia de Friedman (1971)*:
   Harvey Friedman demostro que cualquier teoria formal que demuestre que todo juego en el nivel $\mathbf{\Sigma}_5^0$ esta determinado debe ser capaz de demostrar la consistencia de la teoria de Zermelo con cuatro conjuntos potencias iterados sobre $\omega$.
   Para el limite numerable $\alpha \to \omega_1$:
   - La demostracion de determinacion de todo el algebra de Borel $\mathbf{\Delta}_1^1 = \bigcup_{\alpha < \omega_1} \mathbf{\Sigma}_\alpha^0$ requiere que la coleccion $\{ \mathcal{P}^\alpha(\mathbb{N}) \}_{\alpha < \omega_1}$ exista como un conjunto legitimo en el universo de von Neumann.
   - Esto exige el **Esquema Axiomatico de Reemplazo** de Fraenkel para iterar la operacion potencia a lo largo de todos los ordinales numerables.
3. *Implicancia Estructural*:
   Este resultado es uno de los poquisimos ejemplos en toda la matematica donde un enunciado puramente analitico sobre conjuntos de sucesiones de enteros $\mathbb{N}^\omega$ no puede ser resuelto sin apelar a la infinitud de los cardinales transfinitos superiores de ZFC. Demuestra que la frontera de la resolucion de juegos infinitos toca directamente los cimientos metamatematicos de la teoria axiomatica de conjuntos.
Q.E.D.

---

### Ejercicio 17: La Gran Conjetura de Paridad y la Barrera de los Arboles Universales
**Enunciado**:
El problema de determinar si los **Juegos de Paridad residen en la clase $\text{P}$** (tiempo polinomial determinista $\mathcal{O}(n^c)$) es uno de los mayores problemas abiertos de la ciencia de la computacion teorica contemporanea.
En 2019, Czerwinski, Daviaud, Fijalkow, Jurdzinski, Lazic y Parys (SODA 2019) publicaron un resultado de imposibilidad fundamental conocido como la **Barrera de los Arboles Universales**:
Demostraron que cualquier algoritmo de juego de paridad que opere mediante la construccion o separacion de un arbol universal ordenado $(n, h)$-universal requiere un arbol con al menos:
$$n^{\Omega(\log h)} = n^{\Omega(\log d)} \text{ hojas}$$
1. Demuestre que las tres familias principales de algoritmos conocidos (Algoritmo de Progresion de Jurdzinski, Algoritmo Cuasi-Polinomial de Calude et al., y Algoritmo de Separacion Cuasi-Lineal de Jurdzinski-Lazic) son instancias de levantamiento sobre arboles universales.
2. Concluya que **ningun algoritmo basado en arboles universales puede jamas alcanzar tiempo polinomial**, estableciendo la frontera exacta donde debe buscarse una eventual demostracion de que $\text{Parity Games} \in \text{P}$.

**Solucion Detallada**:
1. *Definicion de Arbol Universal Ordenado*:
   Un arbol ordenado $T$ con hojas etiquetadas por enteros es $(n, h)$-universal si para todo arbol ordenado $T'$ de altura $h$ con a lo sumo $n$ hojas, existe una inmersion que preserva el orden de ancestros y el orden lexicografico de hermanos desde $T'$ en $T$.
2. *Unificacion de los Algoritmos Existentes*:
   Czerwinski et al. demostraron que:
   - El espacio de testigos de Calude et al. (palabras binarias de longitud $\log d$) es exactamente un arbol universal balanceado.
   - La medida de progreso de Jurdzinski (vectores de conteo lexicografico) es una inmersion de caminos en un arbol universal de altura $d$.
   - Los algoritmos de descomposicion de Zielonka realizan un recorrido en profundidad implícito de la misma estructura combinatoria.
   En todas estas tecnicas, el algoritmo mantiene un estado que corresponde a un nodo de un arbol $(n, d)$-universal. Si el juego es ganado por el Jugador 0, existe un embedding formal del arbol de estrategias en el arbol universal.
3. *Cota Inferior Incondicional*:
   El teorema central de Czerwinski et al. prueba que el tamano minimo de cualquier arbol $(n, h)$-universal satisface:
   $$\text{Size}(T) \ge \binom{\lfloor \log_2 n \rfloor + h}{h} \ge n^{\Omega(\log(h / \log n))}$$
   Para $h = \Theta(d)$ con $d = \Theta(n)$:
   $$\text{Size}(T) = n^{\Omega(\log d)}$$
4. *Conclusion Epistemologica*:
   Cualquier algoritmo que calcule estrategias ganadoras mediante medidas de progreso, perfiles de testigos o atractores basados en ordenaciones locales esta **intrínsecamente bloqueado** por la cota cuasi-polinomial $n^{\Omega(\log d)}$.
   Para demostrar que $\text{Parity Games} \in \text{P}$, la comunidad cientifica de 2026/2027 sabe que se debe romper radicalmente con este paradigma: se requeriran tecnicas globales no locales (como descomposiciones algebraicas de variedades de ideales o metodos de puntos interiores continuos) que operen sin sumergir la historia en un arbol universal ordenado.
Q.E.D.
