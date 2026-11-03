# Fundamentos de Topologia Algebraica Aplicada, Homologia Persistente y TDA

> **Catedra de Teoria y Diseno de Algoritmos Avanzados**  
> **Unidad 24**: Analisis Topologico de Datos (TDA), Complejos de Vietoris-Rips, Homologia Persistente, Estabilidad de Bottleneck y Laplaciano de Hodge.  
> **Destinatario**: Lucio Romero Mascaro  
> **Horizonte Temporal**: 1895 (Poincaré) — 2002 (Edelsbrunner, Letscher, Zomorodian) — 2024–2027 (Carlsson, Chazal, Lesnick, Wei).

---

## 1. Genesis Historica y Ruptura Epistemologica

### 1.1 El Paradigma Clasico y la Tirania de las Metricas Locales
En el aprendizaje automatico y el analisis geometrico tradicional del siglo XX (Pearson 1901 PCA, Tenenbaum 2000 Isomap, Roweis 2000 LLE):
1. **Sensibilidad a Deformaciones Continuas**: La distancia euclidiana $\|x - y\|_2$ o geodesica es extremadamente sensible a estiramientos, rotaciones y ruido en los datos.
2. **Dependencia de la Escala $\epsilon$**: La conectividad de un grafo de vecindad depende criticamente de un umbral rigido $\epsilon$:
   - Si $\epsilon$ es muy pequeno, los datos se perciben como un conjunto totalmente disconexo de puntos aislados ($\beta_0 = n$).
   - Si $\epsilon$ es muy grande, todo se fusiona en un unico bloque simplicial trivial ($\beta_0 = 1, \beta_k = 0$).

La geometria diferencial tradicional requiere variedades diferenciables suaves ($C^\infty$) provistas de tensores metricos de Riemann, lo que resulta inaplicable a nubes de puntos combinatorias ruidosas.

### 1.2 La Ruptura de Edelsbrunner, Letscher y Zomorodian: Homologia Persistente (2002)
Herbert Edelsbrunner, David Letscher y Afra Zomorodian (DCG 2002) y Gunnar Carlsson (Stanford, 2009) protagonizaron una de las mayores rupturas matematicas de la computacion moderna:
> **Principio de Filtracion y Persistencia**:
> En lugar de elegir una escala arbitraria $\epsilon$, se filtran los datos a lo largo de **todas las escalas espaciales simultaneamente** $\epsilon \in [0, \infty)$, construyendo una familia anidada de complejos simpliciales:
> $$\emptyset = K_0 \subseteq K_1 \subseteq K_2 \subseteq \dots \subseteq K_m = K.$$
>
> La topologia algebraica mide que caracteristicas topologicas (componentes conexas en dimension 0, ciclos o bucles en dimension 1, cavidades o vacios en dimension 2) nacen (Birth) y mueren (Death) a medida que la escala $\epsilon$ crece.

Las caracteristicas topologicas con un intervalo de vida largo $(\text{death} - \text{birth} \gg 0)$ corresponden a la verdadera forma intrinseca del espacio subyacente; aquellas con vida efimera corresponden al ruido muestral.

### 1.3 La Frontera Contemporanea (2020 — 2027)
- **Persistencia Multiparametrica (Multiparameter Persistence, Lesnick & Wright 2015–2024)**: Filtrar simultaneamente por escala espacial $\epsilon$ y densidad o temperatura $\delta$, operando sobre modulos graduados en $\mathbb{Z}^2$.
- **Laplacianos Persistentes y Teoria de Hodge Combinatoria (Persistent Laplacians, Wang & Wei, 2020–2025)**: Combinar la homologia persistente con la geometria espectral para capturar armónicos discretos no nulos y curvatura topologica.
- **Topological Deep Learning (Bodnar et al., ICML 2021–2026)**: Redes neuronales simpliciales y celulares que operan sobre complejos de cadenas algebraicas respetando invariantes homeomorficos.

---

## 2. Formalizacion Matematica Rigurosa

### 2.1 Simplex, Complejos Simpliciales y Complejo de Vietoris-Rips
Un **$k$-simplex** $\sigma = [v_0, v_1, \dots, v_k]$ es la envolvente convexa de $k+1$ vertices afinmente independientes en $\mathbb{R}^d$.
- 0-simplex: vertice.
- 1-simplex: arista.
- 2-simplex: triangulo solido.
- 3-simplex: tetraedro solido.

