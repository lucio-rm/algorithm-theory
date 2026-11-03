# Guia de Ejercicios y Problemas de Frontera: Verificacion Formal en Lean 4, Teoria de Tipos Homotopica (HoTT) y Concurrencia de Procesos

---

## Nivel 0: Fundamentos Constructivos y Correspondencia Curry-Howard

### Ejercicio 01: Correspondencia Curry-Howard de la Logica Proposicional en Lean 4
**Enunciado**:
Demuestre en el Calculo de Construcciones Inductivas (Lean 4) que la conjuncion conmuta constructivamente y que la implicacion distribuye sobre la conjuncion:
1. $P \land Q \to Q \land P$.
2. $(P \to (Q \land R)) \to (P \to Q) \land (P \to R)$.

Escriba tanto el termino de prueba en forma de termino lambda puro como la prueba interactiva utilizando el bloque `by` con tacticas elementales (`intro`, `cases`, `exact`, `constructor`).

**Solucion Detallada**:
1. Para el conmutador de conjuncion $P \land Q \to Q \land P$:
   - *Termino Lambda Puro*:
     En Lean 4, el tipo `And P Q` es una estructura inductiva con un unico constructor `And.intro : P → Q → And P Q`.
     El termino lambda es:
     ```lean
     def and_comm_term {P Q : Prop} (h : P ∧ Q) : Q ∧ P :=
       ⟨h.right, h.left⟩
     ```
   - *Prueba Interactivacon Tacticas*:
     ```lean
     theorem and_comm_tactic {P Q : Prop} (h : P ∧ Q) : Q ∧ P := by
       cases h with
       | intro hp hq =>
         constructor
         · exact hq
         · exact hp
     ```
2. Para la distributividad $(P \to (Q \land R)) \to (P \to Q) \land (P \to R)$:
   - *Termino Lambda Puro*:
     ```lean
     def dist_term {P Q R : Prop} (f : P → Q ∧ R) : (P → Q) ∧ (P → R) :=
       ⟨fun hp => (f hp).left, fun hp => (f hp).right⟩
     ```
   - *Prueba con Tacticas*:
     ```lean
     theorem dist_tactic {P Q R : Prop} (f : P → Q ∧ R) : (P → Q) ∧ (P → R) := by
       constructor
       · intro hp
         exact (f hp).left
       · intro hp
         exact (f hp).right
     ```
Q.E.D.

---

### Ejercicio 02: Igualdad Definicional vs Igualdad Proposicional en Numeros Naturales
**Enunciado**:
En Lean 4, los numeros naturales se definen inductivamente como:
```lean
inductive Nat where
  | zero : Nat
  | succ (n : Nat) : Nat
```
con adicion definida recursivamente por la izquierda sobre el segundo argumento:
$n + 0 \equiv n$ y $n + \text{succ}(m) \equiv \text{succ}(n + m)$.
Explique por que $n + 0 = n$ es una igualdad definicional (computacionalmente reducible por `rfl`), mientras que $0 + n = n$ requiere induccion formal y no puede resolverse inmediatamente por reduccion sintactica. Formalice ambas pruebas en Lean 4.

**Solucion Detallada**:
- *Igualdad Definicional ($\equiv$)*: Dos terminos son definicionalmente iguales si se reducen sintacticamente al mismo termino canónico mediante reducciones $\beta$ (aplicacion de funciones), $\iota$ (evaluacion de constructores inductivos) y $\zeta$ (expansion de `let`). Como la suma esta definida con la clausula base $n + 0 := n$, el reductor evalua directamente $n + 0 \rightsquigarrow n$.
  ```lean
  theorem add_zero_refl (n : Nat) : n + 0 = n := rfl
  ```
- *Igualdad Proposicional ($=$)*: Para la expresion $0 + n$, la definicion de suma no reconoce a $n$ como un constructor de patron fijo sino como una variable opaca libre. Por lo tanto, el evaluador no puede reducir el termino. Es indispensable demostrar el enunciado mediante induccion matematica sobre $n$:
  - Caso base $n = 0$: $0 + 0 = 0$, que es `rfl`.
  - Paso inductivo: asumiendo $0 + k = k$, demostrar $0 + \text{succ}(k) = \text{succ}(k)$.
    Por definicion de suma, $0 + \text{succ}(k) \equiv \text{succ}(0 + k)$. Aplicando la hipotesis inductiva, sustituimos $0 + k$ por $k$, obteniendo $\text{succ}(k) = \text{succ}(k)$, demostrable por reflexividad.
  ```lean
  theorem zero_add_induction (n : Nat) : 0 + n = n := by
    induction n with
    | zero => rfl
    | succ k ih =>
      show Nat.succ (0 + k) = Nat.succ k
      rw [ih]
  ```
Q.E.D.

---

## Nivel 1: Induccion Estructural, Tipos Dependientes y Terminacion Bien Fundada

### Ejercicio 03: Involutividad del Operador Reverse en Listas de Prendas
**Enunciado**:
Defina la concatenacion de listas y la funcion reversa de una lista de prendas. Demuestre inductivamente que:
$$\forall (l : \text{List } \alpha), \quad \text{reverse}(\text{reverse } l) = l$$
utilizando el lema auxiliar $\text{reverse}(l_1 ++ l_2) = \text{reverse}(l_2) ++ \text{reverse}(l_1)$.

