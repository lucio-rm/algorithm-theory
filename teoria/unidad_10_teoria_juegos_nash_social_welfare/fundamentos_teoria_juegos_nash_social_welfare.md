# Unidad 10: Teoria de Juegos Algoritmica, Asignacion Justa (EF1/EFX) y Bienestar Social de Nash con Valuaciones Submodulares

## Metadata y Clasificacion Epistemologica
- **Disciplina**: Teoria de Juegos Algoritmica (AGT), Economia Computacional, Division Justa (*Fair Division*), Optimizacion Combinatoria Convexa.
- **Paradigma**: Maximacion del Bienestar Social de Nash (*Nash Social Welfare / NSW*), Ausencia de Envidia Salvo un Item (*Envy-Free up to One Item / EF1, EFX*), Equilibrio Competitivo con Ingresos Iguales (*CEEI*), Programa Convexo de Eisenberg-Gale y Extension Multilineal Continua.
- **Linea Temporal Historica**:
  - 1950: John Nash introduce el problema axiomatico de regateo (*The Bargaining Problem*, Econometrica), caracterizando la funcion producto $\prod u_i$ como el unico operador que satisface invarianza de escala, simetria, optimalidad de Pareto e independencia de alternativas irrelevantes (IIA).
  - 1959: Eisenberg y Gale formulan el celebre programa convexo logaritmico para calcular equilibrios competitivos de mercado en economias lineales.
  - 1985: Foley y Varian formalizan el concepto de *Envy-Freeness* (ausencia de envidia) en la microeconomia moderna.
  - 2011: Eric Budish publica *The Combinatorial Assignment Problem: Approximate Competitive Equilibrium from Equal Incomes* (Journal of Political Economy), formalizando CEEI aproximado y EF1 para bienes indivisibles.
  - 2014-2016: Caragiannis, Kurokawa, Moulin, Procaccia, Shah y Wang demuestran en su hito (*EC 2014 / AIJ 2016*) que la particion discreta que maximiza el Bienestar Social de Nash es simultaneamente Pareto-optima y satisface EF1 para valuaciones aditivas.
  - 2018: Cole y Gkatzelis diseñan el primer algoritmo en tiempo estrictamente polinomial con aproximacion constante ($2 e^{1/e} \approx 2.88$) para NSW con bienes indivisibles aditivos.
  - 2023: Jugal Garg, Edin Husić, Wenzheng Li, László Végh y Jan Vondrák publican en *STOC 2023* (arXiv:2211.08253) la resolucion de una de las conjeturas mas prominentes de AGT: la primera $(4+\epsilon)$-aproximacion polinomial para Nash Social Welfare bajo valuaciones submodulares generales.
  - 2024-2027: Frontera activa en division justa: existencia incondicional de asignaciones EFX, integracion de externalidades cruzadas entre agentes y equidad dinamica multi-etapa con restricciones de flujo temporal.

---

## 1. Alfabetizacion Cientifica, Nivel de Maestria y Radar de Frontera

### Tasas de Alfabetizacion y Distribucion del Conocimiento
- **Graduados de Grado en Ciencias de la Computacion / Ingenieria de Software**: **< 0.05%**. Los cursos clasicos se detienen en el dilema del prisionero o en el algoritmo de Gale-Shapley para emparejamiento estable (matching). Menos de 1 de cada 2000 graduados conoce la definicion formal de EF1, EFX o la formulacion de Eisenberg-Gale para equilibrio de mercado.
- **Ingenieros de Software Senior / Product Architects en Big Tech**: **< 1.5%**. En la industria, los sistemas de recomendacion y asignacion multi-objetivo intentan resolver conflictos mediante ponderaciones lineales ad-hoc (bienestar utilitarista $\sum_i w_i u_i$), lo cual produce el fenomemo de inanicion (*starvation*): un objetivo dominante absorbe todos los recursos mientras los objetivos secundarios sufren colapso total (utilidad 0). Se ignora que la media geometrica de Nash amortiza y balancea equitativamente la asignacion sin requerir pesos manuales arbitrarios.
- **Investigadores Doctorales en Teoria de la Computacion y Economia Algoritmica (AGT / STOC / FOCS / EC)**: **~85%** conocen el teorema de Caragiannis et al. y la definicion de EF1; no obstante, **< 12%** dominan la maquinaria de relajacion continua de Garg-Vondrák: extension multilineal con oraculos de valor submodular, redondeo aleatorizado con preservacion de correlaciones negativas (pipage rounding o swap rounding) y descomposicion espectral de arboles de envidia ciclica.
- **Expectativa en la Comunidad Cientifica de Elite**:
  En conferencias de microeconomia algoritmica (ACM EC, WINE, SAGT, STOC), se asume como estandar elemental que cualquier mecanismo de asignacion multi-criterio o multi-agente debe garantizar al menos Pareto-optimalidad y EF1. Proponer una particion puramente proporcional o utilitarista sin certificar cotas de envidia acotada se considera insuficiente e ingenuo.