Un **complejo simplicial abstracto** $K$ sobre un conjunto de vertices $V$ es una coleccion de subconjuntos finitos de $V$ tal que:
1. Si $v \in V$, entonces $\{v\} \in K$.
2. Si $\sigma \in K$ y $\tau \subseteq \sigma$, entonces $\tau \in K$ (cerrado bajo subconjuntos/caras).

#### Complejo de Vietoris-Rips:
Dada una nube de puntos finita $X \subset \mathbb{R}^d$ provista de una metrica $d$, el **Complejo de Vietoris-Rips** de radio $\epsilon \ge 0$, denotado $\text{VR}(X, \epsilon)$, se define como:
$$\text{VR}(X, \epsilon) = \left\{ \sigma \subseteq X : \text{diam}(\sigma) = \max_{u, v \in \sigma} d(u, v) \le 2\epsilon \right\}.$$
Un $k$-simplex pertenece a $\text{VR}(X, \epsilon)$ si y solo si todas sus aristas tienen longitud a lo sumo $2\epsilon$ (es el complejo de cliques del grafo $\epsilon$-vecino).

### 2.2 Complejos de Cadenas, Operador Borde y Grupos de Homologia Simplicial
Sea $\mathbb{F}$ un cuerpo (tipicamente $\mathbb{F}_2 = \mathbb{Z} / 2\mathbb{Z}$).
El espacio vectorial de **$k$-cadenas** $C_k(K)$ es el espacio vectorial formal generado por los $k$-simplices de $K$:
$$C_k(K) = \left\{ \sum_{i} c_i \sigma_i : c_i \in \mathbb{F}, \; \sigma_i \in K^{(k)} \right\}.$$

El **operador de borde (boundary operator)** $\partial_k: C_k(K) \to C_{k-1}(K)$ se define linealmente sobre cada simplex orientado como:
$$\partial_k [v_0, v_1, \dots, v_k] = \sum_{i=0}^k (-1)^i [v_0, \dots, \hat{v}_i, \dots, v_k],$$
donde $\hat{v}_i$ indica la omision del vertice $i$.

#### Teorema Cardinal del Borde ($\partial \circ \partial = 0$):
$$\partial_{k-1} \circ \partial_k = 0, \quad \forall k \ge 1.$$

#### Definicion de Ciclos, Bordes y Grupos de Homologia:
- Espacio vectorial de **$k$-ciclos**: $Z_k(K) = \ker(\partial_k) = \{ c \in C_k : \partial_k c = 0 \}$.
- Espacio vectorial de **$k$-bordes**: $B_k(K) = \text{im}(\partial_{k+1}) = \{ \partial_{k+1} d : d \in C_{k+1} \}$.

Dado que $\partial \circ \partial = 0$, se tiene que $B_k(K) \subseteq Z_k(K)$ (todo borde es trivialmente un ciclo sin frontera).
El **$k$-esimo grupo de homologia simplicial** es el espacio vectorial cociente:
$$H_k(K) = \frac{Z_k(K)}{B_k(K)} = \frac{\ker(\partial_k)}{\text{im}(\partial_{k+1})}.$$
La dimension de este espacio vectorial es el **$k$-esimo numero de Betti**:
$$\beta_k(K) = \dim_{\mathbb{F}} H_k(K).$$
- $\beta_0$: Numero de componentes conexas disjuntas.
- $\beta_1$: Numero de agujeros independientes (ciclos 1D no rellenados).
- $\beta_2$: Numero de cavidades o vacios tridimensionales (como el interior hueco de una esfera).

### 2.3 Filtraciones y Modulos de Homologia Persistente
Una **filtracion** de un complejo simplicial $K$ es una secuencia anidada de subcomplejos indexada por $\mathbb{R}$:
$$K_0 \subseteq K_1 \subseteq K_2 \subseteq \dots \subseteq K_m = K.$$
Para cada inclusion de subcomplejos $i: K_a \hookrightarrow K_b$ ($a \le b$), el functor de homologia induce un homomorfismo lineal en los grupos de homologia:
$$f_k^{a, b}: H_k(K_a) \to H_k(K_b).$$

El **grupo de homologia persistente** $H_k^{a, b}$ es la imagen de este mapa inducido:
$$H_k^{a, b} = \text{im}(f_k^{a, b}) = \frac{Z_k(K_a)}{B_k(K_b) \cap Z_k(K_a)}.$$
Sus elementos son las clases de homologia que **nacieron en o antes del paso $a$ y que todavia sobreviven en el paso $b$**.

