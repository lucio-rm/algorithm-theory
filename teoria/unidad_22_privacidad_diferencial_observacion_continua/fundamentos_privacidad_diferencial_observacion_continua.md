# Fundamentos de Privacidad Diferencial, Observacion Continua y Algoritmos Pan-Privados

> **Catedra de Teoria y Diseno de Algoritmos Avanzados**  
> **Unidad 22**: Privacidad Diferencial ($\epsilon, \delta$-DP), Mecanismos de Observacion Continua sobre Streams, Privacidad en Grafos y Algoritmos Pan-Privados.  
> **Destinatario**: Lucio Romero Mascaro  
> **Horizonte Temporal**: 1949 (Shannon) — 2006 (Dwork, McSherry, Nissim, Smith) — 2024–2027 (Vadhan, Ullman, Steinke, Henzinger).

---

## 1. Genesis Historica y Ruptura Epistemologica

### 1.1 El Fracaso de la Anonimizacion Clasica
A fines del siglo XX e inicios del XXI, la privacidad de datos se fundamentaba en tecnicas heuristicas de saneamiento sintactico:
1. **Eliminacion de Identificadores Directos (PII)**: Borrar nombres, DNI o direcciones.
2. **Modelos Heuristicos de Agrupamiento**: $k$-Anonimato (Sweeney 2002), $\ell$-Diversidad (Machanavajjhala et al. 2006) y $t$-Closeness (Li et al. 2007).

Este paradigma colapso de forma catastrofica debido a los **Ataques de Enlace Cruzado (Linkage Attacks)** y al **Teorema de Reconstruccion de Dinur y Nissim (PODS 2003)**:
- Latanya Sweeney demostro que combinando el codigo postal, fecha de nacimiento y genero (tres datos supuestamente "anonimizados"), se puede identificar de forma univoca al $87\%$ de la poblacion de Estados Unidos.
- Narayanan y Shmatikov (2008) desanonimizaron el conjunto de datos de peliculas de Netflix cruzandolo con perfiles publicos de IMDb.
- Dinur y Nissim probaron que cualquier base de datos que responda a $\tilde{\mathcal{O}}(n)$ consultas de suma con error sublineal $o(\sqrt{n})$ permite reconstruir el $99\%$ de la base de datos completa de forma determinista (Ataque de Reconstruccion de Informacion).

### 1.2 La Revolucion de Dwork, McSherry, Nissim y Smith: Privacidad Diferencial (2006)
Cynthia Dwork, Frank McSherry, Kobbi Nissim y Adam Smith (TCC 2006) introdujeron una definicion matematica inmune a cualquier ataque con informacion auxiliar presente o futura:
> **Principio de Privacidad Diferencial ($\epsilon$-DP)**: Un algoritmo aleatorizado $\mathcal{M}$ garantiza privacidad si la probabilidad de observar cualquier resultado de salida no cambia apreciablemente ante la presencia o ausencia de **un unico individuo** en la base de datos.
>
> La privacidad ya no es una propiedad estatica de los datos, sino una **propiedad dinamica y certificable del algoritmo de computacion**.

### 1.3 La Frontera Contemporanea (2020 — 2027)
- **Observacion Continua en Tiempo Real (Continual Observation)**: Proteger secuencias infinitas de decisiones diarias de un usuario (como que ropa usa y con quien se encuentra cada dia) mediante arboles binarios diádicos con error acumulado $\mathcal{O}(\log^{1.5} T)$ en lugar del trivial $\mathcal{O}(T)$.
- **Algoritmos Pan-Privados (Dwork et al. 2010, Henzinger et al. 2023)**: Algoritmos cuyo estado interno de memoria en RAM esta protegido diferencialmente contra intrusiones forenses o citaciones judiciales en cualquier instante de tiempo.
- **Node-Privacy vs Edge-Privacy en Grafos Sociales**: Preservar la topologia de interacciones sociales sin revelar si un individuo pertenece o no a un circulo social intimo.