### Radar de Frontera: Que NO Intentar Inventar (Ruedas Ya Resueltas)
1. **NO intentar buscar una asignacion estrictamente Envy-Free (EF) para bienes indivisibles**:
   Considere un sistema elemental con $n = 2$ agentes y un unico bien indivisible valioso $g_1$ (e.g. un tapado de alta costura). Un agente debe recibir $g_1$ y el otro recibe el conjunto vacio $\emptyset$. El agente que no recibe nada inevitablemente envidiara al receptor ($u_2(\emptyset) = 0 < u_2(\{g_1\})$). Por ende, Envy-Free estricto es **matematicamente imposible** para bienes discretos generales. La frontera cientifica valida y rigurosa opera exclusivamente sobre relajaciones axiomaticas: **EF1** (la envidia se desvanece si se retira un solo objeto del lote del rival) o **EFX** (la envidia se desvanece retirando cualquier objeto de valor positivo).
2. **NO intentar diseñar un algoritmo exacto en tiempo polinomial para maximizar Nash Social Welfare con bienes indivisibles**:
   Lee (2017) y Nguyen et al. (2014) demostraron formalmente que maximizar $\prod_{i=1}^n u_i(S_i)$ con bienes discretos es **NP-duro y APX-duro** incluso para $n = 2$ agentes con valuaciones aditivas binarias. Tratar de diseñar un solver exacto rapido es equivalente a intentar resolver P vs NP. La investigacion legitimate y respetada por la comunidad cientifica se enfoca exclusivamente en algoritmos de aproximacion constante ($(4+\epsilon)$, $(2.88+\epsilon)$) o FPT en parametros estructurales.
3. **NO intentar inventar un mecanismo de equilibrio de mercado sin precios duales**:
   Eisenberg y Gale (1959) demostraron que los precios de equilibrio competitivo emergen directamente como los multiplicadores de Lagrange (variables duales) de las restricciones de capacidad de cada item en el programa convexo de log-utilidades. Intentar fijar precios heurísticos sin sustento de dualidad convexa desestabiliza el mercado.

---

## 2. Conexiones Epistemologicas con el Ecosistema

- **Conexion con Unidad 02 (Optimizacion Submodular y Matroides)**:
  La satisfaccion que un usuario o un rol social experimenta al recibir un lote de prendas exhibe la propiedad de rendimientos decrecientes: agregar una chaqueta adicional a un guardarropa que ya contiene cuatro chaquetas similares aporta una utilidad marginal estrictamente menor que agregarla a un guardarropa sin abrigos. Por tanto, las funciones de valuacion $u_i(S)$ son rigurosamente **submodulares**. El avance de Garg-Vondrák (2023) permite maximizar NSW precisamente sobre estas funciones de utilidad no lineales.
- **Conexion con Unidad 05 (Jerarquias Convexas SDP/SoS)**:
  El programa de Eisenberg-Gale opera mediante la maximizacion de funciones concavas sobre politopos lineales, constituyendo el nivel elemental de las relajaciones convexas que en las jerarquias de Lasserre se extienden a conos semidefinidos de momentos de segundo y cuarto orden para capturar no-linealidades complejas.