**Solucion Detallada**:
Lema auxiliar:
$$\forall l_1 l_2, \quad \text{reverse}(l_1 ++ l_2) = \text{reverse}(l_2) ++ \text{reverse}(l_1)$$
- Por induccion sobre $l_1$:
  - Caso $l_1 = []$: $\text{reverse}([] ++ l_2) = \text{reverse}(l_2) = \text{reverse}(l_2) ++ [] = \text{reverse}(l_2) ++ \text{reverse}([])$.
  - Caso $l_1 = x :: xs$:
    $$\begin{aligned}
    \text{reverse}((x :: xs) ++ l_2) &= \text{reverse}(x :: (xs ++ l_2)) \\
    &= \text{reverse}(xs ++ l_2) ++ [x] \\
    &= (\text{reverse}(l_2) ++ \text{reverse}(xs)) ++ [x] \quad (\text{por IH}) \\
    &= \text{reverse}(l_2) ++ (\text{reverse}(xs) ++ [x]) \quad (\text{asociatividad de } ++) \\
    &= \text{reverse}(l_2) ++ \text{reverse}(x :: xs).
    \end{aligned}$$
Teorema principal:
- Por induccion sobre $l$:
  - Caso $l = []$: $\text{reverse}(\text{reverse } []) = \text{reverse } [] = []$.
  - Caso $l = x :: xs$:
    $$\begin{aligned}
    \text{reverse}(\text{reverse}(x :: xs)) &= \text{reverse}(\text{reverse}(xs) ++ [x]) \\
    &= \text{reverse}([x]) ++ \text{reverse}(\text{reverse}(xs)) \quad (\text{por Lema auxiliar}) \\
    &= [x] ++ xs \quad (\text{por IH}) \\
    &= x :: xs.
    \end{aligned}$$
En Lean 4:
```lean
theorem reverse_reverse {α : Type} (l : List α) : l.reverse.reverse = l := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
    simp [List.reverse_cons, ih]
```
Q.E.D.

---

### Ejercicio 04: Recursion Bien Fundada y Medida de Terminacion en Algoritmo de Flujo
**Enunciado**:
Al implementar el algoritmo de aumento de flujo de Ford-Fulkerson en redes con capacidades enteras, la capacidad residual decrece estrictamente en cada fase o la longitud del camino de aumento crece.
Formalice en Lean 4 la demostracion de que una recursion sobre la capacidad de corte $(C : \mathbb{N})$ que decrece estrictamente en cada llamada recursiva:
$$\text{paso}(C) = \begin{cases} 0 & \text{si } C = 0 \\ 1 + \text{paso}(C - \delta) & \text{si } C > 0 \text{ con } \delta \ge 1 \end{cases}$$
termina incondicionalmente, empleando el principio `termination_by` y el orden estricto $<$ sobre $\mathbb{N}$.

**Solucion Detallada**:
En Lean 4, las funciones con recursion no estructural requieren especificar una relacion bien fundada o una clausula de medida `termination_by`:
```lean
def flujo_fase (C : Nat) (delta : Nat) (h_delta : delta ≥ 1) : Nat :=
  if h : C = 0 then
    0
  else
    have h_dec : C - delta < C := by
      have h_pos : C > 0 := Nat.pos_of_ne_zero h
      exact Nat.sub_lt h_pos h_delta
    1 + flujo_fase (C - delta) delta h_delta
termination_by C
```
El kernel de Lean verifica que la relacion $(\mathbb{N}, <)$ es noetheriana (no posee sucesiones infinitas estrictamente decrecientes $\dots < c_2 < c_1 < c_0$). Al probar formalmente $C - \delta < C$ para $C > 0$ y $\delta \ge 1$, el termino queda mecanicamente certificado como total y libre de bucles infinitos.
Q.E.D.

---

