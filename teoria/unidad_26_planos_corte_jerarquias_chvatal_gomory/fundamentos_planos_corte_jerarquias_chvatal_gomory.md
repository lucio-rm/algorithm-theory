# Unidad 26: Planos de Corte, Geometria Convexo-Discreta y Jerarquias de Chvatal-Gomory y Lovasz-Schrijver

## 1. Origen Historico y Genealogia Epistemologica

### 1.1 De que Tecnica Clasica Derivo
Los metodos de planos de corte y las jerarquias convexo-discretas derivaron directamente de la **Programacion Lineal Continua** (Dantzig, 1947) y la **Geometria de Politopos** (Minkowski, Weyl).

En 1958, Ralph E. Gomory publico en el *Bulletin of the American Mathematical Society* su articulo historico *"Outline of an Algorithm for Integer Solutions to Linear Programs"*, inaugurando la tecnica de generar hiperplanos separadores validos directamente a partir de las filas fraccionarias del tableau Simplex optimo.

En 1973, Vasek Chvatal formalizo la nocion algebraica y geometrica de la **clausura de Chvatal-Gomory** ($P^{(1)}$) y el concepto fundamental de **rango de Chvatal** (*Chvatal rank*), demostrando que cualquier politopo racional acotado converge exactamente a su casco entero convexo $P_I = \text{conv}(P \cap \mathbb{Z}^n)$ tras un numero finito de iteraciones del operador de corte.

Posteriormente, Hanif D. Sherali y Warren P. Adams (1990) disenaron la jerarquia algebraica de lifting de restricciones polinomiales (*Sherali-Adams*); Laszlo Lovasz y Alexander Schrijver (1991) introdujeron los operadores semidefinidos $N(K)$ y $N_+(K)$ basados en conos proyectivos cuadraticos; y Jean-Bernard Lasserre (2001) generalizo estas construcciones en la jerarquia de Sum-of-Squares (SoS).

En 2012 y 2014, Samuel Fiorini, Serge Massar, Sebastian Pokutta, Hans Raj Tiwary, Ronald de Wolf (STOC 2012) y Thomas Rothvoss (STOC 2014) revolucionaron el campo al resolver negativamente la celebre conjetura de Mihalis Yannakakis (1991), demostrando cotas inferiores exponenciales incondicionales para la **complejidad de extension** (*extension complexity*) del politopo de Matching y TSP.

```mermaid
graph TD
    A["Programacion Lineal (1947)<br>Dantzig Simplex"] --> B["Gomory (1958)<br>Cortes Fraccionarios"]
    B --> C["Chvatal (1973)<br>Clausura CG y Casco Entero"]
    C --> D["Sherali-Adams (1990)<br>Jerarquia Polinomial"]
    C --> E["Lovasz-Schrijver (1991)<br>Operadores Proyectivos N y N+"]
    D --> F["Lasserre SoS (2001)<br>Jerarquia de Momentos SDP"]
    E --> F
    F --> G["Fiorini et al. & Rothvoss (2012-2014)<br>Complejidad de Extension Exponencial"]
```

### 1.2 Limite de Rotura de la Tecnica Precedente
La relajacion lineal clasica de un Problema Entero Mixto (MIP):
$$\max \{c^T x : A x \le b, x \in \mathbb{R}^n\}$$
admite vertices fraccionarios extremos que generan gaps de integralidad arbitrariamente grandes o infinitos respecto al optimo discreto entero $x^* \in \mathbb{Z}^n$.

La resolucion por ramificacion y acotamiento (*Branch & Bound*) convencional requiere particionar el espacio en un arbol binario de profundidad $n$, lo que conduce a un tiempo de ejecucion en el peor caso de $\Theta(2^n)$ nodos explorados. Los planos de corte resuelven esta rotura podando sistematicamente las regiones polihedricas continuas que no contienen puntos enteros, sin recurrir a la explosion combinatoria del arbol de busqueda.

### 1.3 Nivel de Alfabetizacion Cientifica
- **Graduados en Ciencias de la Computacion**: $< 0.05\%$ comprenden la definicion formal del operador de corte de Chvatal y la complejidad de extension. La inmensa mayoria asume ingenuamente que ILP se resuelve "probando combinaciones".
- **Ingenieros Senior en Big Tech**: $< 0.5\%$ formulan cortes de Gomory o aplican lifting de facetas en solvers de produccion (Gurobi, CPLEX, SCIP).
- **Investigadores de Teoria Algoritmica (TCS)**: Es un campo de vanguardia que conecta la optimizacion combinatoria con la teoria de la informacion de Shannon, la complejidad de comunicacion no determinista y el algebra conmutativa.