#### Teorema Fundamental de Descomposicion en Intervalos (Zomorodian & Carlsson, 2005):
Todo modulo de homologia persistente 1D finitamente generado sobre un cuerpo $\mathbb{F}$ se descompone de forma unica en una suma directa de modulos de intervalos indecomposibles:
$$H_*(K) \cong \bigoplus_{j=1}^N \mathbb{I}_{[b_j, d_j)},$$
donde cada par $(b_j, d_j)$ representa el tiempo de nacimiento (birth) y muerte (death) de un invariante topologico.
La coleccion multiconjunto de pares $\{(b_j, d_j)\}$ se denomina **Diagrama de Persistencia (Persistence Diagram)** o **Codigo de Barras (Barcode)**.

---

## 3. Alfabetizacion Cientifica y Radar de Frontera

### 3.1 Estimacion del Porcentaje de Dominio Profesional
- **Graduados en Ciencias de la Computacion**: $< 0.01\%$. La homologia simplicial y la persistencia son temas exclusivos de programas avanzados de posgrado en topologia algebraica computacional.
- **Senior ML Engineers**: $< 0.1\%$. Aplican UMAP o t-SNE de forma puramente heuristica sin comprender los invariantes topologicos subyacentes ni la estabilidad homotopica.
- **Investigadores Doctorales en TCS / Topologia Computacional**: Foco activo en SoCG, STOC, FOCS, NeurIPS y Journal of Applied and Computational Topology (2020–2027).

### 3.2 Radar de Frontera: "Que NO Intentar Inventar"
1. **NO intentes construir una clasificacion completa de barras en Persistencia Multiparametrica 2D**:
   - Demostrado imposible por Carlsson y Zomorodian (2009). La categoria de representacion de quivers sobre $\mathbb{Z}^2$ es de tipo **salvaje (wild representation type)**; no existe ninguna descomposicion en intervalos unicos (inaplicabilidad del teorema de Gabriel/Krull-Schmidt).
2. **NO intentes calcular el complejo de Cech exacto en dimensiones altas**:
   - El complejo de Cech requiere intersecciones de bolas en $\mathbb{R}^d$, lo cual es geometricamente costoso. Se utiliza el **Complejo de Vietoris-Rips** o Complejos Testigo (Witness Complexes) que se construyen en tiempo combinatorio a partir de la matriz de distancias por pares.
3. **NO calcules diagramas de persistencia sin verificar la estabilidad de Bottleneck**:
   - Un diagrama de persistencia solo es matematicamente util si se preserva bajo perturbaciones Lipschitz de los datos segun el Teorema de Estabilidad de Cohen-Steiner et al. (2007).

---

## 4. Conexiones Epistemologicas con el Corpus

```
Unidad 07: Visualizacion 3D de Grafos, Laplaciano & Barnes-Hut
   │ (Proyecta la red en R^3 preservando autovectores de Fiedler)
   ▼
UNIDAD 24: Topologia Algebraica Aplicada & Homologia Persistente
   │ (Extrae invariantes topologicos beta_0, beta_1 inmunes a deformaciones continuas)
   ▼
Unidad 19: Embeddings Metricos de Bourgain y Arboles FRT
   (Acota la distorsion metrica preservando la topologia de cortes)
```

---

## 5. Aplicacion Formal al Motor Estilista

En el sistema Estilista, el espacio multidimensional del guardarropa contiene invariantes topologicos esenciales que no pueden detectarse con simples distancias euclidianas o clustering:
1. **Ciclos Cromaticos y Estacionales ($\beta_1 > 0$)**: La rueda de colores y la rotacion periodica de cuatro estaciones (verano $\to$ otono $\to$ invierno $\to$ primavera $\to$ verano) forman un 1-ciclo topologico esencial $S^1$. Si $\beta_1 = 0$, significa que el guardarropa tiene un corte abrupto o desconexion cromatica.
2. **Componentes Conexas de Formalidad ($\beta_0$)**: Determina si el guardarropa esta fragmentado en estilos disjuntos incomunicables (por ejemplo, ropa deportiva aislada de ropa formal sin prendas puente).