- **Conexion con Unidad 08 (Flujos Casi-Lineales)**:
  En la asignacion fraccionaria inicial de CEEI, la transferencia de participacion de prendas entre agentes en conflicto se modela como una circulacion de flujo de costo minimo en una red bipartita donde las capacidades representan los presupuestos fiduciarios y los costos reflejan la desutilidad marginal de intercambio.

---

## 3. Fundamentos Teóricos Formales

### 3.1. Modelo Formal de Division Justa Indivisible
Sea $\mathcal{N} = \{1, \dots, n\}$ el conjunto de $n$ agentes (o facetas de identidad / contextos de vestuario del usuario).
Sea $\mathcal{M} = \{1, \dots, m\}$ el conjunto de $m$ prendas o items indivisibles.
Cada agente $i \in \mathcal{N}$ posee una funcion de valuacion $u_i: 2^\mathcal{M} \to \mathbb{R}_+$ que es:
1. **Normalizada**: $u_i(\emptyset) = 0$.
2. **Monotona**: Para todo $A \subseteq B \subseteq \mathcal{M}$, $u_i(A) \le u_i(B)$.
3. **Submodular**: Para todo $A, B \subseteq \mathcal{M}$:
   $$u_i(A \cap B) + u_i(A \cup B) \le u_i(A) + u_i(B) \iff u_i(A \cup \{g\}) - u_i(A) \ge u_i(B \cup \{g\}) - u_i(B) \quad \forall A \subseteq B, \, g \notin B.$$

Una **asignacion** es una particion discreta de $\mathcal{M}$ en $n$ lotes disjuntos $S = (S_1, S_2, \dots, S_n)$ tales que:
$$\bigcup_{i=1}^n S_i = \mathcal{M} \quad \text{y} \quad S_i \cap S_j = \emptyset \quad \forall i \ne j.$$

### 3.2. Criterios Axiomaticos de Equidad y Eficiencia
1. **Pareto-Optimalidad (PO)**:
   Una asignacion $S$ es Pareto-optima si no existe otra asignacion alternativa $S'$ tal que $u_i(S'_i) \ge u_i(S_i)$ para todo $i \in \mathcal{N}$ con al menos una desigualdad estricta.
2. **Ausencia de Envidia Salvo un Item (EF1 - Envy-Free up to One Item)**:
   Una asignacion $S$ satisface EF1 si para cualquier par de agentes $i, j \in \mathcal{N}$ donde $u_i(S_i) < u_i(S_j)$, existe al menos un elemento $g \in S_j$ tal que al eliminarlo se anula la envidia:
   $$u_i(S_i) \ge u_i(S_j \setminus \{g\}).$$
3. **Ausencia de Envidia Salvo Cualquier Item (EFX - Envy-Free up to Any Item)**:
   Una asignacion $S$ satisface EFX si para cualquier par de agentes $i, j \in \mathcal{N}$ y para **todo** elemento $g \in S_j$ tal que $u_i(\{g\}) > 0$:
   $$u_i(S_i) \ge u_i(S_j \setminus \{g\}).$$
   Notese la relacion de dominancia axiomatica: $\text{EF} \implies \text{EFX} \implies \text{EF1}$.

### 3.3. El Bienestar Social de Nash (Nash Social Welfare)
El Bienestar Social de Nash (NSW) de una asignacion $S$ se define como la media geometrica de las utilidades de los agentes:
$$\text{NSW}(S) = \left( \prod_{i=1}^n u_i(S_i) \right)^{1/n}.$$
Maximizar NSW es equivalente a maximizar la suma de log-utilidades:
$$\max_{S \in \mathcal{P}(\mathcal{M})} \sum_{i=1}^n \ln u_i(S_i).$$

#### Propiedades Axiomaticas Fundamentales:
- **Invarianza de Escala**: Si la funcion de utilidad de un agente se multiplica por una constante positiva $\alpha_i > 0$, la asignacion optima no cambia:
  $$\arg\max_S \sum_{i=1}^n \ln(\alpha_i u_i(S_i)) = \arg\max_S \left( \sum_{i=1}^n \ln \alpha_i + \sum_{i=1}^n \ln u_i(S_i) \right) = \arg\max_S \sum_{i=1}^n \ln u_i(S_i).$$
  Esto elimina la necesidad de normalizar artificialmente las escalas subjetivas de satisfacción de los diferentes roles.