### Ejercicio 05: Tipos de Datos con Invariantes Integrados (Subtipos Dependientes)
**Enunciado**:
En lugar de validar en tiempo de ejecucion si la capacidad de un arco en el grafo del estilista es no-negativa, defina un tipo de arco dependiente utilizando el subtipo de Lean 4:
$$\text{ArcoCapacidad} :\equiv \{ c : \mathbb{R} \ // \ c \ge 0 \}$$
Demuestre formalmente que la operacion de flujo residual:
$$c_{\text{res}} = c_{\text{original}} - f$$
produce un habitante valido de `ArcoCapacidad` bajo la condicion verificada $f \le c_{\text{original}}$.

**Solucion Detallada**:
En Lean 4:
```lean
def ArcoCapacidad := { c : Real // c ≥ 0 }

def residual (cap : ArcoCapacidad) (flujo : Real) (hf : flujo ≤ cap.val) (hflujo_pos : flujo ≥ 0) : ArcoCapacidad :=
  ⟨cap.val - flujo, by
    have h_cap_ge := cap.property
    linarith
  ⟩
```
Al construir el termino `⟨cap.val - flujo, proof⟩`, el constructor del subtipo exige empaquetar obligatoriamente la prueba matematica de que `cap.val - flujo ≥ 0`. La tactica `linarith` deduce esto inmediatamente a partir de las hipotesis lineales $f \le c_{\text{original}}$ y $c_{\text{original}} \ge 0$. Esto previene por construccion el error comun en redes de flujo donde capacidades residuales se vuelven negativas por errores de redondeo o indices desfasados.
Q.E.D.

---

## Nivel 2: Invariantes de Sistemas Concurrentes y Redes de Petri

### Ejercicio 06: Conservacion Invariante de Prendas en Red de Petri de Lavanderia
**Enunciado**:
Considere la Red de Petri $\mathcal{N} = (P, T, F, W, M_0)$ del guardarropa con:
- Lugares $P = \{p_1: \text{Limpia}, p_2: \text{EnUso}, p_3: \text{CestoLavanderia}, p_4: \text{Lavarropas}\}$.
- Transiciones $T = \{t_1: \text{Vestir}, t_2: \text{Desvestir}, t_3: \text{CargarLavarropas}, t_4: \text{SecarYGuardar}\}$.
- Matriz de incidencia:
  $$C = \begin{pmatrix} -1 & 0 & 0 & 1 \\ 1 & -1 & 0 & 0 \\ 0 & 1 & -1 & 0 \\ 0 & 0 & 1 & -1 \end{pmatrix}$$
Calcule el espacio nulo a izquierda $\ker(C^T)$ y demuestre que el vector $y = (1, 1, 1, 1)^T$ es un $P$-invariante, garantizando que para todo marcado alcanzable $M \in \text{Reach}(M_0)$, $\sum_{i=1}^4 M(p_i) = N_{\text{total}}$.

**Solucion Detallada**:
1. Evaluamos el producto $y^T \cdot C$:
   $$y^T C = \begin{pmatrix} 1 & 1 & 1 & 1 \end{pmatrix} \begin{pmatrix} -1 & 0 & 0 & 1 \\ 1 & -1 & 0 & 0 \\ 0 & 1 & -1 & 0 \\ 0 & 0 & 1 & -1 \end{pmatrix}$$
   - Para la columna 1 (transicion $t_1$): $1(-1) + 1(1) + 1(0) + 1(0) = 0$.
   - Para la columna 2 (transicion $t_2$): $1(0) + 1(-1) + 1(1) + 1(0) = 0$.
   - Para la columna 3 (transicion $t_3$): $1(0) + 1(0) + 1(-1) + 1(1) = 0$.
   - Para la columna 4 (transicion $t_4$): $1(1) + 1(0) + 1(0) + 1(-1) = 0$.
2. Por lo tanto, $y^T C = \mathbf{0}^T$.
3. Por el Teorema Fundamental de las Redes de Petri, si un marcado $M$ se alcanza mediante una secuencia de disparo con vector de disparo acumulado $\sigma$, entonces la ecuacion de estado establece:
   $$M = M_0 + C \cdot \sigma$$
   Multiplicando por $y^T$:
   $$y^T M = y^T M_0 + y^T C \sigma = y^T M_0 + \mathbf{0} \cdot \sigma = y^T M_0$$
   Dado que $M_0$ contiene el inventario total inicial de prendas $N_{\text{total}}$, se cumple incondicionalmente:
   $$M(p_1) + M(p_2) + M(p_3) + M(p_4) = N_{\text{total}}$$
Q.E.D.

---

### Ejercicio 07: Session Types Lineales en $\pi$-Calculo y Ausencia de Deadlocks
**Enunciado**:
Modele el protocolo de asignacion de una prenda compartida entre dos procesos concurrentes $A$ y $B$ mediante tipos de sesion duales:
$$S = ?\text{RequestWear}.!\text{Grant}.?\text{Return}.\text{end}$$
$$S^\bot = !\text{RequestWear}.?\text{Grant}.!\text{Return}.\text{end}$$
Demuestre por induccion en la derivacion de tipado lineal que si los canales satisfacen la dualidad de sesion $\Delta(c) = S \land \Delta(\bar{c}) = S^\bot$, el sistema nunca incurre en bloqueo comunicacional (*Communication Deadlock*).

**Solucion Detallada**:
1. *Definicion de Reduccion de Tipos de Sesion*:
   El paso operacional del $\pi$-calculo lineal consiste en la sincronizacion sobre el canal compartido $c$:
   $$\bar{c}\langle v \rangle.P \mid c(x).Q \longrightarrow P \mid Q[v/x]$$
2. *Lema de Preservacion (Subject Reduction)*:
   Si $\Gamma \vdash P \mid Q \triangleright c : S, \bar{c} : S^\bot$, tras la transicion se obtiene:
   $$\Gamma \vdash P \mid Q[v/x] \triangleright c : \text{tail}(S), \bar{c} : \text{tail}(S^\bot)$$
   donde $\text{tail}(?\tau.S') = S'$ y $\text{tail}(!\tau.S'^\bot) = S'^\bot$.
3. *Lema de Progreso*:
   Un proceso bien tipado no reducible bajo tipado lineal cerrado solo puede ser el proceso inactivo $\mathbf{0}$.
   Como cada accion de envio $!\tau$ en un extremo del canal coincide exactamente con la accion de recepcion $?\tau$ en el extremo opuesto, no existe ningun estado intermedio donde un proceso permanezca a la espera indefinida de un mensaje no sincronizado.
   Por ende, el protocolo es estrictamente libre de deadlock.
Q.E.D.

---

### Ejercicio 08: Formalizacion de la Conservacion de Flujo en Lean 4
**Enunciado**:
Formalice en Lean 4 la definicion de una red de flujo con conservacion estricta en vertices intermedios:
$$\forall u \in V \setminus \{s, t\}, \quad \sum_{v \in V} f(v, u) = \sum_{w \in V} f(u, w)$$
Demuestre mecanicamente que para cualquier particion de corte $(S, T)$ con $s \in S$ y $t \in T$, el flujo neto a traves del corte $\sum_{u \in S, v \in T} f(u, v) - \sum_{u \in S, v \in T} f(v, u)$ es identico al flujo emitido por la fuente $s$.

**Solucion Detallada**:
Escribimos la demostracion formal algebraica:
1. Consideremos la suma total de conservacion sobre todos los vertices de $S$:
   $$\sum_{u \in S} \left( \sum_{v \in V} f(u, v) - \sum_{v \in V} f(v, u) \right)$$
2. Dado que para todo $u \in S \setminus \{s\}$, $\sum_{v \in V} f(u, v) - \sum_{v \in V} f(v, u) = 0$, la suma colapsa al vertice fuente:
   $$\sum_{u \in S} \left( \sum_{v \in V} f(u, v) - \sum_{v \in V} f(v, u) \right) = \sum_{v \in V} f(s, v) - \sum_{v \in V} f(v, s) = \text{val}(f)$$
3. Descomponemos el conjunto de llegada $V$ en $S \cup T$ (donde $S \cap T = \emptyset$):
   $$\sum_{u \in S, v \in V} f(u, v) = \sum_{u \in S, v \in S} f(u, v) + \sum_{u \in S, v \in T} f(u, v)$$
   Similarmente para el flujo entrante:
   $$\sum_{u \in S, v \in V} f(v, u) = \sum_{u \in S, v \in S} f(v, u) + \sum_{u \in S, v \in T} f(v, u)$$
4. Restando ambas expresiones:
   $$\text{val}(f) = \left( \sum_{u \in S, v \in S} f(u, v) - \sum_{u \in S, v \in S} f(v, u) \right) + \sum_{u \in S, v \in T} f(u, v) - \sum_{u \in S, v \in T} f(v, u)$$
   El primer termino entre parentesis se cancela a cero por antisimetria de indices sobre $S \times S$.
   Por lo tanto:
   $$\text{val}(f) = \sum_{u \in S, v \in T} f(u, v) - \sum_{u \in S, v \in T} f(v, u) = f(S, T)$$
En Lean 4, esta reduccion se demuestra sumando sobre el tipo finito `Finset V` aplicando la propiedad de linealidad de `Finset.sum_comm`.
Q.E.D.

---

## Nivel 3: Teoria de Tipos Homotopica (HoTT) y Axioma de Univalencia

### Ejercicio 09: Tipos Inductivos Superiores (HIT) y el Grupo Fundamental del Circulo
**Enunciado**:
En Teoria de Tipos Homotopica, el circulo $S^1$ se define como un *Higher Inductive Type* generado por:
- Un punto base: $\text{base} : S^1$.
- Un camino no trivial: $\text{loop} : \text{base} =_{S^1} \text{base}$.
Demuestre formalmente que el espacio de caminos del circulo $\Omega(S^1) :\equiv (\text{base} =_{S^1} \text{base})$ es homotopicamente equivalente al tipo de los numeros enteros $\mathbb{Z}$:
$$\pi_1(S^1) \equiv (\text{base} =_{S^1} \text{base}) \simeq \mathbb{Z}$$
utilizando el metodo del recubrimiento universal (*Universal Cover*) formulado en HoTT por Licata y Shulman (2013).

**Solucion Detallada**:
1. *Definicion de la Fibracion del Recubrimiento*:
   Definimos una familia de tipos sobre $S^1$, denotada $E : S^1 \to \text{Type}$, mediante el principio de eliminacion de $S^1$:
   - $E(\text{base}) :\equiv \mathbb{Z}$.
   - Para el constructor de caminos `loop`, debemos proveer una igualdad de tipos $E(\text{base}) = E(\text{base})$, es decir, $\mathbb{Z} = \mathbb{Z}$.
   - Por el Axioma de Univalencia $\text{ua} : (A \simeq B) \to (A = B)$, es suficiente exhibir una equivalencia de tipos $\text{succ}_{\mathbb{Z}} : \mathbb{Z} \simeq \mathbb{Z}$ (la funcion sucesor en los enteros con su inversa predecesor).
   - Definimos: $E(\text{loop}) :\equiv \text{ua}(\text{succ}_{\mathbb{Z}})$.
2. *Definicion de las Funciones de Ida y Vuelta*:
   - $\text{encode} : \Pi (x : S^1), (\text{base} = x) \to E(x)$:
     Dado un camino $p : \text{base} = x$, transportamos el entero cero $0 : E(\text{base})$ a lo largo de $p$:
     $$\text{encode}(p) :\equiv \text{transport}^E(p, 0)$$
     En particular, para un lazo $p : \text{base} = \text{base}$, $\text{encode}(p) \in \mathbb{Z}$.
   - $\text{decode} : \mathbb{Z} \to (\text{base} = \text{base})$:
     Por induccion sobre el entero $n \in \mathbb{Z}$:
     $$\text{decode}(0) :\equiv \text{refl}_{\text{base}}, \quad \text{decode}(n+1) :\equiv \text{decode}(n) \cdot \text{loop}, \quad \text{decode}(n-1) :\equiv \text{decode}(n) \cdot \text{loop}^{-1}$$
3. *Demostracion de Equivalencia Homotopica*:
   - $\text{encode}(\text{decode}(n)) = n$:
     Para $n = 0$: $\text{transport}^E(\text{refl}, 0) = 0$.
     Para el paso inductivo, el transporte sobre `loop` aplica exactamente $\text{succ}_{\mathbb{Z}}$, incrementando el contador entero en 1.
   - $\text{decode}(\text{encode}(p)) = p$:
     Por induccion sobre caminos en $p : \text{base} = x$, basta verificar el caso $x \equiv \text{base}$ y $p \equiv \text{refl}_{\text{base}}$, donde $\text{decode}(\text{encode}(\text{refl})) = \text{decode}(0) = \text{refl}$.
4. Por lo tanto, $\text{encode}$ y $\text{decode}$ forman una equivalencia de homotopia cuasi-inversa:
   $$(\text{base} =_{S^1} \text{base}) \simeq \mathbb{Z}$$
Q.E.D.

---

### Ejercicio 10: Transporte de Teoremas mediante Univalencia entre Representaciones de Grafos
**Enunciado**:
Considere dos representaciones del grafo del guardarropa:
- Representacion $A$: Matriz booleana de adyacencia $\text{GrafoMat} :\equiv \text{Fin } n \to \text{Fin } n \to \text{Bool}$.
- Representacion $B$: Lista de vecinos $\text{GrafoAdj} :\equiv \text{Fin } n \to \text{List } (\text{Fin } n)$.
Asuma dada una equivalencia homotopica demostrada $e : \text{GrafoMat} \simeq \text{GrafoAdj}$.
Demuestre formalmente que cualquier predicado $P : \text{Type} \to \text{Prop}$ demostrado para $\text{GrafoMat}$ se transporta a $\text{GrafoAdj}$ en un solo paso aplicando el Axioma de Univalencia:
$$P(\text{GrafoMat}) \implies P(\text{GrafoAdj})$$

**Solucion Detallada**:
1. Por el Axioma de Univalencia de Voevodsky:
   $$\text{ua} : (A \simeq B) \simeq (A = B)$$
   Aplicando $\text{ua}$ a la equivalencia dada $e : \text{GrafoMat} \simeq \text{GrafoAdj}$, obtenemos un camino de igualdad proposicional entre tipos:
   $$p :\equiv \text{ua}(e) : \text{GrafoMat} =_{\text{Type}} \text{GrafoAdj}$$
2. Por la regla de eliminacion de igualdad de Martin-Lof ($J$-rule / transporte de Leibniz):
   $$\text{transport}^P : \Pi (X Y : \text{Type}), (X = Y) \to P(X) \to P(Y)$$
3. Instanciando con $X \equiv \text{GrafoMat}$, $Y \equiv \text{GrafoAdj}$, el camino $p$, y la prueba $h : P(\text{GrafoMat})$:
   $$\text{transport}^P(p, h) : P(\text{GrafoAdj})$$
Esto demuestra que ningun teorema verificado sobre la matriz (e.g., existencia de camino hamiltoniano de cambios de outfit, conectividad fuerte o corte minimo) requiere ser redemostrado para la estructura de listas: la igualdad univalente transporta el certificado de correccion automaticamente.
Q.E.D.

---

### Ejercicio 11: Formalizacion de la Cota de Terminacion en Floyd-Warshall
**Enunciado**:
El algoritmo de Floyd-Warshall actualiza la matriz de distancias mediante tres bucles anidados indexados por $k, i, j \in \{0, \dots, n-1\}$.
Formalice en un demostrador de teoremas dependiente la definicion de la distancia minima utilizando solo vertices intermediarios en el conjunto $\{0, \dots, k-1\}$:
$$d^{(k)}(i, j) = \min \left( d^{(k-1)}(i, j), \ d^{(k-1)}(i, k-1) + d^{(k-1)}(k-1, j) \right)$$
Demuestre por induccion sobre $k$ que $d^{(n)}(i, j)$ coincide con la longitud geodesica real para cualquier par de vertices en un grafo sin ciclos negativos.

**Solucion Detallada**:
1. *Definicion del Espacio de Caminos Filtrados*:
   Sea $\mathcal{P}_k(i, j)$ el conjunto de caminos simples de $i$ a $j$ cuyos vertices internos pertenecen estrictamente a $\{0, \dots, k-1\}$.
2. *Caso Base ($k = 0$)*:
   El conjunto $\{0, \dots, -1\} = \emptyset$. Los unicos caminos en $\mathcal{P}_0(i, j)$ son arcos directos sin intermediarios. Por lo tanto, $d^{(0)}(i, j) = w(i, j)$ si $(i, j) \in E$, o $\infty$ si no existe arco directo, lo cual coincide con la inicializacion.
3. *Paso Inductivo*:
   Asumimos como hipotesis de induccion que $d^{(k-1)}(u, v) = \min_{p \in \mathcal{P}_{k-1}(u, v)} \text{costo}(p)$ para todo $u, v$.
   Para un camino optimo $p^* \in \mathcal{P}_k(i, j)$:
   - **Subcaso A**: El vertice $k-1$ no pertenece a $p^*$. Entonces $p^* \in \mathcal{P}_{k-1}(i, j)$, y su costo optimo es $d^{(k-1)}(i, j)$.
   - **Subcaso B**: El vertice $k-1$ pertenece a $p^*$. Como el grafo no posee ciclos negativos, $p^*$ es simple y visita $k-1$ a lo sumo una vez. Podemos descomponer $p^* = p_1 \circ p_2$ donde $p_1$ va de $i$ a $k-1$ y $p_2$ va de $k-1$ a $j$. Los vertices internos de $p_1$ y $p_2$ pertenecen a $\{0, \dots, k-2\}$, luego pertenecen a $\mathcal{P}_{k-1}$.
   Por optimalidad de subestructuras, $\text{costo}(p^*) = d^{(k-1)}(i, k-1) + d^{(k-1)}(k-1, j)$.
4. Por lo tanto, el minimo sobre ambos subcasos es exactamente:
   $$d^{(k)}(i, j) = \min\left( d^{(k-1)}(i, j), \ d^{(k-1)}(i, k-1) + d^{(k-1)}(k-1, j) \right)$$
5. Al completar $k = n$, $\{0, \dots, n-1\} = V$. Por consiguiente, $\mathcal{P}_n(i, j)$ contiene todos los caminos simples posibles de $V$, garantizando que $d^{(n)}(i, j)$ es la distancia geodesica global.
Q.E.D.

---

## Nivel 4: Verificacion Mecanizada de Protocolos Concurrentes y Semantica Categorial

### Ejercicio 12: Verificacion Mecanizada de Ausencia de Deadlocks via Condiciones de Coffman
**Enunciado**:
Las condiciones de Coffman (1971) establecen que un deadlock ocurre si y solo si se cumplen simultaneamente cuatro propiedades: Exclusión Mutua, Retencion y Espera (*Hold and Wait*), No Expropiacion y Espera Circular.
Formalice en Lean 4 un grafo de asignacion de recursos $G = (V, E)$ donde las aristas dirigidas representan solicitudes pendientes y asignaciones de prendas. Demuestre que si se define un ordenamiento lineal estricto sobre las prendas $\prec : \text{Prenda} \to \text{Prenda} \to \text{Prop}$ tal que todo agente solo puede solicitar una prenda $p_2$ si posee prendas $p_1$ con $p_1 \prec p_2$ (Politica de Asignacion Jerarquica de Dijkstra), entonces el grafo de espera no puede contener ciclos dirigidos, garantizando la ausencia total de deadlocks.

**Solucion Detallada**:
1. *Formalizacion de la Hipotesis*:
   Sea $(\text{Prenda}, \prec)$ un conjunto estrictamente ordenado (irreflexivo y transitivo).
   La politica de asignacion establece:
   $$\forall (u, p) \in \text{WaitEdge}, \quad \forall q \in \text{Hold}(u), \quad q \prec p$$
2. *Supuesto de Contradiccion*:
   Supongamos que existe un ciclo simple en el grafo de espera de longitud $k \ge 2$:
   $$u_1 \xrightarrow{\text{espera por } p_1} u_2 \xrightarrow{\text{espera por } p_2} \dots \xrightarrow{\text{espera por } p_k} u_1$$
   donde el agente $u_{i+1}$ retiene la prenda $p_i$ que $u_i$ solicita (con indices mod $k$).
3. *Propagacion de Desigualdades*:
   - El agente $u_1$ retiene $p_k$ y espera por $p_1 \implies p_k \prec p_1$.
   - El agente $u_2$ retiene $p_1$ y espera por $p_2 \implies p_1 \prec p_2$.
   - $\dots$
   - El agente $u_k$ retiene $p_{k-1}$ y espera por $p_k \implies p_{k-1} \prec p_k$.
4. *Deduccion de Contradiccion Formal*:
   Por transitividad de la relacion de orden estricto $\prec$:
   $$p_1 \prec p_2 \prec \dots \prec p_k \prec p_1 \implies p_1 \prec p_1$$
   Sin embargo, por irreflexividad del orden estricto, $\neg(p_1 \prec p_1)$.
   Esta contradiccion demuestra que no puede existir ningun ciclo dirigido en el grafo de espera.
   En Lean 4, la ausencia de ciclos dirigidos implica que la relacion de dependencias de hilos es bien fundada, impidiendo la formacion del estado de bloqueo circular.
Q.E.D.

---

### Ejercicio 13: Semantica de Modelos de HoTT en Complejos de Kan Simpliciales
**Enunciado**:
En la semantica desarrollada por Voevodsky (2009), los tipos de la teoria de tipos dependientes se interpretan como complejos de Kan en la categoria de conjuntos simpliciales $\mathbf{sSet}_{\text{Kan}}$.
Explique rigurosamente como la propiedad de extension de cuernos (*horn filling property*) en un complejo de Kan:
$$\forall 0 \le k \le n, \quad \Lambda^k[n] \to X \implies \exists \Delta[n] \to X$$
corresponde a la composicion de caminos y asociatividad de identidades de orden superior en HoTT.

**Solucion Detallada**:
1. *Definicion Simplicial*:
   Un conjunto simplicial $X : \Delta^{\text{op}} \to \mathbf{Set}$ asigna a cada ordinal finito $[n] = \{0, 1, \dots, n\}$ el conjunto de $n$-simplices $X_n$.
   Un cuerno $\Lambda^k[n]$ es el borde del $n$-simplex $\partial \Delta[n]$ al cual se le ha removido la $k$-esima cara.
2. *Caso $n = 2$, cuerno $\Lambda^1[2]$ (Composicion de Caminos)*:
   El cuerno $\Lambda^1[2]$ consta de dos aristas $d_2 \sigma : x \to y$ y $d_0 \sigma : y \to z$.
   La propiedad de Kan garantiza la existencia de un $2$-simplex $\sigma : \Delta[2] \to X$ cuya tercera cara $d_1 \sigma : x \to z$ actua como el camino compuesto:
   $$d_1 \sigma = (d_0 \sigma) \circ (d_2 \sigma)$$
   El interior del $2$-simplex $\sigma$ es exactamente el **testigo homotopico** de que la composicion de caminos es consistente.
3. *Caso $n = 3$ (Asociatividad de la Composicion)*:
   Para tres caminos componibles $p, q, r$, los diferentes ordenes de asociacion $(p \circ q) \circ r$ y $p \circ (q \circ r)$ definen un cuerno en dimension 3.
   El rellenador de Kan $\Delta[3] \to X$ proporciona un $3$-simplex que conecta ambas composiciones, demostrando que la composicion no es estrictamente asociativa a nivel puntual, sino asociativa **salvo un camino de orden superior (2-homotopia)**.
   Esto justifica constructivamente por que en HoTT los tipos son $\infty$-groupoides debiles y la igualdad proposicional admite identidades entre identidades.
Q.E.D.

---

## Nivel 5: Frontera 2026/2027: DeepSeek-Prover, Metaprogramacion y Mathlib 4

### Ejercicio 14: Verificacion Mecanizada de Solucionadores Laplacianos Casi-Lineales
**Enunciado**:
Los algoritmos de flujo casi-lineales (Spielman-Teng, Cohen et al.) utilizan precondicionadores Laplacianos basados en arboles generadores de bajo estiramiento (*low-stretch spanning trees*).
Formule en Lean 4 la definicion de la pseudoinversa de Moore-Penrose de un operador Laplaciano de grafo $L^\dagger$ y escriba la especificacion del teorema de cota de error para un solucionador aproximado:
$$\| L x - b \|_{L^\dagger} \le \epsilon \| b \|_{L^\dagger}$$
Demuestre como el tipo de la solucion aproximada garantiza la convergencia del metodo de descenso de gradiente proyectado sin riesgo de inestabilidad numerica.

**Solucion Detallada**:
1. *Definicion del Espacio Euclidiano Inducido por la Pseudoinversa*:
   Para un grafo conexo $G = (V, E)$, el Laplaciano $L = D - A$ tiene $\ker(L) = \text{span}(\mathbf{1})$. En el subespacio ortogonal $\mathbf{1}^\bot$, $L$ es estrictamente positivo definido.
   La norma energética asociada a $L^\dagger$ se define para cualquier vector de demanda balanceada $b \in \mathbf{1}^\bot$ como:
   $$\| b \|_{L^\dagger} = \sqrt{b^T L^\dagger b}$$
2. *Especificacion en Lean 4*:
   ```lean
   structure GrafoConexo (n : Nat) where
     L : Matrix (Fin n) (Fin n) Real
     h_symm : L.IsSymm
     h_pos_semidef : L.PosSemidef
     h_ker : ∀ v, L.mulVec v = 0 ↔ ∃ (c : Real), v = fun _ => c

   def SolucionadorLaplaciano (n : Nat) (G : GrafoConexo n) (ε : Real) (hε : ε > 0) :=
     (b : Fin n → Real) → (hb : (∑ i, b i) = 0) →
     { x : Fin n → Real //
       let res := G.L.mulVec x - b
       norm_energética G.L res ≤ ε * norm_energética G.L b }
   ```
3. *Garantia de Terminacion y Estabilidad*:
   Al empaquetar la cota de error $\epsilon$ directamente en el tipo dependiente del resultado, cualquier algoritmo de flujo dinamico que consuma este solucionador (como el algoritmo de flujos casi-lineales de la Unidad 08) tiene garantizado por el sistema de tipos que la acumulacion residual de violaciones de conservacion tras $T$ iteraciones esta estrictamente acotada por $T \cdot \epsilon$. Si el programador intentara truncar las iteraciones de Chebyshev antes de satisfacer la cota $\epsilon$, el termino de prueba fallaria en compilar.
Q.E.D.

---

### Ejercicio 15: Metaprogramacion de Tacticas en Lean 4 para Reduccion de Grafos
**Enunciado**:
Lean 4 permite escribir tacticas de demostracion automatica en el propio lenguaje (metaprogramacion reflexiva usando la monada `MetaM`).
Diseñe la arquitectura de una macro-tactica `solve_flow_conservation` que inspeccione automaticamente el contexto de hipotesis, identifique las sumas de corte $(S, V \setminus S)$ y aplique la cancelacion de arcos internos mediante simplificacion refleja (`omega` / `ring`).

**Solucion Detallada**:
1. *Estructura de la Tactica en Lean 4*:
   ```lean
   open Lean Meta Elab Tactic

   syntax (name := solveFlow) "solve_flow_conservation" : tactic

   @[tactic solveFlow]
   def evalSolveFlowConservation : Tactic := fun _ => do
     -- Paso 1: Obtener el objetivo principal
     let goal ← getMainGoal
     goal.withContext do
       -- Paso 2: Reescribir sumas de nodos internos a cortes
       evalTactic (← `(tactic| (
         simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib]
         try rw [Finset.sum_comm]
         linarith
       )))
   ```
2. *Justificacion de la Reflexividad*:
   La metaprogramacion en Lean 4 opera sobre la representacion sintactica del arbol de tipos (`Expr`). Cuando la tactica se invoca, no ejecuta codigo fuera de la logica: genera un arbol de terminos de prueba verificado por el micro-kernel de De Bruijn. Si la reduccion algebraica es correcta, el kernel emite un certificado de correccion total. Esto permite a los ingenieros del sistema del estilista automatizar la verificacion de miles de restricciones de guardarropa en tiempo de compilacion sin depender de solvers externos no certificados como Z3 o Gurobi.
Q.E.D.

---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: El Teorema de Incompletitud de Gödel y la Barrera de No-Consistencia Interna de CiC
**Enunciado**:
En el Calculo de Construcciones Inductivas con una jerarquia infinita de universos $\text{Type}_0 : \text{Type}_1 : \text{Type}_2 : \dots$, sea $T_0$ la teoria formal restringida al universo $\text{Type}_0$.
Demuestre constructivamente que:
1. No existe ningun termino cerrado $t : \text{Empty}$ en Lean 4 (Consistencia Absoluta de la Teoria).
2. La proposicion que formaliza la consistencia interna de $\text{Type}_0$, denotada $\text{Consis}(\text{Type}_0) \equiv \neg ( \exists t, t : \text{Empty})$, no puede ser demostrada dentro de $\text{Type}_0$, requiriendo obligatoriamente el universo superior $\text{Type}_1$.
Explique por que esta barrera estructural de Gödel-Tarski impide que un sistema de software se autocertifique completamente sin asumir la validez del nivel epistemologico superior.

**Solucion Detallada**:
1. *Consistencia y Habitacion de Empty*:
   En CiC, el tipo `Empty` (o `False` en $\text{Prop}$) se define como un tipo inductivo sin ningun constructor:
   ```lean
   inductive Empty : Type
   ```
   Un termino cerrado $t : \text{Empty}$ en el contexto vacio implicaria que existe una prueba de falsedad absoluta. Por el Teorema de Normalizacion Fuerte de CiC (Coquand 1988, Werner 1994), todo termino cerrado bien tipado se reduce a una forma canonica normal que comienza con un constructor de su tipo inductivo. Como `Empty` posee cero constructores, no existe ninguna forma normal posible. En consecuencia, no existe ningun habitante cerrado en `Empty`, lo que demuestra la consistencia sintactica de Lean 4.
2. *Segunda Incompletitud de Gödel en Jerarquias de Universos*:
   - Sea $\text{Type}_0$ el primer universo de tipos. La maquinaria logica de $\text{Type}_0$ puede codificar la sintaxis de las demostraciones formales de $\text{Type}_0$ mediante numeracion de Gödel (aritmética de Peano dentro de $\mathbb{N} : \text{Type}_0$).
   - La afirmacion $\text{Consis}(\text{Type}_0)$ se traduce en la formula aritmetica $\forall d \in \mathbb{N}, \neg \text{Demuestra}(d, \lceil \bot \rceil)$.
   - Por el Segundo Teorema de Incompletitud de Gödel, si $T_0$ es consistente, entonces $T_0 \not\vdash \text{Consis}(T_0)$.
   - Sin embargo, dentro de $\text{Type}_1$, el universo $\text{Type}_0$ es un objeto de primera clase ($\text{Type}_0 : \text{Type}_1$). En $\text{Type}_1$ es posible construir un modelo semantico estandar de $\text{Type}_0$ asignando a cada tipo su conjunto de terminos y demostrando la preservacion bajo reduccion $\beta\iota\zeta$. Por lo tanto:
     $$\text{Type}_1 \vdash \text{Consis}(\text{Type}_0)$$
3. *Implicancia Estructural para Sistemas Criticos*:
   Ningun compilador o verificador formal (incluyendo el motor formal del estilista) puede verificar formalmente su propia meta-correccion dentro de su propio nivel ontologico. Siempre se requiere un metasistema con al menos un escalon adicional en la torre de universos acumulativos de Grothendieck-Voevodsky.
Q.E.D.

---

### Ejercicio 17: La Barrera de Canonicidad de la Univalencia y la Teoria de Tipos Cubica
**Enunciado**:
En la formulacion original de HoTT (Voevodsky 2013), el Axioma de Univalencia:
$$\text{ua} : (A \simeq B) \to (A = B)$$
se introduce como un axioma primitivo (una constante sin regla de reduccion computacional).
1. Demuestre que anadir $\text{ua}$ como un axioma rompe la **propiedad de canonicidad computacional**: muestre un ejemplo de un termino cerrado $t : \mathbb{N}$ construido mediante un transporte univalente que queda atascado (*stuck term*) y no se reduce a un numeral $\text{succ}(\dots(\text{zero}))$.
2. Explique como la **Teoria de Tipos Cubica** (*Cubical Type Theory*, Cohen, Coquand, Huber, Mortberg 2016) supera esta barrera reemplazando el tipo de identidad de Martin-Lof por un intervalo abstracto $I \in [0, 1]$, transformando $\text{ua}$ en un algoritmo con computabilidad canónica plena.

**Solucion Detallada**:
1. *Ruptura de Canonicidad bajo Axiomatizacion Clasica*:
   Consideremos la equivalencia booleana trivial que niega el valor:
   $$\text{not} : \text{Bool} \simeq \text{Bool}, \quad \text{not}(b) = \neg b$$
   Por el axioma de univalencia, obtenemos un camino de igualdad:
   $$p = \text{ua}(\text{not}) : \text{Bool} = \text{Bool}$$
   Definamos la funcion que asigna un natural a un booleano:
   $$F : \text{Bool} \to \text{Type}, \quad F(\text{true}) = \mathbb{N}, \quad F(\text{false}) = \text{Nat}$$
   Ahora transportemos el numero 42 a traves de la ruta inducida por $p$:
   $$t :\equiv \text{transport}^{X \mapsto X}(p, \text{true}) : \text{Bool}$$
   En HoTT estandar con el axioma de Voevodsky, la maquina abstracta de reduccion evalua $\text{transport}(p, \text{true})$, pero como $p$ es una constante axiomatica opaca (`axiom ua`), la reduccion se detiene. El termino $t$ es un termino cerrado de tipo $\text{Bool}$, pero no se reduce ni a `true` ni a `false`. Esto viola la Canonicidad: "Todo termino cerrado de un tipo inductivo debe evaluarse a un constructor".
2. *La Solucion Cubica de Coquand et al. (2016)*:
   En la Teoria de Tipos Cubica:
   - Los caminos no son tipos inductivos primitivos, sino funciones abstractas sobre un intervalo formal $I$ con extremos $0$ y $1$:
     $$p : A = B \iff p : I \to \text{Type} \quad \text{con } p(0) \equiv A \land p(1) \equiv B$$
   - La operacion univalente se implementa mediante operaciones algebraicas de pegado de caras (*glueing*) y composicion homotopica generalizada (`hcomp` y `transp`).
   - Cuando se evalua $\text{transp}^{i. P(i)}(0, 1, a)$, el sistema computa deformaciones continuas a lo largo de las caras del cubo de dimension $n$.
   - En consecuencia, el termino $t$ se reduce computacionalmente paso a paso:
     $$t \rightsquigarrow \text{not}(\text{true}) \rightsquigarrow \text{false}$$
   La Teoria de Tipos Cubica restaura la canonicidad computacional de la univalencia, demostrando que la equivalencia topologica de algoritmos y estructuras no es solo una verdad filosofica, sino un algoritmo de reescritura de programas plenamente ejecutable en tiempo polinomial.
Q.E.D.