### Deteccion Topologica de Vacios de Estilo:
Construimos el complejo de Vietoris-Rips $\text{VR}(\mathcal{C}_{\text{prendas}}, \epsilon)$ sobre las caracteristicas de tejido y color.
Las barras de persistencia en dimension 1 que exhiben alta persistencia $(d_j - b_j \gg 0)$ corresponden a **vacios de estilo circulares**: combinaciones potenciales de prendas que rodean una estetica inexplorada.
El motor `algoritmo.py` detecta estos agujeros topologicos y recomienda al usuario que prenda comprar o combinar para "rellenar el ciclo" (reducir la persistencia del agujero), maximizando la coherencia y diversidad topologica de su guardarropa.

---

## 6. Preguntas Interactivas de Autoevaluacion

### Checkpoint 1: Invarianza Topologica bajo Deformaciones Homeomorficas
Si estiramos no linealmente el espacio de distancias de las prendas mediante un homeomorfismo $f: X \to X'$ (por ejemplo, duplicando las distancias entre ropa de invierno sin alterar el orden topologico de vecindades), ¿cambian los numeros de Betti $\beta_k$?

<details>
<summary>Ver Respuesta Analitica</summary>

**No cambian en absoluto**. Los grupos de homologia simplicial $H_k(K)$ son **invariantes topologicos puros**: dependen exclusivamente de la estructura combinatoria de las caras y fronteras del complejo, no de las longitudes euclidianas continuas ni de las coordenadas espaciales.
Dos espacios homeomorficos ($X \cong X'$) o que poseen el mismo tipo de homotopia ($X \simeq X'$) tienen exactamente los mismos numeros de Betti $\beta_k(X) = \beta_k(X')$.
En homologia persistente, la deformacion solo traslada las coordenadas de nacimiento y muerte $(b_i, d_i)$, pero la topologia de las conexiones permanece invariante.
</details>

### Checkpoint 2: Complejidad de la Reduccion de la Matriz de Borde
¿Cual es la complejidad asintotica del algoritmo estandar de reduccion gaussiana de matrices para calcular el diagrama de persistencia sobre una filtracion de $m$ simplices?

<details>
<summary>Ver Respuesta Analitica</summary>

El algoritmo clasico de reduccion de matriz de borde (Edelsbrunner et al. 2002) realiza eliminacion gaussiana por columnas hacia la izquierda sobre una matriz booleana de tamano $m \times m$.
En el peor caso, la complejidad temporal es **$\mathcal{O}(m^3)$**.
Sin embargo, mediante el uso de la reduccion matricial de caminos minimos y descomposiciones de representacion rapida (algoritmo PHAT, Bauer et al. 2017) o reduccion a multiplicacion matricial booleana rápida, la cota teorica se reduce a **$\mathcal{O}(m^\omega)$**, donde $\omega \approx 2.372$ es el exponente de multiplicacion matricial optima.
En la practica, sobre grafos del guardarropa, el tiempo de ejecucion es casi lineal $\mathcal{O}(m)$.
</details>

---

## 7. Bibliografia Canonica y Enlaces Academicos

1. **Edelsbrunner, H., Letscher, D., & Zomorodian, A. (2002)**. *Topological persistence and simplification*. Discrete & Computational Geometry, 28(4), 511-533. DOI: [10.1007/s00454-002-2885-2](https://doi.org/10.1007/s00454-002-2885-2).
2. **Carlsson, G. (2009)**. *Topology and data*. Bulletin of the American Mathematical Society, 46(2), 255-308. DOI: [10.1090/S0273-0979-09-01249-X](https://doi.org/10.1090/S0273-0979-09-01249-X).
3. **Cohen-Steiner, D., Edelsbrunner, H., & Harer, J. (2007)**. *Stability of persistence diagrams*. Discrete & Computational Geometry, 37(1), 103-120. DOI: [10.1007/s00454-006-1276-5](https://doi.org/10.1007/s00454-006-1276-5).
4. **Carlsson, G., & Zomorodian, A. (2009)**. *The theory of multidimensional persistence*. Discrete & Computational Geometry, 42(1), 71-93. DOI: [10.1007/s00454-009-9176-0](https://doi.org/10.1007/s00454-009-9176-0).
5. **Chazal, F., De Silva, V., Glisse, M., & Oudot, S. (2016)**. *The Structure and Stability of Persistence Modules*. SpringerBriefs in Mathematics. DOI: [10.1007/978-3-319-42545-0](https://doi.org/10.1007/978-3-319-42545-0).