---

## 2. Formalizacion Matematica Rigurosa

### 2.1 Definicion de Bases de Datos Vecinas
Sean $\mathcal{X}$ el universo de registros posibles y $\mathcal{D} = \mathcal{X}^n$ una base de datos.
Decimos que dos bases de datos $D, D' \in \mathcal{X}^n$ son **vecinas** (denotado $D \sim D'$) si difieren en a lo sumo un registro:
$$\|D - D'\|_1 = \sum_{x \in \mathcal{X}} |D(x) - D'(x)| \le 1.$$

En el contexto de grafos sociales $G = (V, E)$:
- **Edge-Neighbors**: Dos grafos $G, G'$ difieren en exactamente una arista ($|E \Delta E'| = 1$). Protege la existencia de una conexion bilateral especifica.
- **Node-Neighbors**: Dos grafos $G, G'$ difieren en un nodo y todas sus aristas incidentes ($|V \Delta V'| = 1$). Protege la existencia de la persona por completo con todas sus relaciones sociales.

### 2.2 Privacidad Diferencial $(\epsilon, \delta)$-DP
Un algoritmo aleatorizado $\mathcal{M}: \mathcal{X}^* \to \mathcal{Y}$ es **$(\epsilon, \delta)$-diferencialmente privado** si para todo par de bases vecinas $D \sim D'$ y para todo subconjunto medible de salidas $S \subseteq \mathcal{Y}$:
$$\mathbb{P}(\mathcal{M}(D) \in S) \le e^\epsilon \cdot \mathbb{P}(\mathcal{M}(D') \in S) + \delta.$$
Si $\delta = 0$, se denomina **Privacidad Diferencial Pura ($\epsilon$-DP)**.

### 2.3 Sensibilidad $\ell_1$ y $\ell_2$
Dada una consulta determinista $f: \mathcal{X}^* \to \mathbb{R}^k$:
- **Sensibilidad $\ell_1$**:
  $$\Delta_1 f = \sup_{D \sim D'} \|f(D) - f(D')\|_1.$$
- **Sensibilidad $\ell_2$**:
  $$\Delta_2 f = \sup_{D \sim D'} \|f(D) - f(D')\|_2.$$

### 2.4 Mecanismo de Laplace y Mecanismo Gaussiano

#### Mecanismo de Laplace (Dwork et al. 2006):
$$\mathcal{M}_{\text{Lap}}(D) = f(D) + (Y_1, \dots, Y_k)^T, \quad Y_j \stackrel{\text{i.i.d.}}{\sim} \text{Lap}\left( \frac{\Delta_1 f}{\epsilon} \right),$$
donde la densidad de Laplace es $p(y) = \frac{1}{2b} e^{-|y|/b}$ con $b = \Delta_1 f / \epsilon$.

#### Teorema:
El Mecanismo de Laplace garantiza $\epsilon$-DP puro.

#### Demostracion:
Sean $D \sim D'$ y sea $y \in \mathbb{R}^k$. El ratio de verosimilitudes de las densidades condicionales es:
$$\frac{p(y \mid D)}{p(y \mid D')} = \prod_{j=1}^k \frac{\exp\left( - \frac{\epsilon |y_j - f(D)_j|}{\Delta_1 f} \right)}{\exp\left( - \frac{\epsilon |y_j - f(D')_j|}{\Delta_1 f} \right)} = \exp\left( \frac{\epsilon}{\Delta_1 f} \sum_{j=1}^k \left( |y_j - f(D')_j| - |y_j - f(D)_j| \right) \right).$$
Por la desigualdad triangular inversa:
$$|y_j - f(D')_j| - |y_j - f(D)_j| \le |f(D)_j - f(D')_j|.$$
Por consiguiente:
$$\frac{p(y \mid D)}{p(y \mid D')} \le \exp\left( \frac{\epsilon}{\Delta_1 f} \sum_{j=1}^k |f(D)_j - f(D')_j| \right) = \exp\left( \frac{\epsilon}{\Delta_1 f} \|f(D) - f(D')\|_1 \right) \le e^{\epsilon \frac{\Delta_1 f}{\Delta_1 f}} = e^\epsilon.$$
Integrando sobre cualquier conjunto medible $S \subseteq \mathbb{R}^k$, se concluye que $\mathbb{P}(\mathcal{M}(D) \in S) \le e^\epsilon \mathbb{P}(\mathcal{M}(D') \in S)$. $\blacksquare$

### 2.5 El Mecanismo del Arbol Binario para Observacion Continua (Chan-Shi-Song 2011, Dwork et al. 2010)

En un flujo temporal de longitud $T$, en cada paso $t \in \{1, \dots, T\}$ arriba un evento privado $x_t \in \{0, 1\}$.
Se desea publicar continuamente la suma acumulada $s_t = \sum_{i=1}^t x_i$ en cada paso temporal.
- **Enfoque Ingenuo 1**: Agregar ruido fresco en cada paso: la sensibilidad de $s_t$ es $\mathcal{O}(t)$, lo que requiere ruido $\mathcal{O}(T)$ que destruye la utilidad.
- **Enfoque Ingenuo 2**: Publicar $x_t + \text{Lap}(1/\epsilon)$: el error acumulado en la suma $s_t$ es $\sqrt{t} / \epsilon$, escalando como $\mathcal{O}(\sqrt{T})$.

#### Algoritmo del Arbol Binario (Tree Mechanism):
Se construye un arbol binario completo sobre los $T$ pasos temporales.
- Cada hoja $i$ almacena $x_i$.
- Cada nodo interno $v$ almacena la suma parcial de las hojas de su subarbol: $\sum_{i \in \text{leaves}(v)} x_i$.
- A cada nodo $v$ se le suma una variable de ruido independiente $N_v \sim \text{Lap}\left( \frac{\lceil \log_2 T \rceil}{\epsilon} \right)$.

Para calcular $s_t$, se descompone el intervalo $[1, t]$ en a lo sumo $\lceil \log_2 T \rceil$ nodos canonicos disjuntos:
$$\hat{s}_t = \sum_{v \in \text{canonical}(t)} \left( \sum_{i \in \text{leaves}(v)} x_i + N_v \right).$$

#### Teorema:
1. El mecanismo del arbol binario garantiza $\epsilon$-DP bajo observacion continua para todo el horizonte $T$.
2. El error en cada paso $t$ satisface $|\hat{s}_t - s_t| = \mathcal{O}\left( \frac{\log^{1.5} T}{\epsilon} \right)$ con alta probabilidad.

#### Demostracion:
Cada evento $x_i$ pertenece a exactamente una hoja, y por ende aparece en exactamente un camino desde la hoja hasta la raiz.
La profundidad del arbol es $\lceil \log_2 T \rceil + 1$.
Por lo tanto, modificar un unico evento $x_i$ altera los valores de a lo sumo $\lceil \log_2 T \rceil + 1$ nodos en todo el arbol.
La sensibilidad $\ell_1$ global del vector de todos los nodos del arbol es:
$$\Delta_1 = \lceil \log_2 T \rceil + 1.$$
Al agregar ruido $\text{Lap}(\Delta_1 / \epsilon)$ a cada nodo, por el teorema del Mecanismo de Laplace vectorial, la publicacion conjunta de todos los nodos del arbol es $\epsilon$-DP.
Dado que cualquier suma prefijo $\hat{s}_t$ es una combinacion lineal de a lo sumo $\lceil \log_2 T \rceil$ nodos, el ruido total acumulado es la suma de $K \le \log_2 T$ variables de Laplace independientes:
$$\text{Ruido}_t = \sum_{j=1}^K N_{v_j}, \quad N_{v_j} \sim \text{Lap}\left( \frac{\log_2 T}{\epsilon} \right).$$
La varianza total es $\text{Var}(\text{Ruido}_t) = K \cdot 2 \left( \frac{\log_2 T}{\epsilon} \right)^2 \le \frac{2 \log_2^3 T}{\epsilon^2}$.
Por la desigualdad de Bernstein para colas sub-exponenciales:
$$\mathbb{P}\left( |\hat{s}_t - s_t| > C \frac{\log^{1.5} T}{\epsilon} \sqrt{\ln(1/\delta)} \right) \le \delta. \quad \blacksquare$$

---

## 3. Alfabetizacion Cientifica y Radar de Frontera

### 3.1 Estimacion del Porcentaje de Dominio Profesional
- **Graduados en Ciencias de la Computacion**: $< 0.01\%$. La mayoria confunde encriptacion (confidencialidad en transito) con privacidad diferencial (garantia probabilistica contra inferencia estadistica).
- **Senior Software Engineers**: $< 0.5\%$. Implementan ocasionalmente hashing unidireccional o k-anonimato, sin advertir que son vulnerables a ataques de reconstruccion.
- **Investigadores Doctorales en TCS / Criptografia**: Dominio activo en STOC, FOCS, CRYPTO, Eurocrypt y PoPETs.

### 3.2 Radar de Frontera: "Que NO Intentar Inventar"
1. **NO intentes crear algoritmos de privacidad basados en k-anonimato o pseudonimizacion de IDs**:
   - Totalmente vulnerables al Teorema de Reconstruccion de Dinur-Nissim (2003). Cualquier atacante con informacion auxiliar reconstruye los registros exactos.
2. **NO intentes proteger grados de nodos con ruido acotado uniforme**:
   - En Node-Privacy, la sensibilidad de las aristas es $\mathcal{O}(n)$. Intentar usar Laplace global agrega ruido $\Omega(n)$ que destruye el grafo. Se debe usar **Smooth Sensitivity** (Nissim, Raskhodnikova, Smith 2007) o Proyecciones Lipschitz.
3. **NO reutilices el mismo presupuesto de privacidad $\epsilon$ infinitas veces**:
   - Por el Teorema de Composicion Avanzada, $k$ llamadas a mecanismos $\epsilon$-DP resultan en $\mathcal{O}(\sqrt{k \ln(1/\delta)} \epsilon)$-DP. Si $k \to \infty$ sin renovacion o decay, la privacidad colapsa a $\infty$.

---

## 4. Conexiones Epistemologicas con el Corpus

```
Unidad 10: Teoria de Juegos & Nash Social Welfare
   │ (Las personas expresan valuaciones y preferencias sociales)
   ▼
UNIDAD 22: Privacidad Diferencial & Observacion Continua
   │ (Protege los perfiles y el historial social con garantias formales epsilon-DP)
   ▼
Unidad 04: Restless Multi-Armed Bandits & Politicas de Whittle
   (Mantiene el conteo privado de desgastes y usos via Tree Mechanism)
```

---

## 5. Aplicacion Formal al Motor Estilista

En el sistema Estilista, el historial de exposicion social contiene informacion altamente intima:
- Con que persona $p$ se encontro el usuario en cada fecha $t$.
- Que prendas exclusivas u outfits utilizo en reuniones privadas.

### Guardarropa Pan-Privado con Contador Diadico:
Implementamos el **Mecanismo del Arbol Binario** sobre el vector de usos de cada prenda $i$:
$$\hat{U}_i(t) = \text{TreeMechanism}(\{x_{i, 1}, \dots, x_{i, t}\}),$$
y protegemos la matriz de penalidad social con **Edge-Differential Privacy**:
$$\widetilde{\text{Penalidad}}(i, t) = \sum_{p \in S_t} w(p) \left( \hat{U}_{i, p}(t) + \text{Lap}\left( \frac{\log^{1.5} T}{\epsilon} \right) \right).$$

Cualquier sincronizacion en la nube, respaldo compartido o consulta analitica del historial garantiza matematicamente que ningun espia puede determinar si el usuario asistio a una reunion medica, cita o evento secreto, manteniendo al mismo tiempo el balance de rotacion y lavado de ropa optimo.

---

## 6. Preguntas Interactivas de Autoevaluacion

### Checkpoint 1: Inmunidad al Post-Procesamiento
Si un atacante intercepta la salida ruidosa $\mathcal{M}(D)$ de un algoritmo $\epsilon$-DP y le aplica una red neuronal arbitrariamente compleja o un algoritmo de inferencia bayesiana $f: \mathcal{Y} \to \mathcal{Z}$, ¿puede degradar o violar la garantia de privacidad $\epsilon$?

<details>
<summary>Ver Respuesta Analitica</summary>

**No, en absoluto**. La Privacidad Diferencial satisface la propiedad fundamental de **Inmunidad al Post-Procesamiento**:
Para cualquier algoritmo determinista o aleatorizado $f$, si $\mathcal{M}$ es $(\epsilon, \delta)$-DP, entonces $f \circ \mathcal{M}$ es tambien $(\epsilon, \delta)$-DP.
Matematicamente, la divergencia de Renyi o la razon de verosimilitudes entre dos distribuciones no puede incrementarse bajo la aplicacion de un nucleo de transicion de Markov (desigualdad de contraccion de informacion de Blackwell). Ninguna cantidad de computacion posterior puede recuperar informacion que no emergio del mecanismo privado.
</details>

### Checkpoint 2: Composicion Paralela vs Composicion Secuencial
Si ejecutamos 10 consultas, cada una garantizando $\epsilon = 0.5$-DP, pero cada consulta opera sobre una particion disjunta de la base de datos (por ejemplo, ropa de verano vs ropa de invierno), ¿cual es la garantia de privacidad global?

<details>
<summary>Ver Respuesta Analitica</summary>

Por el **Teorema de Composicion Paralela** (McSherry 2009):
Si las bases de datos o subconjuntos de datos son disjuntos, modificar un unico individuo en $D$ afecta a **exactamente una** de las consultas, mientras que las otras 9 permanecen completamente invariantes.
Por lo tanto, la privacidad global no se suma ($10 \times 0.5 = 5.0$), sino que se mantiene estrictamente en **$\epsilon = 0.5$-DP**. La composicion lineal o avanzada solo se aplica cuando las consultas acceden a registros compartidos (composicion secuencial).
</details>

---

## 7. Bibliografia Canonica y Enlaces Academicos

1. **Dwork, C., McSherry, F., Nissim, K., & Smith, A. (2006)**. *Calibrating noise to sensitivity in private data analysis*. Theory of Cryptography Conference (TCC 2006), LNCS 3876, 265-284. DOI: [10.1007/11681878_14](https://doi.org/10.1007/11681878_14).
2. **Chan, T. H., Shi, E., & Song, D. (2011)**. *Private and continual release of statistics*. ACM Transactions on Information and System Security (TISSEC), 14(3), 1-24. DOI: [10.1145/2043621.2043626](https://doi.org/10.1145/2043621.2043626).
3. **Dwork, C., Naor, M., Pitassi, T., Rothblum, G. N., & Yekhanin, S. (2010)**. *Pan-private streaming algorithms*. Innovations in Theoretical Computer Science (ITCS 2010), 66-80.
4. **Bun, M., Ullman, J., & Vadhan, S. (2014)**. *Fingerprinting codes and the price of approximate differential privacy*. ACM Symposium on Theory of Computing (STOC 2014), 1-10. DOI: [10.1145/2591796.2591878](https://doi.org/10.1145/2591796.2591878).
5. **Vadhan, S. (2017)**. *The Complexity of Differential Privacy*. Tutorials on the Foundations of Cryptography, 347-450. Springer.
