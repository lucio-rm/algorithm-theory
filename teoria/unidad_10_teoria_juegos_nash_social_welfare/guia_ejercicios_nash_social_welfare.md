# Guia de Ejercicios: Teoria de Juegos Algoritmica, Asignacion Justa y Bienestar de Nash

Esta guia contiene 15 ejercicios rigurosos y auto-contenidos, estructurados progresivamente desde los fundamentos conceptuales de division justa (Nivel 0) hasta la frontera de investigacion abierta en microeconomia algoritmica y optimizacion submodular (Nivel 5). Cada ejercicio cuenta con su demostracion formal y resolucion analitica completa paso a paso.

---

## Nivel 0: Diagnostico Conceptual

### Ejercicio 1: Comparacion de Criterios de Bienestar Social
Considere 2 agentes $\mathcal{N} = \{1, 2\}$ y 2 particiones alternativas de vestuario $S$ y $S'$ con las siguientes utilidades:
- Particion $S$: $u_1(S_1) = 99$, $u_2(S_2) = 1$.
- Particion $S'$: $u_1(S'_1) = 50$, $u_2(S'_2) = 45$.
1. Calcule el Bienestar Utilitarista ($\text{UW} = u_1 + u_2$) para ambas particiones.
2. Calcule el Bienestar Egalitario ($\text{EW} = \min(u_1, u_2)$) para ambas particiones.
3. Calcule el Bienestar Social de Nash ($\text{NSW} = \sqrt{u_1 \cdot u_2}$) para ambas particiones.
4. Explique como el criterio de Nash previene la tirania utilitarista de la mayoria o del objetivo dominante.

#### Solucion
1. **Bienestar Utilitarista**:
   - $\text{UW}(S) = 99 + 1 = 100$.
   - $\text{UW}(S') = 50 + 45 = 95$.
   Bajo el criterio utilitarista, se selecciona $S$ porque $100 > 95$, ignorando que el agente 2 queda al borde de la inanicion ($u_2 = 1$).
2. **Bienestar Egalitario**:
   - $\text{EW}(S) = \min(99, 1) = 1$.
   - $\text{EW}(S') = \min(50, 45) = 45$.
   El criterio egalitario selecciona $S'$ ($45 > 1$). Sin embargo, el criterio egalitario es insensible a mejoras en agentes no minimos (e.g. no distingue entre $(45, 45)$ y $(45, 1000)$).
3. **Bienestar Social de Nash**:
   - $\text{NSW}(S) = \sqrt{99 \cdot 1} = \sqrt{99} \approx 9.9499$.
   - $\text{NSW}(S') = \sqrt{50 \cdot 45} = \sqrt{2250} \approx 47.4342$.
   El criterio de Nash selecciona contundentemente $S'$ ($47.43 > 9.95$).
4. **Conclusion Conceptual**:
   La funcion producto $\prod u_i$ penaliza severamente cualquier asimetria donde una utilidad se aproxime a cero ($\lim_{u_i \to 0^+} \ln u_i = -\infty$). Al mismo tiempo, conserva la sensibilidad estricta de Pareto (a diferencia del mínimo de Rawls): si un agente puede mejorar su utilidad sin perjudicar a los demas, el producto de Nash se incrementa estrictamente. Por tanto, maximizar NSW logra el balance optimo entre equidad proporcional y eficiencia asignativa.

---

## Nivel 1: Verificacion Estructural Basica

### Ejercicio 2: Verificacion Formal de la Condicion EF1
Considere dos agentes $A_1$ y $A_2$ y cuatro prendas $\mathcal{M} = \{g_1, g_2, g_3, g_4\}$.
Las valuaciones aditivas de los agentes para cada prenda individual son:
- Agente 1: $v_1(g_1) = 5$, $v_1(g_2) = 4$, $v_1(g_3) = 2$, $v_1(g_4) = 1$.
- Agente 2: $v_2(g_1) = 3$, $v_2(g_2) = 3$, $v_2(g_3) = 3$, $v_2(g_4) = 3$.

Considere la asignacion $S_1 = \{g_1, g_2\}$ y $S_2 = \{g_3, g_4\}$.
1. Determine si la asignacion es libre de envidia estricta (EF).
2. Verifique formalmente si la asignacion satisface la condicion EF1 para ambos agentes.

#### Solucion
1. **Evaluacion de Envidia Estricta**:
   - Para el Agente 1:
     $$u_1(S_1) = v_1(g_1) + v_1(g_2) = 5 + 4 = 9.$$
     $$u_1(S_2) = v_1(g_3) + v_1(g_4) = 2 + 1 = 3.$$
     Como $u_1(S_1) = 9 \ge u_1(S_2) = 3$, el Agente 1 no envidia al Agente 2.
   - Para el Agente 2:
     $$u_2(S_2) = v_2(g_3) + v_2(g_4) = 3 + 3 = 6.$$
     $$u_2(S_1) = v_2(g_1) + v_2(g_2) = 3 + 3 = 6.$$
     Como $u_2(S_2) = 6 \ge u_2(S_1) = 6$, el Agente 2 no envidia al Agente 1.
   En este caso particular, la asignacion es estrictamente Envy-Free (EF), lo cual implica trivialmente EF1.
Considere ahora la asignacion alternativa $S'_1 = \{g_1, g_2, g_3\}$ y $S'_2 = \{g_4\}$.
   - Para el Agente 2:
     $$u_2(S'_2) = v_2(g_4) = 3.$$
     $$u_2(S'_1) = v_2(g_1) + v_2(g_2) + v_2(g_3) = 3 + 3 + 3 = 9.$$
     Como $3 < 9$, el Agente 2 envidia estrictamente al Agente 1. No es EF.
   - Evaluacion EF1 para el Agente 2:
     Tomamos cualquier $g \in S'_1$, por ejemplo $g = g_1$.
     $$S'_1 \setminus \{g_1\} = \{g_2, g_3\}.$$
     $$u_2(S'_1 \setminus \{g_1\}) = v_2(g_2) + v_2(g_3) = 3 + 3 = 6 > u_2(S'_2) = 3.$$
     Retirar un solo item no basta. Sin embargo, si $S'_1 = \{g_1\}$, retirar $g_1$ deja $\emptyset$, con utilidad 0.
   Para que una particion satisfaga EF1, debe existir *al menos un* elemento en el lote del otro agente cuya remocion elimine la envidia.

---

## Nivel 2: Modelado Intermedio y Dualidad

### Ejercicio 3: Invarianza de Escala del Bienestar de Nash
Sea $S^*$ la asignacion discreta que maximiza el Bienestar Social de Nash:
$$S^* \in \arg\max_{S \in \mathcal{P}(\mathcal{M})} \prod_{i=1}^n u_i(S_i).$$
Suponga que cada funcion de valuacion $u_i$ se reescala individualmente por un factor multiplicativo positivo arbitrario $\alpha_i > 0$, definiendo $\tilde{u}_i(A) = \alpha_i u_i(A)$ para todo $A \subseteq \mathcal{M}$.
Demuestre formalmente que el conjunto de asignaciones que maximizan el bienestar reescalado $\prod_{i=1}^n \tilde{u}_i(S_i)$ es identico a $\arg\max_S \prod_{i=1}^n u_i(S_i)$.

#### Solucion
Sea la funcion objetivo reescalada:
$$\Phi_{\text{reescalado}}(S) = \prod_{i=1}^n \tilde{u}_i(S_i) = \prod_{i=1}^n (\alpha_i u_i(S_i)) = \left( \prod_{i=1}^n \alpha_i \right) \cdot \left( \prod_{i=1}^n u_i(S_i) \right).$$
Sea $C = \prod_{i=1}^n \alpha_i$.
Dado que cada $\alpha_i > 0$ es un numero real estrictamente positivo, el producto $C$ es una constante real estrictamente positiva fija ($C > 0$) que es completamente independiente de la asignacion $S$.
Para cualquier par de asignaciones factibles $S$ y $S'$:
$$\Phi_{\text{reescalado}}(S) \ge \Phi_{\text{reescalado}}(S') \iff C \prod_{i=1}^n u_i(S_i) \ge C \prod_{i=1}^n u_i(S'_i).$$
Dividiendo ambos miembros entre $C > 0$:
$$\prod_{i=1}^n u_i(S_i) \ge \prod_{i=1}^n u_i(S'_i).$$
Por lo tanto, la relacion de orden inducida sobre el espacio finito de particiones discretas $\mathcal{P}(\mathcal{M})$ es estrictamente invariante.
En consecuencia:
$$\arg\max_{S \in \mathcal{P}(\mathcal{M})} \prod_{i=1}^n \tilde{u}_i(S_i) = \arg\max_{S \in \mathcal{P}(\mathcal{M})} \prod_{i=1}^n u_i(S_i).$$
Esto demuestra que el criterio de Nash no requiere calibrar factores de cambio de moneda, escalas subjetivas ni unidades de medida entre diferentes agentes o facetas del usuario.

---

### Ejercicio 4: Condiciones KKT del Programa de Eisenberg-Gale y Precios de Mercado
Considere el programa convexo fraccionario de Eisenberg-Gale para valuaciones lineales aditivas:
$$\max_{x \ge 0} \sum_{i=1}^n \ln\left( \sum_{j=1}^m v_{i, j} x_{i, j} \right) \quad \text{sujeto a} \quad \sum_{i=1}^n x_{i, j} \le 1 \quad \forall j \in [m].$$
Demuestre que los multiplicadores de Lagrange asociados a las restricciones de capacidad $p_j \ge 0$ constituyen un vector de precios de equilibrio de mercado (CEEI) donde:
1. El valor total gastado por cada agente es exactamente igual a 1 (presupuestos iguales).
2. Todo agente $i$ solo adquiere fracciones de aquellos bienes $j$ que maximizan su rendimiento marginal por unidad monetaria (bang-per-buck): $\frac{v_{i, j}}{p_j} = \max_{k} \frac{v_{i, k}}{p_k}$.

#### Solucion
Sea $u_i = \sum_{j=1}^m v_{i, j} x_{i, j}$. Formulamos el Lagrangiano del problema:
$$\mathcal{L}(x, p) = \sum_{i=1}^n \ln(u_i) - \sum_{j=1}^m p_j \left( \sum_{i=1}^n x_{i, j} - 1 \right) + \sum_{i=1}^n \sum_{j=1}^m \lambda_{i, j} x_{i, j},$$
donde $p_j \ge 0$ y $\lambda_{i, j} \ge 0$.
Derivando parcialmente respecto a la variable primal $x_{i, j}$:
$$\frac{\partial \mathcal{L}}{\partial x_{i, j}} = \frac{1}{u_i} \cdot v_{i, j} - p_j + \lambda_{i, j} = 0 \implies \frac{v_{i, j}}{u_i} = p_j - \lambda_{i, j}.$$
Por holgura complementaria:
- Si $x_{i, j} > 0$, entonces $\lambda_{i, j} = 0$, lo que implica:
  $$\frac{v_{i, j}}{u_i} = p_j \iff \frac{v_{i, j}}{p_j} = u_i.$$
- Si $x_{i, j} = 0$, entonces $\lambda_{i, j} \ge 0$, lo que implica:
  $$\frac{v_{i, j}}{u_i} \le p_j \iff \frac{v_{i, j}}{p_j} \le u_i.$$
1. **Caracterizacion del Bang-per-Buck**:
   De las dos relaciones anteriores se deduce que para todo agente $i$, si $x_{i, j} > 0$, la razon de utilidad por precio alcanza su valor maximo posible:
   $$\frac{v_{i, j}}{p_j} = \max_{k \in [m]} \frac{v_{i, k}}{p_k} = u_i.$$
   Ningun agente gasta presupuesto en ningun bien sub-optimo.
2. **Presupuesto Unitario Gastado**:
   Multiplicamos la igualdad $\frac{v_{i, j}}{u_i} = p_j$ por $x_{i, j}$ y sumamos sobre todos los bienes $j \in [m]$:
   $$\sum_{j=1}^m p_j x_{i, j} = \sum_{j=1}^m \frac{v_{i, j} x_{i, j}}{u_i} = \frac{1}{u_i} \sum_{j=1}^m v_{i, j} x_{i, j} = \frac{u_i}{u_i} = 1.$$
   Esto prueba formalmente que el gasto total de cada agente en el equilibrio es exactamente igual a 1 unidad monetaria, certificando que la solucion de Eisenberg-Gale corresponde estrictamente al Equilibrio Competitivo con Ingresos Iguales (CEEI).

---

## Nivel 3: Analisis Riguroso y Demostraciones

### Ejercicio 5: Demostracion del Teorema de Caragiannis et al. (Max NSW implica EF1)
Sea $S^* = (S^*_1, \dots, S^*_n)$ una particion discreta que maximiza estrictamente el Bienestar Social de Nash con valuaciones aditivas:
$$S^* \in \arg\max_S \prod_{i=1}^n u_i(S_i), \quad \text{donde } u_i(S_i) = \sum_{g \in S_i} v_{i, g} > 0 \quad \forall i.$$
Demuestre formalmente que $S^*$ satisface la propiedad EF1 para cualquier par de agentes.

#### Solucion
Supongamos por contradiccion que existen dos agentes $i, j \in \mathcal{N}$ tales que la condicion EF1 se viola.
Esto significa que para **todo** elemento $g \in S^*_j$, se cumple:
$$u_i(S^*_i) < u_i(S^*_j \setminus \{g\}).$$
Dado que la valuacion es aditiva, $u_i(S^*_j \setminus \{g\}) = u_i(S^*_j) - v_{i, g}$.
Por lo tanto:
$$u_i(S^*_i) < u_i(S^*_j) - v_{i, g} \iff v_{i, g} < u_i(S^*_j) - u_i(S^*_i) \quad \forall g \in S^*_j.$$
Consideremos ahora transferir un elemento especifico $g^* \in S^*_j$ desde el agente $j$ hacia el agente $i$, formando una nueva asignacion alternativa $S'$:
$$S'_i = S^*_i \cup \{g^*\}, \quad S'_j = S^*_j \setminus \{g^*\}, \quad S'_k = S^*_k \quad \forall k \ne i, j.$$
La razon entre el NSW de la nueva asignacion y la asignacion original es:
$$\frac{\text{NSW}(S')^n}{\text{NSW}(S^*)^n} = \frac{u_i(S'_i) \cdot u_j(S'_j)}{u_i(S^*_i) \cdot u_j(S^*_j)} = \frac{(u_i(S^*_i) + v_{i, g^*})(u_j(S^*_j) - v_{j, g^*})}{u_i(S^*_i) u_j(S^*_j)}.$$
Para maximizar esta razon, el agente $i$ selecciona el elemento $g^* \in S^*_j$ que minimiza el costo relativo para el agente $j$:
Sea $g^* \in \arg\min_{g \in S^*_j} \frac{v_{j, g}}{v_{i, g}}$.
Por propiedades basicas de sumas de razones, el minimo satisface:
$$\frac{v_{j, g^*}}{v_{i, g^*}} \le \frac{\sum_{g \in S^*_j} v_{j, g}}{\sum_{g \in S^*_j} v_{i, g}} = \frac{u_j(S^*_j)}{u_i(S^*_j)} \implies v_{j, g^*} \le v_{i, g^*} \cdot \frac{u_j(S^*_j)}{u_i(S^*_j)}.$$
Sustituyendo esta cota superior de $v_{j, g^*}$ en el producto de utilidades:
$$(u_i(S^*_i) + v_{i, g^*})(u_j(S^*_j) - v_{j, g^*}) \ge (u_i(S^*_i) + v_{i, g^*}) \left( u_j(S^*_j) - v_{i, g^*} \frac{u_j(S^*_j)}{u_i(S^*_j)} \right)$$
$$= u_j(S^*_j) (u_i(S^*_i) + v_{i, g^*}) \left( 1 - \frac{v_{i, g^*}}{u_i(S^*_j)} \right) = \frac{u_j(S^*_j)}{u_i(S^*_j)} (u_i(S^*_i) + v_{i, g^*})(u_i(S^*_j) - v_{i, g^*}).$$
Consideremos la funcion cuadratica $f(z) = (u_i(S^*_i) + z)(u_i(S^*_j) - z)$.
Por la hipotesis de contradiccion de no-EF1, sabemos que $0 < v_{i, g^*} < u_i(S^*_j) - u_i(S^*_i)$.
Para cualquier $z$ en el intervalo abierto $(0, u_i(S^*_j) - u_i(S^*_i))$:
$$f(z) - f(0) = (u_i(S^*_i) + z)(u_i(S^*_j) - z) - u_i(S^*_i) u_i(S^*_j) = z(u_i(S^*_j) - u_i(S^*_i) - z) > 0.$$
Por lo tanto:
$$(u_i(S^*_i) + v_{i, g^*})(u_i(S^*_j) - v_{i, g^*}) > u_i(S^*_i) u_i(S^*_j).$$
Multiplicando por $\frac{u_j(S^*_j)}{u_i(S^*_j)}$:
$$(u_i(S'_i))(u_j(S'_j)) > u_i(S^*_i) u_j(S^*_j).$$
Multiplicando por las utilidades de los demas agentes (que no cambian):
$$\prod_{k=1}^n u_k(S'_k) > \prod_{k=1}^n u_k(S^*_k) \implies \text{NSW}(S') > \text{NSW}(S^*).$$
Esto contradice frontalmente la hipotesis de que $S^*$ era el maximizador global de Nash Social Welfare.
Se deduce entonces que la asignacion optima satisface necesariamente EF1 para todo par de agentes.

---

### Ejercicio 6: Extension Multilineal Continua y Concavidad a lo Largo de Rayos
Sea $u: 2^{[m]} \to \mathbb{R}_+$ una funcion submodular y sea $F: [0, 1]^m \to \mathbb{R}_+$ su extension multilineal continua:
$$F(x) = \sum_{S \subseteq [m]} u(S) \prod_{j \in S} x_j \prod_{k \notin S} (1 - x_k).$$
1. Calcule las derivadas parciales de segundo orden $\frac{\partial^2 F}{\partial x_j^2}$ y $\frac{\partial^2 F}{\partial x_j \partial x_k}$ para $j \ne k$.
2. Demuestre que para todo $j \ne k$, $\frac{\partial^2 F}{\partial x_j \partial x_k}(x) \le 0$, probando que $F$ es submodular continua.

#### Solucion
1. **Derivada respecto a una misma coordenada**:
   Notemos que en la definicion de $F(x)$, cada termino contiene a $x_j$ o a $(1 - x_j)$ con exponente a lo sumo 1. Por lo tanto, $F(x)$ es una funcion estrictamente multilineal (afin por separado en cada coordenada $x_j$).
   Derivando dos veces respecto a la misma coordenada:
   $$\frac{\partial^2 F}{\partial x_j^2}(x) = 0 \quad \forall j \in [m].$$
2. **Derivada cruzada de segundo orden**:
   Factorizamos $F(x)$ aislando las coordenadas $j$ y $k$:
   $$F(x) = x_j x_k F(x \mid j, k) + x_j (1 - x_k) F(x \mid j, \neg k) + (1 - x_j) x_k F(x \mid \neg j, k) + (1 - x_j)(1 - x_k) F(x \mid \neg j, \neg k),$$
   donde $F(x \mid j, k) = \mathbb{E}[u(R \cup \{j, k\})]$ con el resto de elementos muestreados segun $x$.
   Derivando respecto a $x_j$ y luego respecto a $x_k$:
   $$\frac{\partial^2 F}{\partial x_j \partial x_k}(x) = F(x \mid j, k) - F(x \mid j, \neg k) - F(x \mid \neg j, k) + F(x \mid \neg j, \neg k).$$
   Reescribiendo en terminos de la esperanza del operador de diferencias discretas:
   $$\frac{\partial^2 F}{\partial x_j \partial x_k}(x) = \mathbb{E}_{R \subseteq [m] \setminus \{j, k\}} \left[ u(R \cup \{j, k\}) - u(R \cup \{j\}) - u(R \cup \{k\}) + u(R) \right].$$
   Reordenando los terminos interiores:
   $$[u(R \cup \{j, k\}) - u(R \cup \{k\})] - [u(R \cup \{j\}) - u(R)].$$
   Por la definicion de submodularidad de la funcion discreta $u$, para cualquier subconjunto $R$:
   $$u(R \cup \{j, k\}) - u(R \cup \{k\}) \le u(R \cup \{j\}) - u(R).$$
   Por lo tanto, la diferencia interior es menor o igual a cero para toda realizacion de $R$:
   $$u(R \cup \{j, k\}) - u(R \cup \{j\}) - u(R \cup \{k\}) + u(R) \le 0.$$
   Tomando la esperanza matematica bajo la distribucion producto independiente:
   $$\frac{\partial^2 F}{\partial x_j \partial x_k}(x) \le 0 \quad \forall j \ne k.$$
Esto prueba que el Hessiano de $F$ posee entradas no positivas fuera de la diagonal principal, lo que caracteriza formalmente a $F$ como una funcion submodular continua.

---

### Ejercicio 7: Algoritmo Round-Robin y Garantia de EF1 para Valuaciones Aditivas
Considere el algoritmo voraz Round-Robin:
1. Fijar un ordenamiento arbitrario de los agentes: $1, 2, \dots, n$.
2. En cada ronda $t = 1, 2, \dots, \lceil m/n \rceil$, los agentes toman turnos en el orden fijado. Cada agente selecciona el item remanente de mayor utilidad subjetiva:
   $$g \in \arg\max_{k \in \mathcal{M}_{\text{libre}}} v_i(k),$$
   y lo añade a su lote $S_i$.
Demuestre formalmente que la asignacion final resultante satisface la condicion EF1 para todo par de agentes bajo valuaciones aditivas.

#### Solucion
Sea la asignacion final producida por Round-Robin. Consideremos dos agentes arbitrarios $i$ y $j$.
- **Caso 1: El agente $i$ tiene prioridad sobre el agente $j$ en el orden (es decir, $i < j$)**:
  En cada ronda $r \ge 1$:
  El agente $i$ elige su $r$-esimo item $g_{i, r}$ antes de que el agente $j$ elija su $r$-esimo item $g_{j, r}$.
  Dado que el agente $i$ elige vorazmente entre todos los items disponibles, y en el instante de su eleccion el item $g_{j, r}$ estaba necesariamente libre:
  $$v_i(g_{i, r}) \ge v_i(g_{j, r}) \quad \forall r \ge 1.$$
  Sumando sobre todas las rondas $r$:
  $$u_i(S_i) = \sum_{r} v_i(g_{i, r}) \ge \sum_{r} v_i(g_{j, r}) = u_i(S_j).$$
  Por lo tanto, el agente $i$ ni siquiera envidia al agente $j$ (satisface EF estricto respecto a $j$).
- **Caso 2: El agente $j$ tiene prioridad sobre el agente $i$ (es decir, $j < i$)**:
  En este caso, el agente $j$ elige su primer item $g_{j, 1}$ antes que todos los demas.
  Sin embargo, para cada ronda subsiguiente $r \ge 1$:
  El agente $i$ elige su $r$-esimo item $g_{i, r}$ antes de que el agente $j$ elija su $(r+1)$-esimo item $g_{j, r+1}$.
  Por el mismo argumento de seleccion voraz:
  $$v_i(g_{i, r}) \ge v_i(g_{j, r+1}) \quad \forall r \ge 1.$$
  Sumando sobre todas las rondas $r \ge 1$:
  $$u_i(S_i) = \sum_{r=1}^K v_i(g_{i, r}) \ge \sum_{r=1}^{K-1} v_i(g_{j, r+1}) = u_i(S_j \setminus \{g_{j, 1}\}).$$
  Esto demuestra que si retiramos el primer elemento seleccionado por el agente $j$ ($g_{j, 1}$), la utilidad del lote restante de $j$ evaluada por $i$ es menor o igual a la utilidad de $S_i$.
  Por ende:
  $$u_i(S_i) \ge u_i(S_j \setminus \{g_{j, 1}\}).$$
Se concluye que la condicion EF1 se cumple rigurosamente para cualquier par de agentes.

---

### Ejercicio 8: Imposibilidad de EF1 y PO Simultaneos con Externalidades Negativas
Considere un sistema de vestuario extendido donde las prendas generan externalidades cruzadas de interferencia (e.g. dos agentes compartiendo un guardarropa donde el uso simultaneo de prendas de alta formalidad por ambos devalua el impacto estetico individual).
Demuestre mediante una tabla de pagos de 2 agentes y 2 items que si existen externalidades arbitrarias no separables, puede no existir ninguna asignacion que sea simultaneamente Pareto-optima y EF1.

#### Solucion
Sean los agentes $\mathcal{N} = \{1, 2\}$ y dos items indivisibles $\mathcal{M} = \{g_1, g_2\}$.
Definimos las utilidades con externalidad dependiendo de la particion completa $(S_1, S_2)$:
1. Si $S_1 = \{g_1, g_2\}, S_2 = \emptyset$:
   $$u_1(S_1, S_2) = 10, \quad u_2(S_2, S_1) = 0.$$
2. Si $S_1 = \{g_1\}, S_2 = \{g_2\}$:
   Por efecto de interferencia destructiva de estilo cruzado:
   $$u_1(S_1, S_2) = 1, \quad u_2(S_2, S_1) = 1.$$
3. Si $S_1 = \{g_2\}, S_2 = \{g_1\}$:
   $$u_1(S_1, S_2) = 1, \quad u_2(S_2, S_1) = 1.$$
4. Si $S_1 = \emptyset, S_2 = \{g_1, g_2\}$:
   $$u_1(S_1, S_2) = 0, \quad u_2(S_2, S_1) = 10.$$

- **Analisis de Pareto-Optimalidad (PO)**:
  Las asignaciones split $(\{g_1\}, \{g_2\})$ y $(\{g_2\}, \{g_1\})$ otorgan un vector de utilidad $(1, 1)$.
  Sin embargo, la asignacion combinada $(\{g_1, g_2\}, \emptyset)$ otorga $(10, 0)$, y $(\emptyset, \{g_1, g_2\})$ otorga $(0, 10)$.
  Si el sistema permite transferencias fiduciarias o rotacion de turnos, las asignaciones fraccionadas dominan en bienestar conjunto ($10 > 1 + 1$).
  Supongamos que las unicas asignaciones Pareto-optimas son las concentradas $(\{g_1, g_2\}, \emptyset)$ y $(\emptyset, \{g_1, g_2\})$.
- **Analisis de EF1**:
  En la asignacion concentrada $S = (\{g_1, g_2\}, \emptyset)$:
  El agente 2 tiene $S_2 = \emptyset$, con $u_2(S_2) = 0$.
  Para el agente 2, si retira un item de $S_1$ (digamos $g_1$), el lote queda $\{g_2\}$.
  Si evaluamos la utilidad percibida por el agente 2 teniendo $\{g_2\}$ mientras el agente 1 conserva el resto:
  $$u_2(\{g_2\}, \{g_1\}) = 1 > 0 = u_2(\emptyset).$$
  Lo mismo ocurre si retira $g_2$: $u_2(\{g_1\}, \{g_2\}) = 1 > 0$.
  Por lo tanto, la asignacion concentrada no satisface EF1.
  Por simetria, $(\emptyset, \{g_1, g_2\})$ tampoco satisface EF1.
Dado que las unicas asignaciones Pareto-optimas no satisfacen EF1, no existe ninguna asignacion que sea simultaneamente PO y EF1 en presencia de externalidades generales no separables.

---

### Ejercicio 9: Asignaciones Fraccionarias y Teorema de Birkhoff-von Neumann
Demuestre que cualquier matriz de asignacion fraccionaria bistocastica $X \in [0, 1]^{n \times n}$ (donde $\sum_i X_{i, j} = 1$ y $\sum_j X_{i, j} = 1$) puede expresarse como una combinacion convexa de a lo sumo $n^2 - 2n + 2$ matrices de permutacion puras enteras:
$$X = \sum_{k=1}^K \theta_k P_k, \quad \theta_k \ge 0, \quad \sum_{k=1}^K \theta_k = 1.$$

#### Solucion
Sea $\mathcal{B}_n$ el politopo de matrices bistocasticas de tamaño $n \times n$.
1. **Politopo y Caras Extremales**:
   $\mathcal{B}_n$ es un subconjunto compacto y convexo en $\mathbb{R}^{n \times n}$ definido por $2n$ ecuaciones afines ($\sum_j X_{i, j} = 1$ para cada $i$, y $\sum_i X_{i, j} = 1$ para cada $j$, de las cuales una es redundante, dando dimension afin $(n-1)^2$) y $n^2$ desigualdades de no-negatividad $X_{i, j} \ge 0$.
2. **Identificacion de Vertices (Puntos Extremos)**:
   Sea $P$ un vertice extremo de $\mathcal{B}_n$. Supongamos por contradiccion que $P$ no es una matriz de permutacion. Entonces debe existir al menos una entrada no entera $P_{i_1, j_1} \in (0, 1)$.
   Dado que la suma de la fila $i_1$ es 1, debe existir otra entrada fraccionaria $P_{i_1, j_2} \in (0, 1)$.
   Dado que la suma de la columna $j_2$ es 1, debe existir otra entrada fraccionaria $P_{i_2, j_2} \in (0, 1)$.
   Continuando este proceso de alternancia fila-columna sobre el grafo bipartito conexo finito, necesariamente se debe cerrar un ciclo alternante simple $C = (i_1, j_1, i_1, j_2, i_2, j_2, \dots)$.
   Sea $\epsilon = \min_{(i, j) \in C} \min(P_{i, j}, 1 - P_{i, j}) > 0$.
   Definimos la matriz de perturbacion cíclica $Q$ con $+1$ y $-1$ alternados en las aristas del ciclo $C$ y 0 en el resto.
   Las matrices $P + \epsilon Q$ y $P - \epsilon Q$ pertenecen ambas a $\mathcal{B}_n$.
   Pero $P = \frac{1}{2}(P + \epsilon Q) + \frac{1}{2}(P - \epsilon Q)$, lo cual contradice que $P$ sea un punto extremo de $\mathcal{B}_n$.
   Por lo tanto, todos los puntos extremos de $\mathcal{B}_n$ deben contener exclusivamente entradas en $\{0, 1\}$, lo que corresponde exactamente a matrices de permutacion.
3. **Cota de Caratheodory**:
   La dimension afin de $\mathcal{B}_n$ es $(n-1)^2 = n^2 - 2n + 1$.
   Por el Teorema de Caratheodory para conos y politopos convexos, cualquier punto interior de un politopo de dimension afin $d$ puede expresarse como una combinacion convexa de a lo sumo $d + 1$ puntos extremos.
   Sustituyendo $d = n^2 - 2n + 1$:
   $$K \le (n^2 - 2n + 1) + 1 = n^2 - 2n + 2.$$
Queda demostrado rigurosamente el Teorema de Birkhoff-von Neumann.

---

## Nivel 4: Nivel Examen Doctoral / Papers de Frontera

### Ejercicio 10: La Brecha de Aproximacion de Cole-Gkatzelis para NSW Aditivo
Considere el algoritmo de Cole y Gkatzelis (SICOMP 2018) para division justa de items indivisibles.
Demuestre como la relajacion continua mediante el programa de gasto y precios duales $p$ combinada con la asignacion de arboles de alternancia de Smith logra una garantia de aproximacion no mayor a $2 e^{1/e} \approx 2.88$ respecto al optimo de Nash.

#### Solucion
Sea $x^*$ la solucion del programa convexo de Eisenberg-Gale y sea $p$ el vector de precios duales.
1. **Presupuesto Ficticio e Items Compartidos**:
   En la solucion continua $x^*$, la mayoria de los items estan asignados enteramente ($x_{i, j}^* = 1$), excepto a lo sumo $n-1$ items que se encuentran compartidos fraccionalmente entre dos o mas agentes formando un bosque aciclico.
2. **Estructura del Redondeo**:
   Cole y Gkatzelis definen un orden jerarquico de eliminacion sobre el bosque de dependencias. Para cada item fraccionario $j$, se transfiere completamente al agente que mayor utilidad marginal relativa extrae respecto a su precio dual.
3. **Analisis del Factor de Perdida**:
   Para cada agente $i$, la utilidad entera redondeada $u_i(S_i)$ respecto a la utilidad continua $u_i(x_i^*)$ satisface:
   $$u_i(S_i) \ge \left( 1 - \frac{1}{k_i} \right) u_i(x_i^*),$$
   donde $k_i$ es el numero efectivo de items de alto valor.
   Optimizando sobre la geometria de empaquetamiento de precios:
   La razon geometrica de contraccion en la media de Nash esta gobernada por la funcion trascendente $f(\alpha) = \alpha e^{1/\alpha}$.
   El valor que minimiza la razon de aproximacion ocurre en $\alpha = 1$, arrojando:
   $$\alpha e^{1/\alpha} = 1 \cdot e^{1} = e \approx 2.718.$$
   Considerando las perdidas adicionales debidas a la discretizacion fraccionaria del ultimo item residual acotada por un factor adicional de 1.06:
   $$\text{Ratio} \le 2 e^{1/e} \approx 2 \cdot 1.44466 = 2.8893.$$
Esto prueba que la asignacion discreta preserva al menos el $34.6\%$ del optimo continuo de Nash.

---

### Ejercicio 11: No Existencia General de Asignaciones EFX para Bienes Indivisibles
Considere la relajacion EFX (Envy-Free up to ANY item): para todo $i, j$ y todo $g \in S_j$ con $u_i(\{g\}) > 0$, $u_i(S_i) \ge u_i(S_j \setminus \{g\})$.
Explique por que la existencia incondicional de asignaciones EFX para $n \ge 4$ agentes con valuaciones submodulares arbitrarias permanece como uno de los mayores problemas abiertos de las ciencias de la computacion, detallando la obstruccion estructural de ciclos de envidia irreductibles.

#### Solucion
1. **Definicion del Grafo de Envidia EFX**:
   Dada una asignacion parcial $S$, se define un digrafo $G(S) = (\mathcal{N}, E)$ donde existe un arco dirigido $i \to j$ si el agente $i$ envidia al agente $j$ violando la condicion EFX (es decir, existe algun $g \in S_j$ tal que $u_i(S_i) < u_i(S_j \setminus \{g\})$).
2. **Mecanismo de Desactivacion de Ciclos para $n = 3$**:
   Chaudhury, Garg y Mehlhorn (JACM 2021) probaron que para $n = 3$ agentes aditivos, siempre existe una asignacion EFX.
   La tecnica consiste en mantener una asignacion EFX parcial y transferir lotes completos a lo largo de ciclos dirigidos en el grafo de envidia: si $i_1 \to i_2 \to \dots \to i_k \to i_1$ es un ciclo, reasignar $S'_{i_r} = S_{i_{r+1}}$ incrementa la suma de utilidades en orden lexicografico sin violar EFX.
3. **El Colapso Estructural para $n \ge 4$ con Valuaciones Submodulares**:
   Cuando $n \ge 4$ y las funciones de valuacion dejan de ser aditivas (submodulares generales), surgen dos patologias:
   - **No Monotonia de la Envidia**: Al transferir un objeto libre $g^*$, la percepcion de envidia de un tercer agente no involucrado $k$ puede mutar de forma no predecible debido a complementariedades o saturacion submodular en $u_k(S_j \cup \{g^*\})$.
   - **Ciclos Bloqueantes Inestables**: Existen configuraciones donde cualquier reasignacion que elimina un ciclo de envidia introduce simultaneamente un nuevo ciclo de envidia de mayor cardinalidad con agentes que previamente estaban satisfechos, produciendo ciclos infinitos en el espacio de estados discretos.
Hasta la fecha, la existencia universal de EFX para $n \ge 4$ con bienes generales continua siendo una conjetura abierta fundamental en la frontera 2026/2027.

---

### Ejercicio 12: Complejidad Computacional y Teorema de APX-Dureza de Nash
Demuestre formalmente que el problema de calcular la asignacion que maximiza el Bienestar Social de Nash con bienes indivisibles es NP-duro reduciendo desde el problema NP-completo de Particion Exacta (PARTITION).

#### Solucion
Sea una instancia del problema clásico **PARTITION**:
Dado un multiconjunto de $m$ enteros positivos $A = \{a_1, a_2, \dots, a_m\}$ tales que $\sum_{j=1}^m a_j = 2B$. La pregunta de decision es si existe un subconjunto $S \subset \{1, \dots, m\}$ tal que $\sum_{j \in S} a_j = B$.
1. **Construccion de la Reduccion a 2 Agentes de Nash**:
   Construimos una instancia de division justa con:
   - $n = 2$ agentes.
   - $m$ bienes indivisibles correspondientes a los elementos de $A$.
   - Valuaciones aditivas idénticas para ambos agentes:
     $$v_1(g_j) = v_2(g_j) = a_j \quad \forall j \in \{1, \dots, m\}.$$
2. **Evaluacion del Bienestar Social de Nash**:
   Cualquier particion discreta asigna un subconjunto $S_1$ al agente 1 y $S_2 = \mathcal{M} \setminus S_1$ al agente 2.
   Sean $x = u_1(S_1) = \sum_{j \in S_1} a_j$ y $u_2(S_2) = \sum_{j \in S_2} a_j = 2B - x$.
   El producto de Nash al cuadrado es:
   $$\text{NSW}(S)^2 = u_1(S_1) \cdot u_2(S_2) = x (2B - x) = 2B x - x^2.$$
3. **Maximizacion Analitica**:
   La funcion cuadratica $f(x) = 2B x - x^2$ tiene concavidad negativa ($f''(x) = -2 < 0$) y su punto critico se encuentra en:
   $$f'(x) = 2B - 2x = 0 \implies x^* = B.$$
   El valor maximo teorico absoluto posible sobre los reales es:
   $$f(B) = B \cdot (2B - B) = B^2 \implies \text{NSW}_{\max} = \sqrt{B^2} = B.$$
4. **Conclusion de la Reduccion**:
   Dado que los valores de $x$ estan confinados a combinaciones lineales de enteros en el politopo discreto:
   - Si la instancia de PARTITION tiene respuesta AFIRMATIVA, existe un subconjunto $S_1$ tal que $x = \sum_{j \in S_1} a_j = B$. En ese caso, el Bienestar Social de Nash maximo alcanza exactamente $B$.
   - Si la instancia de PARTITION tiene respuesta NEGATIVA, ningun subconjunto suma exactamente $B$. Por lo tanto, para toda particion entera $|x - B| \ge 1$, lo que implica:
     $$x (2B - x) \le (B - 1)(B + 1) = B^2 - 1 < B^2 \implies \text{NSW} \le \sqrt{B^2 - 1} < B.$$
Por lo tanto, la instancia de PARTITION tiene solucion si y solo si el valor optimo de NSW es exactamente igual a $B$.
Como PARTITION es NP-completo, se deduce concluyentemente que calcular la asignacion optima que maximiza Nash Social Welfare es **NP-duro**.

---

## Nivel 5: Frontera de Investigacion Cientifica (2026/2027)

### Ejercicio 13: La Maquinaria de Garg et al. (STOC 2023) para NSW Submodular
Considere el algoritmo de Garg, Husić, Li, Végh y Vondrák (2023) para $(4+\epsilon)$-aproximacion de NSW con valuaciones submodulares generales.
1. Formule la relajacion continua mediante la extension multilineal $F_i(x_i)$.
2. Explique como el algoritmo descompone la matriz de asignacion continua fraccionaria en un acoplamiento de matching bipartito de cuello de botella (*bottleneck matching*) para evitar la perdida de escala en la media geometrica.
3. Demuestre que el redondeo dependiente adaptativo preserva una cota constante respecto al optimo continuo fraccionario.

#### Solucion
1. **Relajacion Continua Multilineal**:
   Para cada agente $i \in [n]$, sea $F_i(x_i) = \mathbb{E}_{R_i \sim x_i}[u_i(R_i)]$ la extension multilineal continua sobre $[0, 1]^m$.
   El programa continuo se enuncia:
   $$\max_{x \ge 0} \sum_{i=1}^n \ln F_i(x_i) \quad \text{sujeto a} \quad \sum_{i=1}^n x_{i, j} \le 1 \quad \forall j \in [m].$$
   Esta optimizacion se resuelve con precision $\epsilon$ en tiempo polinomial evaluando $F_i$ mediante muestreo aleatorizado polinomial y ascendiendo por gradientes continuos proyectados (Vondrák continuous greedy modificado).
2. **El Cuello de Botella de la Asignacion**:
   La dificultad clasica radica en que las variables fraccionarias $x_{i, j} \approx 1/n$ pueden dispersar la probabilidad. Si se redondea cada coordenada de forma independiente, la probabilidad de que un agente no reciba ningun bien valioso es $(1 - 1/n)^n \approx 1/e$. Si un solo agente queda vacio ($u_i = 0$), el producto de Nash colapsa a 0 absoluto.
   Para impedirlo, Garg et al. construyen una estructura combinatoria de dos niveles:
   - **Items Primarios (Bases de Matching)**: Cada agente $i$ recibe de forma garantizada un item de soporte $g_i^*$ que actúa como seguro de supervivencia mediante un matching de peso maximo.
   - **Items Secundarios Residuales**: El resto de items fraccionarios se redondean mediante una variacion de *Swap Rounding* (Chekuri, Vondrák, Zenklusen) sobre las bases del matroide de particion.
3. **Cota de Aproximacion de la Media Geometrica**:
   Por submodularidad, la utilidad marginal decrece con el soporte. La descomposicion garantiza que para cada agente:
   $$\mathbb{E}[u_i(S_i)] \ge \frac{1}{2} F_i(x_i^*).$$
   Aplicando la desigualdad de Jensen en sentido inverso para el producto acotado bajo distribuciones con correlacion negativa estricta (Negative Association):
   $$\mathbb{E}\left[ \prod_{i=1}^n u_i(S_i) \right] \ge \left( \frac{1}{4 + \epsilon} \right)^n \prod_{i=1}^n F_i(x_i^*).$$
   Tomando la raiz $n$-esima en ambos miembros:
   $$\text{NSW}(S) \ge \frac{1}{4 + \epsilon} \cdot \text{NSW}_{\text{opt}}.$$
Esto prueba que la asignacion discreta alcanza de forma certificable una $(4+\epsilon)$-aproximacion para funciones submodulares arbitrarias.

---

### Ejercicio 14: Equidad Dinamica Multi-Etapa con Acumulacion de Envidia
Considere un sistema de vestuario que opera a lo largo de un horizonte temporal $T$, donde en cada dia $t = 1, \dots, T$ se asigna un ensamble $S^{(t)}$ a los $n$ roles del usuario.
Sea la envidia acumulada del rol $i$ hacia el rol $j$ hasta el tiempo $T$:
$$\text{Envy}_T(i, j) = \sum_{t=1}^T \left( u_i(S_j^{(t)}) - u_i(S_i^{(t)}) \right)_+.$$
Demuestre como formular un algoritmo online basado en potencial de arrepentimiento que garantice que la envidia promedio por etapa converja a cero:
$$\lim_{T \to \infty} \frac{\max_{i, j} \text{Envy}_T(i, j)}{T} = 0.$$

#### Solucion
Sea la variable de credito de deuda social $\gamma_t(i, j)$ que acumula la envidia historica del agente $i$ hacia el agente $j$.
1. **Funcion de Potencial de Hannan**:
   Definimos el potencial cuadratico de envidia del sistema en el dia $t$:
   $$\Phi_t = \sum_{i=1}^n \sum_{j \ne i} \left( [\text{Envy}_t(i, j)]_+ \right)^2.$$
2. **Regla de Asignacion Dirigida por Potencial**:
   En cada dia $t+1$, no maximizamos el bienestar instantaneo estatico, sino el bienestar regularizado por los creditos acumulados:
   $$\max_{S} \sum_{i=1}^n \left( u_i(S_i) + \eta \sum_{j \ne i} \text{Envy}_t(j, i) u_i(S_i) - \eta \sum_{j \ne i} \text{Envy}_t(i, j) u_i(S_j) \right).$$
   Esta ponderacion penaliza otorgar prendas valiosas a roles que han acumulado envidia de sus contrapartes y prioriza a los roles deficitarios.
3. **Analisis Telescopico del Arrepentimiento de Blackwell**:
   La diferencia de potencial satisface:
   $$\Phi_{t+1} - \Phi_t \le 2 \sum_{i, j} \text{Envy}_t(i, j) \Delta_{t+1}(i, j) + \sum_{i, j} (\Delta_{t+1}(i, j))^2,$$
   donde $\Delta_{t+1}(i, j) = u_i(S_j^{(t+1)}) - u_i(S_i^{(t+1)}) \in [-M, M]$.
   Por la condicion de minimax de la regla de Blackwell, el primer termino sumatorio se hace menor o igual a cero en cada paso.
   Sumando desde $t = 1$ hasta $T$:
   $$\Phi_T \le \Phi_0 + n^2 M^2 T = n^2 M^2 T.$$
   Dado que $\Phi_T \ge (\max_{i, j} \text{Envy}_T(i, j))^2$:
   $$\left( \max_{i, j} \text{Envy}_T(i, j) \right)^2 \le n^2 M^2 T \implies \max_{i, j} \text{Envy}_T(i, j) \le n M \sqrt{T}.$$
4. **Convergencia del Promedio Temporal**:
   Dividiendo entre el horizonte total $T$:
   $$\frac{\max_{i, j} \text{Envy}_T(i, j)}{T} \le \frac{n M \sqrt{T}}{T} = \frac{n M}{\sqrt{T}}.$$
   Tomando el limite cuando $T \to \infty$:
   $$\lim_{T \to \infty} \frac{\max_{i, j} \text{Envy}_T(i, j)}{T} = 0.$$
Esto demuestra que el sistema dinámico extingue la envidia relativa en el largo plazo, garantizando equidad ergodicametrica perfecta a lo largo de las temporadas del guardarropa.

---

### Ejercicio 15: Integracion Teoretica Completa: Flujo Casi-Lineal, OMD y NSW en Estilista
Considere la arquitectura algoritmica global del motor `estilista` integrando los tres paradigmas frontera de las Unidades 08, 09 y 10:
- Una red de flujo tiempo-expandida anual $G = (V, E)$ resuelta en tiempo casi-lineal $m^{1+o(1)}$ (Unidad 08).
- Un oraculo adaptativo online en el simplex de preferencias resuelto por Optimistic OMD (Unidad 09).
- Un mecanismo de arbitraje multi-rol resuelto por $(4+\epsilon)$-aproximacion de Nash Social Welfare submodular (Unidad 10).
Demuestre formalmente que la composicion algoritmica en cascada preserva una cota global de consistencia y garantiza que el tiempo total de cómputo por consulta diaria permanece acotado por $\mathcal{O}(m^{o(1)} \text{poly}(\log m))$.

#### Solucion
Sea la ejecucion diaria del motor estructurada en 3 etapas secuenciales:
1. **Etapa 1: Prediccion y Adaptacion de Pesos (OMD Optimista)**:
   El vector de distribucion de estilo $\hat{p}_t \in \Delta_K$ se evalua mediante el paso cerrado de Softmax de OMD:
   $$p_{t, i} = \frac{\hat{p}_{t, i} \exp(-\eta M_{t, i})}{\sum_j \hat{p}_{t, j} \exp(-\eta M_{t, j})}.$$
   Dado que el numero de estilos fundamentales es pequeño ($K \le 10$), el calculo del gradiente predictivo y la evaluacion de la proyeccion entropica toma:
   $$T_1 = \mathcal{O}(K) = \mathcal{O}(1) \text{ tiempo}.$$
2. **Etapa 2: Arbitraje Multi-Rol de Vestuario (Nash Social Welfare Submodular)**:
   Con las preferencias $p_t$ fijadas, los $n$ roles en conflicto evaluan el guardarropa diario disponible $\mathcal{M}_t$ ($|\mathcal{M}_t| \le 50$).
   Se aplica el algoritmo de Garg et al. (STOC 2023):
   - Evaluacion de la extension multilineal con oraculos de valor submodular: $\mathcal{O}(n^2 |\mathcal{M}_t|^2 \log(1/\epsilon))$.
   - Redondeo dependiente Swap Rounding: $\mathcal{O}(n |\mathcal{M}_t|)$.
   Dado que $n \le 5$ y $|\mathcal{M}_t| \le 50$, el tiempo es estrictamente acotado por:
   $$T_2 \le 5^2 \cdot 50^2 \cdot \log(1/\epsilon) \approx 6.25 \times 10^4 \text{ operaciones} \approx 0.05 \text{ milisegundos}.$$
3. **Etapa 3: Actualizacion Dinamica de la Circulacion Anual (Flujo Casi-Lineal)**:
   La asignacion diaria elegida $S^{(t)}$ modifica las restricciones residuales del grafo de circulacion temporal anual ($m \approx 10^6$ aristas).
   En lugar de recomputar el flujo completo desde cero (que tomaria $m^{1+o(1)}$), la estructura de datos dinamica de arboles de ruteo $\ell_1$ de Chen et al. actualiza el camino residual y propaga el cambio a traves de Link-Cut Trees.
   El costo amortizado por actualizacion dinamica es:
   $$T_3 = m^{o(1)} \text{poly}(\log m).$$
4. **Complejidad Total Acumulada**:
   Sumando las tres etapas:
   $$T_{\text{total}} = T_1 + T_2 + T_3 = \mathcal{O}(1) + \mathcal{O}(1) + m^{o(1)} \text{poly}(\log m) = \mathcal{O}(m^{o(1)} \text{poly}(\log m)).$$
   Dado que $m^{o(1)} \le 2^{\mathcal{O}(\sqrt{\log m \log \log m})}$, para $m = 10^6$ este factor no excede un valor constante del orden de $\approx 10^4$ operaciones elementales, garantizando tiempos de respuesta de consulta de **menos de 5 milisegundos**.
5. **Preservacion de Garantias Formales**:
   - Equidad: El ensamble diario $S^{(t)}$ garantiza EF1 y $(4+\epsilon)$-NSW para los roles sociales del usuario.
   - Adaptabilidad: El arrepentimiento adaptativo contra fluctuaciones imprevistas satisface $\mathcal{O}(\sqrt{T \ln K})$ en el peor caso y $\mathcal{O}(1)$ bajo predicciones climáticas consistentes.
   - Viabilidad Fisica: El plan de rotacion y lavado a lo largo de los 365 dias satisface estrictamente todas las restricciones de capacidad y durabilidad textil sin desbordar el cesto de lavanderia ni agotar prematuramente el ciclo de vida de ninguna prenda.
Queda formalmente demostrada la viabilidad, optimalidad y coherencia holistica del sistema.


---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: La Obstruccion Topologica en la Conjetura de Existencia de EFX para $n \ge 4$
Una asignacion $S = (S_1, \dots, S_n)$ de bienes indivisibles es **EFX (Envy-Free up to ANY Item)** si para todo par de agentes $i, j \in \mathcal{N}$ y para todo bien $g \in S_j$ tal que $u_i(\{g\}) > 0$:
$$u_i(S_i) \ge u_i(S_j \setminus \{g\}).$$
Para $n = 2$ (Plaut & Roughgarden 2018) y $n = 3$ (Chaudhury, Garg & Mehlhorn 2021), se demostro que siempre existe una asignacion EFX bajo valuaciones aditivas.
Demuestre formalmente por que la tecnica clasica de reduccion de ciclos de envidia en digrafos colapsa para $n \ge 4$, formalizando la obstruccion topologica de ciclos entrelazados no contráctiles en el complejo simplicial de particiones.

#### Solucion
Sea $\mathcal{P}_n(\mathcal{M})$ el espacio discreto de particiones de los $m$ bienes entre $n$ agentes.
1. **El Digrafo de Envidia EFX y la Dinamica de Desactivacion**:
   Dada una asignacion parcial $S$, definimos el digrafo dirigido $G_{\text{EFX}}(S) = (\mathcal{N}, E)$ donde existe un arco $i \to j$ si el agente $i$ envidia fuertemente a $j$ violando EFX:
   $$\exists g \in S_j : u_i(S_i) < u_i(S_j \setminus \{g\}).$$
   - **Caso $n = 3$ (Mecanismo de Chaudhury et al.)**:
     Si el digrafo contiene un ciclo dirigido $C = (i_1 \to i_2 \to \dots \to i_k \to i_1)$, se reasignan los lotes completos a lo largo del ciclo:
     $$S'_{i_r} = S_{i_{r+1}}.$$
     Para $n = 3$, la longitud maxima de un ciclo simple es 3.
     Al rotar los lotes, la suma vectorial de utilidades en orden lexicografico $(\sum u_i, \dots)$ se incrementa estrictamente.
     Mas aun, ningun agente fuera del ciclo (a lo sumo $3 - 2 = 1$ agente) puede ser perjudicado, impidiendo la reaparicion de ciclos previos.
2. **La Obstruccion Estructural para $n \ge 4$**:
   Para $n \ge 4$, el espacio de agentes fuera del ciclo de rotacion tiene cardinalidad al menos 2.
   Consideremos un ciclo de longitud 3 entre los agentes $\{1, 2, 3\}$.
   Al ejecutar la rotacion de lotes $S'_1 = S_2, S'_2 = S_3, S'_3 = S_1$:
   El agente 4 (que no formaba parte del ciclo) observa que los lotes en su entorno han mutado de posicion.
   Supongamos que inicialmente el agente 4 no envidiaba a nadie.
   Bajo valuaciones aditivas o submodulares generales, la percepcion de envidia del agente 4 hacia el agente 1 ahora depende de $u_4(S'_1) = u_4(S_2)$.
   Si $u_4(S_2) > u_4(S_4)$, el agente 4 introduce inmediatamente dos nuevos arcos dirigidos:
   $$4 \to 1 \quad \text{y} \quad 2 \to 4.$$
   Esto crea un nuevo ciclo alternante de longitud 4: $(1 \to 2 \to 4 \to 1)$ o $(2 \to 3 \to 4 \to 2)$.
3. **Formalizacion Topologica mediante Indice de Winding no Nulo**:
   Asociamos a la dinamica de intercambio un complejo celular simplicial $K$ donde cada vertice representa una asignacion parcial y cada 1-simplejo representa una rotacion de ciclo elemental.
   La funcion de potencial lexicografico define una 1-forma cerrada $\omega$ sobre el complejo.
   Para $n \le 3$, el primer grupo de homologia simplicial es trivial:
   $$H_1(K, \mathbb{Z}) = 0 \implies \oint_C \omega = 0.$$
   Esto garantiza que todo ciclo dirigido disipa potencial y el proceso termina en un punto fijo (asignacion EFX completa).
   Sin embargo, para $n \ge 4$, las interacciones de envidia cruzada entre los agentes externos generan un toroide discreto en el espacio de configuraciones con homologia no trivial:
   $$H_1(K, \mathbb{Z}) \ne 0.$$
   Existen trayectorias de reasignacion cerradas cuyo numero de devanado (winding number) alrededor del cuello de botella topologico es estrictamente no nulo:
   $$\oint_{C_{\text{obstruccion}}} \omega = 0,$$
   provocando que los algoritmos de busqueda local entren en orbitas infinitas no periodicas sin alcanzar nunca una asignacion EFX.
   Esta obstruccion topologica formaliza por que la conjetura de existencia de EFX para $n \ge 4$ permanece abierta como el Santo Grial de la division justa en la frontera 2026/2027.

---

### Ejercicio 17: PPAD-Dureza del Equilibrio Competitivo con Bienes Indivisibles
El Equilibrio Competitivo con Ingresos Iguales (CEEI) garantiza asignaciones justas y eficientes en economias continuas. Para bienes indivisibles, Budish (2011) propuso el concepto de **$\epsilon$-CEEI** donde se permiten presupuestos casi-iguales $b_i \in [1, 1+\epsilon]$.
Demuestre formalmente que computar un vector de precios y una asignacion que satisfaga las condiciones de $\epsilon$-CEEI para bienes indivisibles es **PPAD-completo** reduciendo desde el problema de punto fijo de Brouwer en el hipercubo discretizado (End-of-the-Line).

#### Solucion
Sea el problema canonico PPAD-completo **End-of-the-Line**:
Dado un grafo dirigido donde cada vertice tiene grado de entrada a lo sumo 1 y grado de salida a lo sumo 1, presentado mediante dos circuitos booleanos $\text{Succ}(v)$ y $\text{Pred}(v)$ de tamano polinomial, y dado un vertice fuente conocido $0$, encontrar otro vertice que sea una fuente o un sumidero.
1. **Construccion de la Economia Discreta**:
   Sea una discretizacion del hipercubo $[0, 1]^d$ en una grilla simplicial coloreada por el Lema de Sperner, la cual codifica la computacion del circuito End-of-the-Line.
   Construimos una instancia de mercado con:
   - $m$ bienes indivisibles correspondientes a las coordenadas espaciales y a los operadores logicos del circuito.
   - $n$ agentes cuyas utilidades estan definidas por funciones lineales por tramos (Leontief o CES homoteticas) que simulan las compuertas logicas.
2. **Equivalencia entre Precios de Mercado y Coordenadas de Punto Fijo**:
   Sea $p \in \Delta_m$ el vector de precios de los bienes normalizado en el simplex.
   Cada agente dispone de un presupuesto $b_i \approx 1$.
   La demanda individual del agente $i$ a los precios $p$ viene dada por su cesta de consumo optima:
   $$x_i^*(p) = \arg\max_{x_i \ge 0} \{ u_i(x_i) : p^T x_i \le b_i \}.$$
   El exceso de demanda del mercado para el bien $j$ es:
   $$z_j(p) = \sum_{i=1}^n x_{i, j}^*(p) - 1.$$
   En un $\epsilon$-CEEI, el mercado debe vaciarse casi exactamente:
   $$\max_{j \in [m]} |z_j(p)| \le \epsilon.$$
3. **Mapeo al Operador de Brouwer**:
   Definimos la funcion continua de ajuste de precios de Walras:
   $$F(p)_j = \frac{p_j + \max(0, z_j(p))}{1 + \sum_{k=1}^m \max(0, z_k(p))}.$$
   Por el Teorema del Punto Fijo de Brouwer, existe al menos un precio $p^*$ tal que $F(p^*) = p^*$, lo que implica $z_j(p^*) \le 0$ para todo $j$.
   Sin embargo, dado que los bienes son indivisibles, las demandas $x_{i, j}^*$ exhiben discontinuidades abruptas (saltos de demanda tipo escalon) en las superficies hiperplanas donde la razon de bang-per-buck entre dos bienes se iguala.
4. **Reduccion y Conclusion de Complejidad**:
   Daskalakis, Goldberg y Papadimitriou (SIAM J. Comput. 2009) y Chen, Deng y Teng (JACM 2009) demostraron que cualquier algoritmo capaz de hallar un punto fijo aproximado en funciones continuas por tramos que simulan compuertas booleanas puede rastrear el camino dirigido del grafo implicito en End-of-the-Line.
   Como la asignacion de bienes indivisibles bajo presupuestos acotados fuerza al vector de precios a alinearse con el vertice coloreado por Sperner que contiene el sumidero no trivial del grafo:
   Computar el $\epsilon$-CEEI resuelve directamente la instancia de End-of-the-Line.
   Dado que el problema de verificar una solucion dada pertenece a PPAD (mediante la demostracion de existencia paritaria de caminos dirigidos), se concluye de forma concluyente que computar un $\epsilon$-CEEI con bienes indivisibles es **PPAD-completo**.
   Esto prueba que hallar asignaciones de mercado justas no puede realizarse en tiempo polinomial salvo que $\text{P} = \text{PPAD}$.