- **Garantia Automatica de Eficiencia y Equidad**:
  **Teorema de Caragiannis et al. (2014)**:
  Bajo funciones de valuacion aditivas, cualquier asignacion discreta $S^*$ que maximiza exactamente el Bienestar Social de Nash sobre las particiones factibles es simultaneamente:
  1. Pareto-Optima (PO).
  2. Libre de Envidia Salvo un Item (EF1).

### 3.4. El Programa Convexo de Eisenberg-Gale y el Avance de Garg et al. (STOC 2023)
Para valuaciones aditivas fraccionarias ($x_{i, j} \in [0, 1]$ indica la proporcion del item $j$ asignada al agente $i$), el equilibrio de mercado CEEI coincide con la solucion del programa convexo de Eisenberg-Gale (1959):
$$\max_{x \ge 0} \sum_{i=1}^n \ln\left( \sum_{j=1}^m v_{i, j} x_{i, j} \right) \quad \text{sujeto a} \quad \sum_{i=1}^n x_{i, j} \le 1 \quad \forall j \in [m].$$

Para valuaciones **submodulares generales**, la utilidad esperada bajo asignaciones fraccionarias se evalua mediante la **Extension Multilineal** de Vondrák (2008):
$$F_i(x_i) = \mathbb{E}_{R_i \sim x_i}[u_i(R_i)] = \sum_{S \subseteq \mathcal{M}} u_i(S) \prod_{j \in S} x_{i, j} \prod_{k \notin S} (1 - x_{i, k}).$$
La relajacion continua del problema de Nash Social Welfare se formula:
$$\max_{x} \sum_{i=1}^n \ln F_i(x_i) \quad \text{sujeto a} \quad \sum_{i=1}^n x_{i, j} \le 1 \quad \forall j \in [m], \quad x_{i, j} \ge 0.$$

#### Teorema de Garg, Husić, Li, Végh y Vondrák (STOC 2023)
Existe un algoritmo en tiempo polinomial que:
1. Resuelve la relajacion continua mediante metodos de gradiente continuo amortizado sobre la extension multilineal con oraculos de valor.
2. Aplica un esquema de redondeo dependiente adaptativo preservando el producto geometrico de las utilidades sin introducir correlaciones positivas desestabilizadoras.
3. Retorna una asignacion entera $S = (S_1, \dots, S_n)$ que satisface:
   $$\text{NSW}(S) \ge \frac{1}{4 + \epsilon} \cdot \text{NSW}_{\text{opt}}.$$
Este teorema resolvio el problema abierto de mayor jerarquia en la interseccion entre optimizacion submodular y division justa de las ultimas dos decadas.

---

## 4. Preguntas Interactivas de Autoevaluación

### Checkpoint 1: Incompatibilidad entre Envy-Free Estricto e Indivisibilidad
Demuestre con un contraejemplo explicito de 2 agentes y 2 items por que una asignacion estrictamente Envy-Free (EF) puede no existir para bienes indivisibles.
- **Respuesta esperada**: Sean dos agentes $A_1$ y $A_2$ y dos items indivisibles $g_1$ y $g_2$. Supongamos que ambos agentes valoran exclusivamente el item $g_1$: $u_1(\{g_1\}) = u_2(\{g_1\}) = 10$, y no valoran en absoluto $g_2$: $u_1(\{g_2\}) = u_2(\{g_2\}) = 0$. Cualquier particion entera debe asignar $g_1$ a uno de los dos agentes (digamos $A_1$). En ese caso, $u_2(S_2) = 0$ mientras que $u_2(S_1) = 10$. El agente $A_2$ envidiara inevitablemente a $A_1$. Sin embargo, si retiramos $g_1$ del lote de $A_1$, el lote restante es $\{g_2\}$ o vacio, con utilidad 0 para $A_2$. Por lo tanto, $u_2(S_2) \ge u_2(S_1 \setminus \{g_1\})$, satisfaciendo EF1.