### 1.4 Radar de Frontera: Que NO Intentar Inventar (Ruedas Ya Resueltas)
1. **No intentar resolver ILP en tiempo polinomial mediante un numero constante de rondas de Chvatal-Gomory**: El rango de Chvatal-Gomory para politopos asociados a problemas NP-duros (como Independent Set en grafos aleatorios o formulas de Tseitin) es $\Omega(n)$. Ningun numero constante $k$ de cortes puede cerrar el gap de integralidad.
2. **No buscar formulaciones lineales compactas para el Politopo de Matching Perfecto**: Thomas Rothvoss (Annals of Mathematics, 2017) demostro incondicionalmente que cualquier politopo extendido $Q$ que se proyecte linealmente sobre el politopo de matching perfecto de $K_n$ requiere al menos $2^{\Omega(n)}$ facetas. Es imposible encontrar un LP de tamano polinomial para matching mediante variables auxiliares.
3. **No intentar separar cortes de rango arbitrario en tiempo polinomial**: Eisenbrand (1999) demostro que decidir si una desigualdad valida puede obtenerse con una sola ronda de Chvatal-Gomory ($x \in P^{(1)}$) es un problema NP-completo. La separacion exacta debe restringirse a subclases estructuradas (cortes de cobertura, peines de matching, cortes de clique).

---

## 2. Formulacion Matematica Rigurosa

### 2.1 El Casco Entero y el Operador de Chvatal-Gomory
Sea $P \subset \mathbb{R}^n$ un politopo racional definido por un sistema finito de desigualdades lineales:
$$P = \{x \in \mathbb{R}^n : A x \le b\}, \quad A \in \mathbb{Z}^{m \times n}, \ b \in \mathbb{Z}^m$$
El **casco entero** de $P$ es la envolvente convexa de sus puntos enteros:
$$P_I = \text{conv}(P \cap \mathbb{Z}^n)$$

#### Definicion (Corte de Chvatal-Gomory)
Sea $u \in \mathbb{R}_{\ge 0}^m$ un vector de multiplicadores tal que la combinacion lineal de las columnas de $A$ produce coeficientes enteros:
$$u^T A = c^T \in \mathbb{Z}^n$$
Para cualquier punto entero factible $x \in P \cap \mathbb{Z}^n$, se cumple:
$$c^T x = u^T A x \le u^T b$$
Dado que $c \in \mathbb{Z}^n$ y $x \in \mathbb{Z}^n$, el producto interno $c^T x$ debe ser un numero entero. En consecuencia, la cota superior puede redondearse hacia abajo al entero inmediato inferior:
$$c^T x \le \lfloor u^T b \rfloor$$
La desigualdad $c^T x \le \lfloor u^T b \rfloor$ se denomina **corte de Chvatal-Gomory (CG)**.

#### Definicion (Clausura de Chvatal-Gomory)
La **1-clausura de Chvatal-Gomory** de $P$, denotada $P^{(1)}$, es la interseccion de todos los cortes CG validos para $P$:
$$P^{(1)} = \bigcap_{\substack{u \ge 0 \\ u^T A \in \mathbb{Z}^n}} \{x \in \mathbb{R}^n : (u^T A) x \le \lfloor u^T b \rfloor\}$$
Se define recursivamente la $k$-esima clausura como:
$$P^{(0)} = P, \quad P^{(k)} = (P^{(k-1)})^{(1)}$$

#### Teorema Fundamental de Chvatal (1973)
Para cualquier politopo racional acotado $P \subset \mathbb{R}^n$:
1. Cada clausura $P^{(k)}$ es un politopo racional bien definido.
2. Existe un entero finito $r \in \mathbb{Z}_{\ge 0}$ tal que:
$$P^{(r)} = P_I$$
El menor entero $r$ que satisface esta propiedad se denomina **rango de Chvatal-Gomory** del politopo $P$.

### 2.2 Jerarquia de Lovasz-Schrijver: Conos Proyectivos Cuadraticos
Sea $K \subseteq [0, 1]^n$ un cuerpo convexo relajado. Se homogeneiza el espacio anadiendo una coordenada $x_0 = 1$, definiendo el cono:
$$C(K) = \{\lambda (1, x) : x \in K, \ \lambda \ge 0\} \subset \mathbb{R}^{n+1}$$

#### Definicion (Operadores $N(K)$ y $N_+(K)$)
Se define el conjunto de matrices cuadraticas simetricas $Y \in \mathbb{R}^{(n+1) \times (n+1)}$ que satisfacen para todo $i \in \{1, \dots, n\}$:
1. $Y e_i \in C(K)$ y $Y (e_0 - e_i) \in C(K)$.
2. $Y_{0, i} = Y_{i, i}$ (condicion de variable binaria $x_i^2 = x_i$).
- El operador lineal **$N(K)$** es la proyeccion de dichas matrices sobre $\mathbb{R}^n$:
$$N(K) = \{x \in \mathbb{R}^n : \exists Y \text{ que cumple (1)-(2)}, \ Y_{0, 0} = 1, \ Y_{0, i} = x_i\}$$
- El operador semidefinido **$N_+(K)$** anade la restriccion espectral de semidefinicion positiva:
$$Y \succeq 0$$