### Checkpoint 2: Curvatura de la Funcion Objetivo
¿Por que la formulacion utilitarista $\max \sum u_i$ tiende a dejar agentes con utilidad 0, mientras que la formulacion de Nash $\max \sum \ln u_i$ previene estrictamente la inanicion?
- **Respuesta esperada**: La derivada de la funcion utilitarista lineal es constante ($1$), por lo que una ganancia marginal en un agente rico compensa exactamente una perdida en un agente pobre. En contraste, la derivada de $\ln(u)$ es $\frac{1}{u}$, la cual tiende a $+\infty$ cuando $u \to 0^+$. Esto otorga una prioridad computacional infinita a transferir recursos a cualquier agente cuya utilidad se aproxime a cero, forzando asignaciones estrictamente equitativas y libres de inanicion.

---

## 5. Aplicacion Directa al Motor Estilista

En el contexto de `estilista`, el usuario no es un ente monolitico con un unico objetivo estatico, sino una entidad multifacetica compuesta por multiples "agentes internos" o roles contextuales que compiten por los mismos recursos finitos (las prendas del guardarropa diario):
- **Rol 1 (Corporativo/Profesional)**: Valora formalidad, sobriedad cromatica, pulcritud estructural.
- **Rol 2 (Social/Creativo)**: Valora expresividad artistica, texturas innovadoras, combinaciones disonantes armonicas.
- **Rol 3 (Confort/Fisiologico)**: Valora transpirabilidad termica, ergonomia cinetica, ausencia de friccion en cuello y articulaciones.

Cuando el sistema debe diseñar el ensamble de indumentaria para una jornada que incluye una reunion con clientes a la mañana, trabajo creativo en estudio a la tarde y una cena informal a la noche:
1. Las funciones de adecuacion de cada rol $u_1, u_2, u_3$ son submodulares sobre los componentes de la vestimenta (zapatos, pantalon, camisa, abrigo, accesorios).
2. Maximizar el Bienestar Social de Nash $\left( u_1(S) \cdot u_2(S) \cdot u_3(S) \right)^{1/3}$ garantiza matematicamente que ningun contexto quede insatisfecho, alcanzando el atuendo ideal de compromiso sin necesidad de pesos manuales arbitrarios.
3. La garantia EF1 asegura que ningun rol "envidiara" el atuendo alternativo que habria sido seleccionado si solo se considerara otro de los contextos, certificando balance holistico perfecto.

---

## 6. Referencias Bibliograficas Primarias

1. **Garg, J., Husić, E., Li, W., Végh, L. A., & Vondrák, J. (2023)**.
   *Approximating Nash Social Welfare under Submodular Valuations*.
   ACM Symposium on Theory of Computing (STOC 2023).
   arXiv: [https://arxiv.org/abs/2211.08253](https://arxiv.org/abs/2211.08253).
2. **Caragiannis, I., Kurokawa, D., Moulin, H., Procaccia, A. D., Shah, N., & Wang, J. (2019)**.
   *The Unreasonable Fairness of Maximum Nash Social Welfare*.
   ACM Transactions on Economics and Computation (TEAC), 7(3), 1-32.
   DOI: [10.1145/3355902](https://doi.org/10.1145/3355902).
3. **Cole, R., & Gkatzelis, V. (2018)**.
   *Approximating the Nash Social Welfare with Indivisible Items*.
   SIAM Journal on Computing (SICOMP), 47(3), 1211-1236.
   DOI: [10.1137/15M1050073](https://doi.org/10.1137/15M1050073).
4. **Eisenberg, E., & Gale, D. (1959)**.
   *Consensus of Subjective Probabilities: The Pari-Mutuel Method*.
   Annals of Mathematical Statistics, 30(1), 165-168.
   DOI: [10.1214/aoms/1177706368](https://doi.org/10.1214/aoms/1177706368).
5. **Budish, E. (2011)**.
   *The Combinatorial Assignment Problem: Approximate Competitive Equilibrium from Equal Incomes*.
   Journal of Political Economy, 119(6), 1061-1103.
   DOI: [10.1086/664613](https://doi.org/10.1086/664613).