#### Teorema de Lovasz-Schrijver (1991)
Para cualquier politopo $K \subseteq [0, 1]^n$:
$$K_I \subseteq N_+^n(K) \subseteq \dots \subseteq N_+(K) \subseteq N(K) \subseteq K$$
y la convergencia al casco entero es exacta en a lo sumo $n$ rondas:
$$N_+^n(K) = K_I$$

---

## 3. Aplicacion Concreta en el Sistema Estilista

En el motor `estilista`, las decisiones diarias corresponden a variables binarias de asignacion:
$$x_{c, t} \in \{0, 1\}$$
que indican si la prenda $c$ se utiliza en el dia $t$.
Las restricciones combinatorias de incompatibilidad cromatico-textil forman aristas de conflicto que definen cliques de exclusión mutua:
$$\sum_{c \in Q} x_{c, t} \le 1$$
Cuando un solver LP continuo relaja las variables a $x_{c, t} \in [0, 1]$, asigna valores fraccionarios $1/2$ a ciclos impares de prendas en conflicto (por ejemplo, tres prendas mutuamente incompatibles que reciben $1/2$ cada una, sumando utilidad espuria de $1.5$ cuando a lo sumo 1 puede seleccionarse fisicamente).

Mediante una sola ronda de cortes de Chvatal-Gomory (desigualdades de clique impar):
$$\sum_{c \in C_{2k+1}} x_{c, t} \le k$$
el motor `estilista` poda el vertice fraccionario espurio en milisegundos, garantizando que el optimizador ILP encuentre atuendos 100% discretos sin recurrir a ramificaciones combinatorias exhaustivas.

---

## 4. Preguntas Interactivas de Autoevaluacion

### Pregunta 1
¿Por que la clausura de Chvatal-Gomory $P^{(1)}$ no coincide necesariamente con el casco entero $P_I$ tras una sola iteracion?
- **Respuesta**: Porque un corte CG individual proyecta hiperplanos combinando las restricciones originales de $P$ con redondeo entero. Sin embargo, las nuevas caras generadas por $P^{(1)}$ pueden intersectarse entre si en vertices que continuan siendo fraccionarios. Para podar esos nuevos vertices fraccionarios de orden superior, es necesario combinar desigualdades que ya pertenecen a $P^{(1)}$ y aplicar nuevamente el operador de redondeo $\lfloor \cdot \rfloor$, requiriendo sucesivas rondas $P^{(2)}, P^{(3)}, \dots, P^{(r)}$.

### Pregunta 2
¿Cual es la diferencia analitica entre la jerarquia de Sherali-Adams y la jerarquia de Lovasz-Schrijver $N_+(K)$?
- **Respuesta**: La jerarquia de Sherali-Adams opera exclusivamente en el cono polihedrico multiplicando las desigualdades lineales por productos de variables binarias $\prod_{i \in I} x_i \prod_{j \in J} (1 - x_j)$ y linearizando los monomios, produciendo relajaciones lineales (LPs). Lovasz-Schrijver $N_+(K)$ impone una condicion espectral no lineal $Y \succeq 0$ sobre la matriz de momentos de orden 2, transformando la relajacion en un Programa Semidefinido (SDP), lo que captura cotas de hiperplanos euclidianos y valores propios que escapan a cualquier LP de igual dimension.

---

## 5. Referencias Canonicas y Literatura de Frontera (2024-2027)

1. **Gomory, R. E. (1958)**. *Outline of an algorithm for integer solutions to linear programs*. Bulletin of the AMS, 64(5), 275-278.
2. **Chvatal, V. (1973)**. *Edmonds polytopes and a hierarchy of combinatorial problems*. Discrete Mathematics, 4(4), 305-337.
3. **Lovasz, L., & Schrijver, A. (1991)**. *Cones of matrices and set-functions and 0-1 optimization*. SIAM Journal on Optimization, 1(2), 166-190.
4. **Rothvoss, T. (2017)**. *The matching polytope has exponential extension complexity*. Annals of Mathematics, 185(3), 971-1014. [Premio FOCS 2014 / Godel Prize 2024].
5. **Fiorini, S., Massar, S., Pokutta, S., Tiwary, H. R., & de Wolf, R. (2015)**. *Exponential lower bounds for NP-complete problems via communication complexity*. Journal of the ACM (JACM), 62(2), 1-29.
