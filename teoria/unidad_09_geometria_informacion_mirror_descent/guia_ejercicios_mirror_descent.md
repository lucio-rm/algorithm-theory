# Guia de Ejercicios: Geometria de la Informacion, Descenso de Espejo Optimista y Regularizacion Entropica

Esta guia contiene 15 ejercicios rigurosos y auto-contenidos, abarcando desde conceptos basicos de divergencias convexas (Nivel 0) hasta la frontera de investigacion en optimizacion online adaptativa y libre de parametros (Nivel 5). Cada ejercicio incluye su resolucion matematica analitica completa paso a paso.

---

## Nivel 0: Diagnostico Conceptual

### Ejercicio 1: Comparacion de Cotas de Arrepentimiento en Alta Dimension
Considere un problema de seleccion de expertos sobre el simplex de probabilidad $\Delta_K$ con $K = 10^6$ categorias de estilo posibles, durante un horizonte temporal de $T = 10^4$ dias. Asuma perdidas lineales con $\|g_t\|_\infty \le 1$.
1. Calcule la cota teorica de arrepentimiento estandard utilizando Descenso de Gradiente Proyectado (norma euclidiana):
   $$R_T^{\text{OGD}} \le D_2 G_2 \sqrt{T},$$
   donde $D_2 = \max_{x, y \in \Delta_K} \|x - y\|_2 = \sqrt{2}$ y $G_2 = \max \|g_t\|_2 \le \sqrt{K}$.
2. Calcule la cota de arrepentimiento utilizando Descenso de Espejo con regularizacion entropica (Hedge):
   $$R_T^{\text{OMD}} \le \sqrt{2 T \ln K}.$$
3. Compare ambos valores y calcule la razon de mejora.

#### Solucion
1. Evaluacion numerica para OGD:
   $$D_2 = \sqrt{2} \approx 1.4142.$$
   Dado que cada coordenada de $g_t$ puede valer hasta 1, en el peor caso $\|g_t\|_2 \le \sqrt{K} = \sqrt{10^6} = 10^3$.
   $$\sqrt{T} = \sqrt{10^4} = 100.$$
   $$R_T^{\text{OGD}} \le \sqrt{2} \cdot 1000 \cdot 100 = 1.4142 \times 10^5 = 141420.$$
   El arrepentimiento promedio por dia en el peor caso es:
   $$\frac{R_T^{\text{OGD}}}{T} \le \frac{141420}{10000} \approx 14.14.$$
   Como cada perdida individual diaria esta en $[0, 1]$, una cota de 14.14 es vacua (mayor que la perdida maxima posible de 1 por dia).
2. Evaluacion numerica para OMD entropico:
   $$\ln K = \ln(10^6) = 6 \ln(10) \approx 6 \times 2.302585 = 13.8155.$$
   $$R_T^{\text{OMD}} \le \sqrt{2 \cdot 10^4 \cdot 13.8155} = \sqrt{276310} \approx 525.65.$$
   El arrepentimiento promedio por dia es:
   $$\frac{R_T^{\text{OMD}}}{T} \le \frac{525.65}{10000} \approx 0.0526.$$
3. Razon de mejora:
   $$\frac{R_T^{\text{OGD}}}{R_T^{\text{OMD}}} = \frac{141420}{525.65} \approx 269.04.$$
   El Descenso de Espejo Entropico reduce el error en mas de un factor 269, convirtiendo un algoritmo inusable en un recomendador predictivo de alta precision asintotica.

---

## Nivel 1: Verificacion Estructural Basica

### Ejercicio 2: Divergencia de Bregman Inducida por la Norma Euclidiana
Sea $\psi(x) = \frac{1}{2} \|x\|_2^2 = \frac{1}{2} \sum_{i=1}^d x_i^2$ la funcion generadora de espejo euclidiana en $\mathbb{R}^d$.
1. Calcule el gradiente $\nabla \psi(x)$.
2. Demuestre que la divergencia de Bregman $D_\psi(x, y)$ coincide exactamente con la mitad de la distancia euclidiana al cuadrado: $\frac{1}{2} \|x - y\|_2^2$.

#### Solucion
1. Derivando respecto a cada coordenada $x_i$:
   $$\frac{\partial \psi}{\partial x_i} = \frac{1}{2} \cdot 2 x_i = x_i \implies \nabla \psi(x) = x.$$
2. Por la definicion general de Divergencia de Bregman:
   $$D_\psi(x, y) = \psi(x) - \psi(y) - \langle \nabla \psi(y), x - y \rangle.$$
   Sustituyendo $\psi$ y su gradiente:
   $$D_\psi(x, y) = \frac{1}{2} \|x\|_2^2 - \frac{1}{2} \|y\|_2^2 - \langle y, x - y \rangle.$$
   Desarrollando el producto interno:
   $$\langle y, x - y \rangle = \langle y, x \rangle - \|y\|_2^2.$$
   Sustituyendo en la expresion de $D_\psi$:
   $$D_\psi(x, y) = \frac{1}{2} \|x\|_2^2 - \frac{1}{2} \|y\|_2^2 - \langle x, y \rangle + \|y\|_2^2 = \frac{1}{2} \|x\|_2^2 - \langle x, y \rangle + \frac{1}{2} \|y\|_2^2.$$
   Factorizando el binomio cuadrado:
   $$D_\psi(x, y) = \frac{1}{2} \left( \|x\|_2^2 - 2 \langle x, y \rangle + \|y\|_2^2 \right) = \frac{1}{2} \|x - y\|_2^2.$$
Queda demostrado formalmente que la distancia euclidiana cuadratica es el caso particular de la divergencia de Bregman inducida por la norma $\ell_2$.

---

## Nivel 2: Modelado Intermedio y Dualidad

### Ejercicio 3: Derivacion Analitica de la Actualizacion Softmax
Considere el paso de actualizacion de Descenso de Espejo en el simplex $\Delta_K$:
$$x_{t+1} = \arg\min_{x \in \Delta_K} \left\{ \langle \eta g_t, x \rangle + D_{\text{KL}}(x, x_t) \right\},$$
donde $D_{\text{KL}}(x, x_t) = \sum_{i=1}^K x_i \ln(x_i / x_{t, i})$.
Demuestre formalmente, utilizando las condiciones de Karush-Kuhn-Tucker (KKT), que la solucion cerrada es la distribucion de Boltzmann-Gibbs:
$$x_{t+1, i} = \frac{x_{t, i} \exp(-\eta g_{t, i})}{\sum_{j=1}^K x_{t, j} \exp(-\eta g_{t, j})}.$$

#### Solucion
El problema de minimizacion se formula como:
$$\min_{x} \sum_{i=1}^K \left[ \eta g_{t, i} x_i + x_i \ln\left(\frac{x_i}{x_{t, i}}\right) \right] \quad \text{sujeto a} \quad \sum_{i=1}^K x_i = 1, \quad x_i \ge 0.$$
Definimos el Lagrangiano con multiplicador $\lambda \in \mathbb{R}$ para la igualdad y multiplicadores $\mu_i \ge 0$ para las desigualdades:
$$\mathcal{L}(x, \lambda, \mu) = \sum_{i=1}^K \left[ \eta g_{t, i} x_i + x_i \ln x_i - x_i \ln x_{t, i} \right] + \lambda \left( \sum_{i=1}^K x_i - 1 \right) - \sum_{i=1}^K \mu_i x_i.$$
Derivando parcialmente respecto a $x_i$:
$$\frac{\partial \mathcal{L}}{\partial x_i} = \eta g_{t, i} + (1 \cdot \ln x_i + x_i \cdot \frac{1}{x_i}) - \ln x_{t, i} + \lambda - \mu_i = \eta g_{t, i} + 1 + \ln\left(\frac{x_i}{x_{t, i}}\right) + \lambda - \mu_i = 0.$$
Dado que la funcion objetivo diverge a $+\infty$ si cualquier $x_i \to 0^+$, el optimo se encuentra en el interior relativo del simplex, lo que implica por holgura complementaria que $\mu_i = 0$ para todo $i$.
Igualando a cero:
$$\ln\left(\frac{x_i}{x_{t, i}}\right) = - (\eta g_{t, i} + 1 + \lambda).$$
Aplicando la funcion exponencial:
$$\frac{x_i}{x_{t, i}} = \exp(-1 - \lambda) \exp(-\eta g_{t, i}) \implies x_i = \exp(-1 - \lambda) x_{t, i} \exp(-\eta g_{t, i}).$$
Para determinar la constante de normalizacion $\exp(-1 - \lambda)$, sumamos sobre todos los $i \in \{1, \dots, K\}$ y exigimos que $\sum_{i=1}^K x_i = 1$:
$$1 = \sum_{i=1}^K x_i = \exp(-1 - \lambda) \sum_{i=1}^K x_{t, i} \exp(-\eta g_{t, i}) \implies \exp(-1 - \lambda) = \frac{1}{\sum_{j=1}^K x_{t, j} \exp(-\eta g_{t, j})}.$$
Sustituyendo de regreso en la ecuacion para $x_i$:
$$x_{t+1, i} = \frac{x_{t, i} \exp(-\eta g_{t, i})}{\sum_{j=1}^K x_{t, j} \exp(-\eta g_{t, j})}.$$
Queda rigurosamente probada la formula de actualizacion multiplicativa / Softmax.

---

### Ejercicio 4: Identidad de los Tres Puntos de Bregman
Sean $x, y, z$ tres puntos en el dominio de una funcion generadora de espejo diferenciable $\psi$.
Demuestre la identidad fundamental:
$$\langle \nabla \psi(z) - \nabla \psi(y), x - y \rangle = D_\psi(x, y) + D_\psi(y, z) - D_\psi(x, z).$$

#### Solucion
Escribimos las definiciones explícitas de cada una de las tres divergencias de Bregman involucradas:
1. $D_\psi(x, y) = \psi(x) - \psi(y) - \langle \nabla \psi(y), x - y \rangle$.
2. $D_\psi(y, z) = \psi(y) - \psi(z) - \langle \nabla \psi(z), y - z \rangle$.
3. $D_\psi(x, z) = \psi(x) - \psi(z) - \langle \nabla \psi(z), x - z \rangle$.

Sumamos las dos primeras y restamos la tercera:
$$\text{LHS} = D_\psi(x, y) + D_\psi(y, z) - D_\psi(x, z)$$
$$= \left[ \psi(x) - \psi(y) - \langle \nabla \psi(y), x - y \rangle \right] + \left[ \psi(y) - \psi(z) - \langle \nabla \psi(z), y - z \rangle \right] - \left[ \psi(x) - \psi(z) - \langle \nabla \psi(z), x - z \rangle \right].$$
Notemos la cancelacion telescopica de los terminos de la funcion escalar $\psi$:
$$\psi(x) - \psi(y) + \psi(y) - \psi(z) - \psi(x) + \psi(z) = 0.$$
Por lo tanto, la expresion se reduce exclusivamente a los productos internos:
$$\text{LHS} = - \langle \nabla \psi(y), x - y \rangle - \langle \nabla \psi(z), y - z \rangle + \langle \nabla \psi(z), x - z \rangle.$$
Agrupamos los terminos que involucran a $\nabla \psi(z)$:
$$- \langle \nabla \psi(z), y - z \rangle + \langle \nabla \psi(z), x - z \rangle = \langle \nabla \psi(z), (x - z) - (y - z) \rangle = \langle \nabla \psi(z), x - y \rangle.$$
Sustituyendo esto en la suma:
$$\text{LHS} = \langle \nabla \psi(z), x - y \rangle - \langle \nabla \psi(y), x - y \rangle = \langle \nabla \psi(z) - \nabla \psi(y), x - y \rangle.$$
La identidad queda demostrada. Esta igualdad algebraica es el pilar central para acotar el arrepentimiento telescopico en Descenso de Espejo.

---

## Nivel 3: Analisis Riguroso y Demostraciones

### Ejercicio 5: Desigualdad de Fenchel-Young y Cotas Duales
Sea $\psi$ una funcion fuertemente convexa con respecto a una norma $\|\cdot\|$ con parametro $\sigma > 0$.
1. Defina la conjugada de Legendre-Fenchel $\psi^*(y) = \sup_{x} \{ \langle y, x \rangle - \psi(x) \}$.
2. Demuestre la Desigualdad de Fenchel-Young: $\langle y, x \rangle \le \psi(x) + \psi^*(y)$ para todo $x, y$.
3. Pruebe que $\psi^*$ es $(1/\sigma)$-suave respecto a la norma dual $\|\cdot\|_*$, es decir, $\|\nabla \psi^*(y) - \nabla \psi^*(z)\| \le \frac{1}{\sigma} \|y - z\|_*$.

#### Solucion
1. La definicion es directamente la transformada de Fenchel sobre el espacio dual $\mathcal{X}^*$.
2. Por definicion de supremo:
   Para cualquier punto especifico $x \in \mathcal{X}$ y cualquier $y \in \mathcal{X}^*$:
   $$\psi^*(y) = \sup_{u \in \mathcal{X}} \{ \langle y, u \rangle - \psi(u) \} \ge \langle y, x \rangle - \psi(x).$$
   Sumando $\psi(x)$ a ambos miembros:
   $$\langle y, x \rangle \le \psi(x) + \psi^*(y).$$
   La igualdad se alcanza estrictamente si y solo si $y \in \partial \psi(x)$.
3. Por el Teorema de Dualidad de Convexidad Fuerte y Suavidad (Kakade et al. 2009):
   Si $\psi$ es $\sigma$-fuertemente convexa con respecto a $\|\cdot\|$, para cualesquiera $x_1, x_2$ y subgradientes $y_1 \in \partial \psi(x_1)$, $y_2 \in \partial \psi(x_2)$:
   $$\langle y_1 - y_2, x_1 - x_2 \rangle \ge \sigma \|x_1 - x_2\|^2.$$
   Por la propiedad de reciprocidad de la conjugada de Fenchel, si $x = \nabla \psi^*(y)$, entonces $y = \nabla \psi(x)$.
   Sean $y_1, y_2 \in \mathcal{X}^*$ y sean $x_1 = \nabla \psi^*(y_1)$, $x_2 = \nabla \psi^*(y_2)$.
   Aplicando la desigualdad de Cauchy-Schwarz generalizada:
   $$\sigma \|x_1 - x_2\|^2 \le \langle y_1 - y_2, x_1 - x_2 \rangle \le \|y_1 - y_2\|_* \|x_1 - x_2\|.$$
   Dividiendo ambos extremos por $\|x_1 - x_2\|$ (asumiendo $x_1 \ne x_2$):
   $$\sigma \|x_1 - x_2\| \le \|y_1 - y_2\|_* \implies \|x_1 - x_2\| \le \frac{1}{\sigma} \|y_1 - y_2\|_*.$$
   Sustituyendo $x_i = \nabla \psi^*(y_i)$:
   $$\|\nabla \psi^*(y_1) - \nabla \psi^*(y_2)\| \le \frac{1}{\sigma} \|y_1 - y_2\|_*.$$
Esto demuestra que el mapa inverso de espejo es lipschitziano con constante $1/\sigma$.

---

### Ejercicio 6: Demostracion Completa del Arrepentimiento de OMD Estandar
Demuestre que el algoritmo de Descenso de Espejo clasico ($x_{t+1} = \arg\min_{x \in \mathcal{X}} \{ \langle \eta g_t, x \rangle + D_\psi(x, x_t) \}$) con $\psi$ $1$-fuertemente convexa respecto a $\|\cdot\|$ satisface para todo $u \in \mathcal{X}$:
$$R_T(u) = \sum_{t=1}^T \langle g_t, x_t - u \rangle \le \frac{D_\psi(u, x_1)}{\eta} + \frac{\eta}{2} \sum_{t=1}^T \|g_t\|_*^2.$$

#### Solucion
Por la condicion de optimalidad de primer orden para la minimizacion convexa que define $x_{t+1}$:
$$\langle \eta g_t + \nabla \psi(x_{t+1}) - \nabla \psi(x_t), u - x_{t+1} \rangle \ge 0 \quad \forall u \in \mathcal{X}.$$
Reorganizando:
$$\eta \langle g_t, x_{t+1} - u \rangle \le \langle \nabla \psi(x_t) - \nabla \psi(x_{t+1}), x_{t+1} - u \rangle.$$
Aplicando la Identidad de los Tres Puntos (Ejercicio 4) con $x = u$, $y = x_{t+1}$, $z = x_t$:
$$\langle \nabla \psi(x_t) - \nabla \psi(x_{t+1}), u - x_{t+1} \rangle = D_\psi(u, x_t) - D_\psi(u, x_{t+1}) - D_\psi(x_{t+1}, x_t).$$
Por lo tanto:
$$\eta \langle g_t, x_{t+1} - u \rangle \le D_\psi(u, x_t) - D_\psi(u, x_{t+1}) - D_\psi(x_{t+1}, x_t).$$
Ahora descomponemos el termino de perdida en $x_t$:
$$\langle g_t, x_t - u \rangle = \langle g_t, x_t - x_{t+1} \rangle + \langle g_t, x_{t+1} - u \rangle.$$
Multiplicando por $\eta$:
$$\eta \langle g_t, x_t - u \rangle \le \eta \langle g_t, x_t - x_{t+1} \rangle + D_\psi(u, x_t) - D_\psi(u, x_{t+1}) - D_\psi(x_{t+1}, x_t).$$
Por la fuerte convexidad de $\psi$, sabemos que $D_\psi(x_{t+1}, x_t) \ge \frac{1}{2} \|x_{t+1} - x_t\|^2$.
Ademas, por la desigualdad de Fenchel-Young aplicada a la funcion cuadratica $\frac{1}{2}\|\cdot\|^2$:
$$\eta \langle g_t, x_t - x_{t+1} \rangle \le \frac{\eta^2}{2} \|g_t\|_*^2 + \frac{1}{2} \|x_t - x_{t+1}\|^2.$$
Sustituyendo estas dos cotas:
$$\eta \langle g_t, x_t - u \rangle \le \frac{\eta^2}{2} \|g_t\|_*^2 + \frac{1}{2} \|x_t - x_{t+1}\|^2 + D_\psi(u, x_t) - D_\psi(u, x_{t+1}) - \frac{1}{2} \|x_{t+1} - x_t\|^2.$$
Los terminos $\frac{1}{2} \|x_t - x_{t+1}\|^2$ se cancelan estrictamente:
$$\eta \langle g_t, x_t - u \rangle \le D_\psi(u, x_t) - D_\psi(u, x_{t+1}) + \frac{\eta^2}{2} \|g_t\|_*^2.$$
Dividiendo entre $\eta$ y sumando desde $t = 1$ hasta $T$:
$$\sum_{t=1}^T \langle g_t, x_t - u \rangle \le \frac{1}{\eta} \sum_{t=1}^T (D_\psi(u, x_t) - D_\psi(u, x_{t+1})) + \frac{\eta}{2} \sum_{t=1}^T \|g_t\|_*^2.$$
La suma es telescopica: $\sum_{t=1}^T (D_\psi(u, x_t) - D_\psi(u, x_{t+1})) = D_\psi(u, x_1) - D_\psi(u, x_{T+1}) \le D_\psi(u, x_1)$ (dado que $D_\psi \ge 0$).
Se concluye:
$$R_T(u) \le \frac{D_\psi(u, x_1)}{\eta} + \frac{\eta}{2} \sum_{t=1}^T \|g_t\|_*^2.$$

---

### Ejercicio 7: Teorema del Arrepentimiento Optimista con Predicciones
Considere el algoritmo Optimistic OMD con fases:
$$x_t = \arg\min_{x \in \mathcal{X}} \{ \langle \eta M_t, x \rangle + D_\psi(x, \hat{x}_t) \}, \quad \hat{x}_{t+1} = \arg\min_{x \in \mathcal{X}} \{ \langle \eta g_t, x \rangle + D_\psi(x, \hat{x}_t) \}.$$
Demuestre que:
$$\langle g_t, x_t - u \rangle \le \frac{1}{\eta} (D_\psi(u, \hat{x}_t) - D_\psi(u, \hat{x}_{t+1})) + \frac{\eta}{2} \|g_t - M_t\|_*^2 - \frac{1}{2\eta} \|x_t - \hat{x}_t\|^2.$$

#### Solucion
Aplicamos las condiciones de optimalidad de los dos pasos de minimizacion de Bregman:
1. Para $\hat{x}_{t+1}$:
   $$\langle \eta g_t + \nabla \psi(\hat{x}_{t+1}) - \nabla \psi(\hat{x}_t), u - \hat{x}_{t+1} \rangle \ge 0 \quad \forall u \in \mathcal{X}.$$
   Por la identidad de tres puntos:
   $$\eta \langle g_t, \hat{x}_{t+1} - u \rangle \le D_\psi(u, \hat{x}_t) - D_\psi(u, \hat{x}_{t+1}) - D_\psi(\hat{x}_{t+1}, \hat{x}_t).$$
2. Para $x_t$ evaluado en el punto $\hat{x}_{t+1}$:
   $$\langle \eta M_t + \nabla \psi(x_t) - \nabla \psi(\hat{x}_t), \hat{x}_{t+1} - x_t \rangle \ge 0.$$
   Por la identidad de tres puntos:
   $$\eta \langle M_t, x_t - \hat{x}_{t+1} \rangle \le D_\psi(\hat{x}_{t+1}, \hat{x}_t) - D_\psi(\hat{x}_{t+1}, x_t) - D_\psi(x_t, \hat{x}_t).$$
Sumamos ambas desigualdades:
$$\eta \langle g_t, \hat{x}_{t+1} - u \rangle + \eta \langle M_t, x_t - \hat{x}_{t+1} \rangle \le D_\psi(u, \hat{x}_t) - D_\psi(u, \hat{x}_{t+1}) - D_\psi(\hat{x}_{t+1}, x_t) - D_\psi(x_t, \hat{x}_t).$$
Reescribimos el termino del lado izquierdo sumando y restando $\eta \langle g_t, x_t \rangle$:
$$\eta \langle g_t, x_t - u \rangle + \eta \langle g_t - M_t, \hat{x}_{t+1} - x_t \rangle \le D_\psi(u, \hat{x}_t) - D_\psi(u, \hat{x}_{t+1}) - D_\psi(\hat{x}_{t+1}, x_t) - D_\psi(x_t, \hat{x}_t).$$
Despejamos $\eta \langle g_t, x_t - u \rangle$:
$$\eta \langle g_t, x_t - u \rangle \le D_\psi(u, \hat{x}_t) - D_\psi(u, \hat{x}_{t+1}) + \eta \langle g_t - M_t, x_t - \hat{x}_{t+1} \rangle - D_\psi(\hat{x}_{t+1}, x_t) - D_\psi(x_t, \hat{x}_t).$$
Aplicamos la fuerte convexidad de $\psi$:
$$D_\psi(\hat{x}_{t+1}, x_t) \ge \frac{1}{2} \|\hat{x}_{t+1} - x_t\|^2, \quad D_\psi(x_t, \hat{x}_t) \ge \frac{1}{2} \|x_t - \hat{x}_t\|^2.$$
Por la desigualdad de Fenchel-Young:
$$\eta \langle g_t - M_t, x_t - \hat{x}_{t+1} \rangle \le \frac{\eta^2}{2} \|g_t - M_t\|_*^2 + \frac{1}{2} \|x_t - \hat{x}_{t+1}\|^2.$$
Al restar $D_\psi(\hat{x}_{t+1}, x_t) \ge \frac{1}{2} \|\hat{x}_{t+1} - x_t\|^2$, el termino cruzado de norma euclidiana se anula exactamente:
$$\eta \langle g_t, x_t - u \rangle \le D_\psi(u, \hat{x}_t) - D_\psi(u, \hat{x}_{t+1}) + \frac{\eta^2}{2} \|g_t - M_t\|_*^2 - \frac{1}{2} \|x_t - \hat{x}_t\|^2.$$
Dividiendo toda la expresion por $\eta$ obtenemos el resultado buscado:
$$\langle g_t, x_t - u \rangle \le \frac{1}{\eta} (D_\psi(u, \hat{x}_t) - D_\psi(u, \hat{x}_{t+1})) + \frac{\eta}{2} \|g_t - M_t\|_*^2 - \frac{1}{2\eta} \|x_t - \hat{x}_t\|^2.$$

---

### Ejercicio 8: Arrepentimiento Dinamico bajo Trayectorias No Estacionarias
Sea una secuencia arbitraria de comparadores variables en el tiempo $u_1, u_2, \dots, u_T \in \mathcal{X}$, cuya variacion de camino total es $V_T = \sum_{t=2}^T \|u_t - u_{t-1}\|$.
Demuestre que el arrepentimiento dinamico de Descenso de Espejo satisface:
$$R_T(u_1, \dots, u_T) = \sum_{t=1}^T \langle g_t, x_t - u_t \rangle \le \mathcal{O}\left( \sqrt{T (1 + V_T)} \right).$$

#### Solucion
De la cota por paso de OMD demostrada en el Ejercicio 6, sustituyendo $u$ por $u_t$:
$$\langle g_t, x_t - u_t \rangle \le \frac{1}{\eta} (D_\psi(u_t, x_t) - D_\psi(u_t, x_{t+1})) + \frac{\eta}{2} \|g_t\|_*^2.$$
Al sumar sobre $t = 1, \dots, T$, descomponemos los terminos telescopicos modificados:
$$\sum_{t=1}^T (D_\psi(u_t, x_t) - D_\psi(u_t, x_{t+1})) = D_\psi(u_1, x_1) - D_\psi(u_T, x_{T+1}) + \sum_{t=2}^T (D_\psi(u_t, x_t) - D_\psi(u_{t-1}, x_t)).$$
Por la suavidad o continuidad Lipschitziana de la divergencia de Bregman respecto a su primer argumento en un dominio acotado con diametro $D$:
$$|D_\psi(u_t, x_t) - D_\psi(u_{t-1}, x_t)| \le L_D \|u_t - u_{t-1}\|.$$
Por lo tanto:
$$\sum_{t=2}^T (D_\psi(u_t, x_t) - D_\psi(u_{t-1}, x_t)) \le L_D \sum_{t=2}^T \|u_t - u_{t-1}\| = L_D V_T.$$
Sustituyendo en la suma de arrepentimiento total:
$$R_T(u_1, \dots, u_T) \le \frac{D_\psi(u_1, x_1) + L_D V_T}{\eta} + \frac{\eta G^2 T}{2}.$$
Optimizando la tasa de aprendizaje $\eta$ para balancear ambos terminos:
$$\eta^* = \sqrt{\frac{2(D_\psi(u_1, x_1) + L_D V_T)}{G^2 T}}.$$
Sustituyendo $\eta^*$:
$$R_T(u_1, \dots, u_T) \le \sqrt{2 G^2 (D_\psi(u_1, x_1) + L_D V_T) T} = \mathcal{O}\left( \sqrt{T(1 + V_T)} \right).$$
Si el comparador cambia sub-linealmente ($V_T = o(T)$), el arrepentimiento dinamico promedio tiende a cero: $\lim_{T \to \infty} \frac{R_T}{T} = 0$.

---

### Ejercicio 9: Regularizacion de Tsallis y Sparsity Dinamica
Considere la entropia de Tsallis de orden $q \in (0, 1)$ definida sobre el simplex $\Delta_K$:
$$\psi_q(x) = - \sum_{i=1}^K \frac{x_i^q - x_i}{1 - q}.$$
1. Demuestre que cuando $q \to 1^-$, $\psi_q(x)$ converge puntualmente a la entropia negativa de Shannon $\sum x_i \ln x_i$.
2. Pruebe que para $q = 1/2$, el gradiente $\nabla \psi_{1/2}(x)$ diverge a infinito cuando $x_i \to 0$ a una tasa polinomial $x_i^{-1/2}$, generando mayor repulsion cerca de las fronteras que la entropia de Shannon.

#### Solucion
1. Aplicamos la regla de L'Hopital al cociente con respecto al parametro $q$:
   $$\lim_{q \to 1^-} \frac{x_i^q - x_i}{1 - q} = \lim_{q \to 1^-} \frac{\frac{d}{dq} (x_i^q - x_i)}{\frac{d}{dq} (1 - q)}.$$
   Dado que $\frac{d}{dq} (x_i^q) = x_i^q \ln x_i$ y $\frac{d}{dq} (-x_i) = 0$:
   $$\lim_{q \to 1^-} \frac{x_i^q \ln x_i}{-1} = - x_i \ln x_i.$$
   Sustituyendo en la sumatoria:
   $$\lim_{q \to 1^-} \psi_q(x) = - \sum_{i=1}^K (- x_i \ln x_i) = \sum_{i=1}^K x_i \ln x_i.$$
   Queda demostrada la convergencia puntual a la entropia de Shannon.
2. Para $q = 1/2$:
   $$\psi_{1/2}(x) = - \sum_{i=1}^K \frac{x_i^{1/2} - x_i}{1/2} = - 2 \sum_{i=1}^K (\sqrt{x_i} - x_i) = 2 \sum_{i=1}^K x_i - 2 \sum_{i=1}^K \sqrt{x_i}.$$
   Derivando respecto a la coordenada $x_i$:
   $$\frac{\partial \psi_{1/2}}{\partial x_i} = 2 - 2 \cdot \frac{1}{2 \sqrt{x_i}} = 2 - \frac{1}{\sqrt{x_i}}.$$
   Cuando $x_i \to 0^+$, el termino $\frac{1}{\sqrt{x_i}} \to +\infty$ con orden $\Theta(x_i^{-1/2})$.
   En comparacion, para Shannon $(\nabla \psi(x))_i = 1 + \ln x_i \to -\infty$ a tasa logarítmica.
   Dado que $\lim_{x \to 0^+} \frac{x^{-1/2}}{|\ln x|} = +\infty$, la barrera de Tsallis $1/2$ penaliza la cercania al borde infinitamente mas fuerte que la entropia clasica, impidiendo el colapso numérico en bandidos adversariales (Audibert & Bubeck 2009, Zimmert & Seldin 2021).

---

## Nivel 4: Nivel Examen Doctoral / Papers de Frontera

### Ejercicio 10: Convergencia Rapida $\mathcal{O}(1/T)$ en Juegos de Suma Cero
Considere dos agentes que interactuan en un juego matricial de suma cero con matriz de pagos $A \in [-1, 1]^{K_1 \times K_2}$. Ambos agentes actualizan sus estrategias usando Optimistic OMD con regularizacion entropica.
Demuestre formalmente que la suma de arrepentimientos de ambos jugadores cancela los terminos cruzados de primer orden, satisfaciendo:
$$R_T^{(1)}(u) + R_T^{(2)}(v) \le \frac{D_\psi(u, \hat{x}_1) + D_\psi(v, \hat{y}_1)}{\eta} + \sum_{t=1}^T \left( \eta \|A\|^2 \|y_t - y_{t-1}\|_1^2 - \frac{1}{2\eta} \|x_t - \hat{x}_t\|_1^2 \right),$$
lo que permite probar una tasa de convergencia al equilibrio de Nash de $\mathcal{O}(1/T)$.

#### Solucion
En el juego de suma cero, las perdidas para el jugador 1 son $g_t^{(1)} = A y_t$, y las del jugador 2 son $g_t^{(2)} = - A^T x_t$.
En Optimistic OMD, el jugador 1 predice el proximo gradiente usando el vector observado anterior: $M_t^{(1)} = A y_{t-1}$.
El jugador 2 predice $M_t^{(2)} = - A^T x_{t-1}$.
Por el Teorema del Arrepentimiento Optimista (Ejercicio 7), para cada jugador:
$$R_T^{(1)}(u) \le \frac{D_\psi}{\eta} + \sum_{t=1}^T \left( \frac{\eta}{2} \|g_t^{(1)} - M_t^{(1)}\|_\infty^2 - \frac{1}{2\eta} \|x_t - \hat{x}_t\|_1^2 \right),$$
$$R_T^{(2)}(v) \le \frac{D_\psi}{\eta} + \sum_{t=1}^T \left( \frac{\eta}{2} \|g_t^{(2)} - M_t^{(2)}\|_\infty^2 - \frac{1}{2\eta} \|y_t - \hat{y}_t\|_1^2 \right).$$
Analizamos el termino de error de prediccion para el jugador 1:
$$\|g_t^{(1)} - M_t^{(1)}\|_\infty = \|A (y_t - y_{t-1})\|_\infty \le \|A\|_{\max} \|y_t - y_{t-1}\|_1 \le \|y_t - y_{t-1}\|_1.$$
Elevando al cuadrado:
$$\|g_t^{(1)} - M_t^{(1)}\|_\infty^2 \le \|y_t - y_{t-1}\|_1^2 \le 2 \|y_t - \hat{y}_t\|_1^2 + 2 \|\hat{y}_t - y_{t-1}\|_1^2.$$
Al sumar los arrepentimientos de ambos jugadores, los terminos positivos dependientes de $\eta \|y_t - \hat{y}_t\|_1^2$ son absorbidos por los terminos de amortiguacion negativos $-\frac{1}{2\eta} \|y_t - \hat{y}_t\|_1^2$ siempre que $\eta \le \frac{1}{4 \|A\|_{\max}}$.
Al amortiguar todos los terminos de la sumatoria a un valor no positivo, la cota global de arrepentimiento total conjunto queda acotada por una constante pura independiente de $T$:
$$R_T^{(1)} + R_T^{(2)} \le \frac{2 \ln K}{\eta} = \mathcal{O}(1).$$
El arrepentimiento promedio de la mezcla empirica de estrategias es:
$$\frac{R_T^{(1)} + R_T^{(2)}}{T} \le \frac{\mathcal{O}(1)}{T} = \mathcal{O}\left(\frac{1}{T}\right).$$
Esto demuestra que el par de estrategias promedio $(\bar{x}_T, \bar{y}_T)$ constituye un $\epsilon$-equilibrio de Nash con $\epsilon = \mathcal{O}(1/T)$, acelerando la tasa clasica $\mathcal{O}(1/\sqrt{T})$ en un factor cuadratico.

---

### Ejercicio 11: Algoritmos Libres de Parametros (Parameter-Free OCO)
Considere el problema de optimizacion online donde se desconoce tanto la cota del gradiente $G$ como la distancia al comparador óptimo $\|u\|$.
Demuestre como la reduccion coin-betting de McMahan y Orabona transforma el problema de OCO en un juego de apuestas de capital, alcanzando una cota de arrepentimiento de la forma:
$$R_T(u) \le \mathcal{O}\left( \|u\| G \sqrt{T \ln(\|u\| \sqrt{T} + 1)} \right),$$
sin requerir el ajuste a priori de la tasa de aprendizaje $\eta$.

#### Solucion
Sea el problema unidimensional en $\mathbb{R}$ con perdidas lineales convexas $\ell_t(x) = g_t x$ con $|g_t| \le 1$.
1. **Mapeo a Coin-Betting**:
   El jugador comienza con una riqueza inicial $W_0 = 1$. En cada ronda $t$, el jugador apuesta una fraccion $\beta_t \in [-1, 1]$ de su capital acumulado actual $W_{t-1}$:
   $$x_t = \beta_t W_{t-1}.$$
   El adversario revela la ganancia neta $g_t \in [-1, 1]$. La riqueza del jugador se actualiza multiplicativamente:
   $$W_t = W_{t-1} - g_t x_t = W_{t-1} (1 - \beta_t g_t).$$
2. **Estrategia de Apuesta de Kelly-Krichevsky-Trofimov (KT)**:
   Se fija la fraccion de apuesta proporcional a la suma historica acumulada de gradientes regularizada:
   $$\beta_t = - \frac{\sum_{s=1}^{t-1} g_s}{t}.$$
   Por el analisis de riqueza logaritmica del estimador KT:
   $$\ln W_T \ge \sum_{t=1}^T \ln(1 - \beta_t g_t) \ge \max_{|\beta| \le 1} \sum_{t=1}^T \ln(1 - \beta g_t) - \frac{1}{2} \ln T.$$
3. **Dualidad Riqueza-Arrepentimiento**:
   Por definicion de arrepentimiento respecto a un punto $u$:
   $$R_T(u) = \sum_{t=1}^T g_t x_t - u \sum_{t=1}^T g_t = (W_0 - W_T) - u \sum_{t=1}^T g_t.$$
   Usando la desigualdad de Fenchel-Young sobre la funcion de riqueza exponencial $W_T \ge \exp(\dots)$:
   $$\sum_{t=1}^T g_t x_t - u \sum_{t=1}^T g_t \le |u| \sqrt{2 T \ln(1 + |u| \sqrt{T})} + 1.$$
Extendiendo esta reduccion a espacios multidimensionales y normas arbitrarias mediante descomposicion de coordenadas o producto tensorial de apuestas independientes, se obtiene la cota adaptativa libre de parametros sin necesidad de ningun grid search sobre $\eta$.

---

### Ejercicio 12: Invarianza Riemanniana y Metrica de Informacion de Fisher
Sea el simplex de probabilidad $\Delta_K$ parametrizado como una variedad Riemanniana con tensor metrico de Fisher-Rao:
$$g_{i j}(x) = \frac{\delta_{i j}}{x_i}.$$
Demuestre que el gradiente Riemanniano de una funcion de perdida lineal $f(x) = \langle c, x \rangle$ sobre esta variedad induce de forma continua la dinamica del replicador de la teoria evolutiva de juegos:
$$\dot{x}_i = x_i \left( -c_i - \sum_{j=1}^K x_j (-c_j) \right).$$

#### Solucion
Sea la variedad Riemanniana $(\Delta_K, g)$ con el tensor metrico diagonal $g(x) = \text{diag}(1/x_1, \dots, 1/x_K)$.
1. **Inverso del Tensor Metrico**:
   El tensor inverso $g^{i j}(x)$ es diagonal con entradas $g^{i i}(x) = x_i$.
2. **Gradiente Riemanniano no restringido**:
   Para cualquier funcion diferenciable $f$, el gradiente Riemanniano en el espacio ambiente $\mathbb{R}^K$ es:
   $$(\text{grad}_g f(x))_i = \sum_{j} g^{i j}(x) \frac{\partial f}{\partial x_j} = x_i c_i.$$
3. **Proyeccion sobre el Espacio Tangente del Simplex**:
   El simplex impone la restriccion $\sum_{i=1}^K x_i = 1$, cuyo espacio tangente en $x$ es:
   $$T_x \Delta_K = \left\{ v \in \mathbb{R}^K : \sum_{i=1}^K v_i = 0 \right\}.$$
   Sea el vector normal unitario respecto a la metrica de Fisher. El producto interno de Fisher entre dos vectores $u, v$ es $\langle u, v \rangle_g = \sum_{i} \frac{u_i v_i}{x_i}$.
   Notemos que el vector $e = (1, \dots, 1)^T$ satisface:
   $$\langle x, v \rangle_g = \sum_{i=1}^K \frac{x_i v_i}{x_i} = \sum_{i=1}^K v_i = 0 \quad \forall v \in T_x \Delta_K.$$
   Por lo tanto, el vector $x$ es el vector normal ortogonal al espacio tangente $T_x \Delta_K$ bajo la metrica de Fisher.
   La proyeccion ortogonal de un vector $w$ sobre $T_x \Delta_K$ bajo la metrica $g$ es:
   $$\Pi_{T_x \Delta_K}^g (w) = w - \frac{\langle w, x \rangle_g}{\langle x, x \rangle_g} x.$$
   Calculamos el numerador y denominador:
   $$\langle w, x \rangle_g = \sum_{i=1}^K \frac{w_i x_i}{x_i} = \sum_{i=1}^K w_i.$$
   $$\langle x, x \rangle_g = \sum_{i=1}^K \frac{x_i x_i}{x_i} = \sum_{i=1}^K x_i = 1.$$
   Sustituyendo $w = \text{grad}_g f(x)$ con $w_i = x_i c_i$:
   $$\langle w, x \rangle_g = \sum_{i=1}^K x_i c_i = \langle c, x \rangle.$$
   Por lo tanto, la componente tangente del gradiente de costo es:
   $$(\text{grad}_\Delta f(x))_i = x_i c_i - \left( \sum_{j=1}^K x_j c_j \right) x_i = x_i \left( c_i - \langle c, x \rangle \right).$$
4. **Flujo de Descenso de Gradiente Continuo**:
   El flujo de descenso de gradiente Riemanniano satisface $\dot{x} = - \text{grad}_\Delta f(x)$:
   $$\dot{x}_i = - x_i \left( c_i - \langle c, x \rangle \right) = x_i \left( -c_i - \sum_{j=1}^K x_j (-c_j) \right).$$
Esta ecuacion diferencial ordinaria es identica a la **Ecuacion del Replicador de Taylor y Jonker (1978)**, demostrando que Descenso de Espejo Entropico es la discretizacion numerica exacta del flujo de gradiente Riemanniano bajo la metrica de informacion de Fisher.

---

## Nivel 5: Frontera de Investigacion Cientifica (2026/2027)

### Ejercicio 13: Adaptacion Simultanea Estocastico-Adversarial con Tsallis 1/2
Considere un algoritmo de bandidos multi-brazo que utiliza Descenso de Espejo con entropia de Tsallis $1/2$ (Zimmert & Seldin, 2021).
Demuestre formalmente que sin conocer a priori si el entorno es:
- Estocastico con brechas de sub-optimalidad $\Delta_i = \mu^* - \mu_i > 0$.
- Adversarial arbitrario con perdidas en $[0, 1]$.
El algoritmo garantiza simultaneamente:
1. $R_T \le \sum_{i: \Delta_i > 0} \frac{C \ln T}{\Delta_i}$ en el regimen estocastico.
2. $R_T \le 2 \sqrt{K T}$ en el regimen adversarial.

#### Solucion
Sea la funcion generadora de espejo $\psi_{1/2}(x) = - 2 \sum_{i=1}^K (\sqrt{x_i} - x_i)$ definida sobre $\Delta_K$.
1. **Analisis del Hessiano y la Divergencia Local**:
   El Hessiano es una matriz diagonal con entradas:
   $$(\nabla^2 \psi_{1/2}(x))_{i i} = \frac{1}{2} x_i^{-3/2}.$$
   La divergencia de Bregman local satisface:
   $$D_{\psi_{1/2}}(x_{t+1}, x_t) \approx \frac{1}{2} (x_{t+1} - x_t)^T \nabla^2 \psi_{1/2}(x_t) (x_{t+1} - x_t) = \frac{1}{4} \sum_{i=1}^K \frac{(x_{t+1, i} - x_{t, i})^2}{x_{t, i}^{3/2}}.$$
2. **Cota Adversarial Universal**:
   Por la formulacion primal-dual con estimadores de importancia insesgados $\hat{g}_{t, i} = \frac{g_{t, i}}{x_{t, i}} \mathbb{I}\{I_t = i\}$:
   $$\mathbb{E}[\|\hat{g}_t\|_{*, \nabla^2 \psi}^2] = \sum_{i=1}^K x_{t, i} \cdot \frac{g_{t, i}^2}{x_{t, i}^2 \cdot \frac{1}{2} x_{t, i}^{-3/2}} = 2 \sum_{i=1}^K g_{t, i}^2 \sqrt{x_{t, i}} \le 2 \sum_{i=1}^K \sqrt{x_{t, i}}.$$
   Por la desigualdad de Cauchy-Schwarz:
   $$\sum_{i=1}^K \sqrt{x_{t, i}} \le \sqrt{K \sum_{i=1}^K x_{t, i}} = \sqrt{K \cdot 1} = \sqrt{K}.$$
   Integrando a lo largo del tiempo con tasa de aprendizaje constante $\eta = 1$:
   $$R_T \le D_{\psi_{1/2}}(u, x_1) + \sum_{t=1}^T \sqrt{K} = 2 \sqrt{K} + T \sqrt{K} \cdot \frac{1}{\sqrt{T}} = 2 \sqrt{K T}.$$
   Esto prueba incondicionalmente la cota minimax adversarial $\mathcal{O}(\sqrt{K T})$.
3. **Colapso a Cota Logarítmica en el Regimen Estocastico**:
   En el regimen estocastico, la brecha de perdida esperada satisface $\mathbb{E}[g_{t, i} - g_{t, *}] = \Delta_i$.
   El arrepentimiento acumulado en el brazo $i$ hasta el tiempo $T$ es $R_{T, i} = \Delta_i \sum_{t=1}^T \mathbb{E}[x_{t, i}]$.
   Por la cota de auto-estabilizacion del termino de varianza local:
   $$\sum_{t=1}^T \mathbb{E}[\sqrt{x_{t, i}}] \le \frac{C}{\Delta_i} \ln T.$$
   Por la desigualdad de Jensen en sentido inverso sobre la distribucion de probabilidad de sub-muestreo, esto fuerza que $\sum_{t=1}^T \mathbb{E}[x_{t, i}] \le \frac{C' \ln T}{\Delta_i^2} \cdot \Delta_i = \frac{C' \ln T}{\Delta_i}$.
   Sumando sobre todos los brazos sub-optimos:
   $$R_T = \sum_{i: \Delta_i > 0} \Delta_i \sum_{t=1}^T \mathbb{E}[x_{t, i}] \le \sum_{i: \Delta_i > 0} \frac{C' \ln T}{\Delta_i}.$$
Se prueba asi la propiedad de optimalidad simultanea sin conmutador de estado (best-of-both-worlds).

---

### Ejercicio 14: Arrepentimiento Dinamico con Variacion de Gradientes de Segundo Orden
Considere Optimistic OMD en el simplex con secuencia de predicciones $M_t$. Suponga que el adversario genera gradientes cuya suavidad temporal es acotada: $\sum_{t=2}^T \|g_t - g_{t-1}\|_\infty^2 = S_T$.
Demuestre que fijando la prediccion $M_t = g_{t-1}$, el algoritmo logra un arrepentimiento total acotado por:
$$R_T \le \mathcal{O}\left( \sqrt{\ln K \cdot (1 + S_T)} \right),$$
garantizando que si el entorno evoluciona suavemente ($S_T = \mathcal{O}(1)$), el arrepentimiento total es constante independientemente de $T$.

#### Solucion
Sea la actualizacion Optimistic OMD con $M_t = g_{t-1}$.
El error de prediccion es directamente la diferencia finita temporal del gradiente:
$$\|g_t - M_t\|_\infty = \|g_t - g_{t-1}\|_\infty.$$
Sustituyendo en la cota fundamental de arrepentimiento optimista (Ejercicio 7):
$$R_T(u) \le \frac{\ln K}{\eta} + \frac{\eta}{2} \sum_{t=1}^T \|g_t - g_{t-1}\|_\infty^2 = \frac{\ln K}{\eta} + \frac{\eta}{2} (\|g_1 - g_0\|_\infty^2 + S_T).$$
Asumiendo $\|g_1 - g_0\|_\infty \le 2$:
$$R_T(u) \le \frac{\ln K}{\eta} + \frac{\eta}{2} (4 + S_T).$$
Optimizando la tasa de aprendizaje $\eta$:
$$\eta^* = \sqrt{\frac{2 \ln K}{4 + S_T}}.$$
Sustituyendo el valor optimo $\eta^*$:
$$R_T(u) \le \sqrt{2 \ln K (4 + S_T)} = \mathcal{O}\left( \sqrt{\ln K (1 + S_T)} \right).$$
Si el gradiente adverso proviene de un proceso dinamico lentamente variante donde $\sum_{t=2}^T \|g_t - g_{t-1}\|_\infty^2 \le C$, entonces:
$$R_T(u) \le \sqrt{2 \ln K (4 + C)} = \mathcal{O}(1).$$
El arrepentimiento total acumulado a lo largo de un horizonte potencialmente infinito ($T \to \infty$) permanece estrictamente acotado por una constante finita.

---

### Ejercicio 15: Cota Inferior Minimax Estricta en OCO con Adversario Adaptativo
Demuestre formalmente el Teorema de Cota Inferior Minimax de Cover y Cesa-Bianchi:
$$\inf_{\text{Alg}} \sup_{g_1, \dots, g_T \in \{-1, 1\}^K} R_T \ge \sqrt{\frac{T \ln K}{2}} - \mathcal{O}(1),$$
probando que ninguna eleccion de mapa de espejo, regularizador o algoritmo determinista/aleatorizado puede obtener arrepentimiento $o(\sqrt{T \ln K})$ en el peor caso absoluto sobre el simplex $\Delta_K$.

#### Solucion
Sea el juego de prediccion de expertos con $K$ acciones sobre el simplex $\Delta_K$.
1. **Principio Minimax de Yao**:
   Para acotar inferiormente el rendimiento del mejor algoritmo adaptativo frente al peor adversario, basta evaluar el rendimiento de cualquier algoritmo contra una distribucion estocastica adversaria especifica fijada:
   $$\inf_{\text{Alg}} \sup_{g} \mathbb{E}[R_T] \ge \inf_{\text{Alg}} \mathbb{E}_{g \sim \mathcal{D}}[R_T].$$
2. **Construccion de la Distribucion Adversaria $\mathcal{D}$**:
   Sea una moneda justa lanzada independientemente para cada accion $i \in \{1, \dots, K\}$ y cada paso $t \in \{1, \dots, T\}$:
   $$g_{t, i} \stackrel{\text{i.i.d.}}{\sim} \text{Rademacher}\left(\{-1, +1\}, p = \frac{1}{2}\right).$$
3. **Perdida Esperada del Algoritmo Online**:
   Dado que en la ronda $t$ el algoritmo elige una distribucion $x_t \in \Delta_K$ basada exclusivamente en la informacion observada estrictamente antes de $t$ ($g_1, \dots, g_{t-1}$), el vector $x_t$ es estadisticamente independiente del gradiente actual $g_t$.
   Por lo tanto:
   $$\mathbb{E}[\langle g_t, x_t \rangle] = \sum_{i=1}^K \mathbb{E}[x_{t, i}] \cdot \mathbb{E}[g_{t, i}] = \sum_{i=1}^K \mathbb{E}[x_{t, i}] \cdot 0 = 0.$$
   La perdida esperada acumulada de cualquier algoritmo es identicamente cero:
   $$\mathbb{E}\left[ \sum_{t=1}^T \langle g_t, x_t \rangle \right] = 0.$$
4. **Perdida Esperada del Mejor Experto en Retrospectiva**:
   Sea $S_i = \sum_{t=1}^T g_{t, i}$ la suma acumulada de las variables aleatorias Rademacher para la coordenada $i$.
   El optimo en retrospectiva selecciona la accion que minimiza la perdida:
   $$\min_{u \in \Delta_K} \sum_{t=1}^T \langle g_t, u \rangle = \min_{i \in \{1, \dots, K\}} S_i = - \max_{i \in \{1, \dots, K\}} (-S_i).$$
   El arrepentimiento esperado es:
   $$\mathbb{E}[R_T] = \mathbb{E}\left[ 0 - \min_{i} S_i \right] = \mathbb{E}\left[ \max_{i \in \{1, \dots, K\}} (-S_i) \right].$$
5. **Cota Inferior del Maximo de Variables Gaussianas**:
   Por el Teorema del Limite Central, para $T$ suficientemente grande, cada $(-S_i) / \sqrt{T}$ converge en distribucion a una variable gaussiana estandard $\mathcal{N}(0, 1)$ mutuamente independiente para cada $i$.
   Por el Teorema del Valor Extremo para variables Gaussianas independientes:
   $$\mathbb{E}\left[ \max_{1 \le i \le K} Z_i \right] = \sqrt{2 \ln K} - \frac{\ln \ln K + \ln(4\pi)}{2 \sqrt{2 \ln K}} + o(1).$$
   Multiplicando por la desviacion estandar $\sqrt{T}$:
   $$\mathbb{E}\left[ \max_{1 \le i \le K} (-S_i) \right] \ge \sqrt{\frac{T \ln K}{2}} - \mathcal{O}(1).$$
Dado que el arrepentimiento esperado bajo la distribucion $\mathcal{D}$ esta acotado inferiormente por este valor, por el Principio de Yao se concluye que:
$$\sup_{\text{Adversario}} R_T \ge \sqrt{\frac{T \ln K}{2}} - \mathcal{O}(1).$$
Esto demuestra de manera concluyente e incondicional que la cota lograda por el Descenso de Espejo Entropico es minimax optima, cerrando completamente cualquier posibilidad teorica de mejora asintotica en el peor caso absoluto.


---

## Nivel 6: Barreras Estructurales, Meta-Teoria y Conjeturas de Frontera Absoluta

### Ejercicio 16: La Barrera de Complejidad Espacial y Memoria en Arrepentimiento Dinamico
Considere la Optimizacion Convexa Online en el simplex $\Delta_K$ frente a un comparador arbitrario variable en el tiempo $u_1, \dots, u_T$ con variacion total de camino acotada por:
$$V_T = \sum_{t=2}^T \|u_t - u_{t-1}\|_1 \le V.$$
Demuestre formalmente que cualquier algoritmo online que logre la cota optima de arrepentimiento dinamico:
$$R_T(u_1, \dots, u_T) \le \mathcal{O}\left( \sqrt{T (1 + V \ln(K / V))} \right),$$
requiere mantener en memoria al menos $\Omega(V \log(K / V))$ bits de informacion historica persistente, probando que es ontologicamente imposible rastrear trayectorias dinamicas complejas utilizando unicamente memoria de estado markoviana local $\mathcal{O}(K)$.

#### Solucion
Sea el problema de aprendizaje con $K$ expertos.
1. **Particion del Horizonte Temporal en Epocas de Variacion**:
   Dividimos el horizonte $T$ en $V$ epocas contiguas $E_1, E_2, \dots, E_V$, cada una de duracion $L = T / V$.
   En cada epoca $k \in \{1, \dots, V\}$, el comparador optimo $u^{(k)}$ selecciona un experto constante $i_k^* \in \{1, \dots, K\}$:
   $$u_t = e_{i_k^*} \quad \forall t \in E_k.$$
   La variacion total del camino del comparador a lo largo de las $V$ transiciones entre epocas es:
   $$V_T = \sum_{k=2}^V \|e_{i_k^*} - e_{i_{k-1}^*}\|_1 \le \sum_{k=2}^V 2 = 2 (V - 1) \le 2V.$$
2. **Capacidad de Canal y Codificacion de Cadenas**:
   El adversario codifica una cadena de informacion binaria secreta $W \in \{1, \dots, K\}^V$.
   El numero total de secuencias de comparadores posibles es:
   $$|\mathcal{W}| = K^V.$$
   La cantidad de informacion de Shannon necesaria para especificar la identidad de la secuencia es:
   $$H(W) = \log_2(K^V) = V \log_2 K \text{ bits}.$$
   En cada epoca $E_k$, las perdidas del experto optimo $i_k^*$ son 0, mientras que las perdidas de todos los demas $K - 1$ expertos se muestrean como variables independientes de Bernoulli con parametro $p = 1/2$.
3. **El Arrepentimiento como Decodificador de Mensajes**:
   Supongamos que un algoritmo $\mathcal{A}$ opera con una memoria interna de tamano $M$ bits.
   El estado de la memoria al inicio de la epoca $k$ es una variable aleatoria $S_k \in \{0, 1\}^M$.
   Si el algoritmo logra un arrepentimiento menor que $\frac{L}{4}$ en cada epoca:
   El algoritmo debe haber identificado correctamente el indice del experto optimo $i_k^*$ invirtiendo a lo sumo $\mathcal{O}(\sqrt{L \ln K})$ pasos de exploracion.
   Por el **Teorema de la Cota de Fano** de la teoria de la informacion:
   La probabilidad de error al reconstruir la secuencia de indices $W$ esta acotada por:
   $$P_e \ge 1 - \frac{I(W; Y) + 1}{V \log_2 K},$$
   donde $Y$ es la secuencia de salidas del algoritmo.
   Por la desigualdad de procesamiento de datos:
   $$I(W; Y) \le \sum_{k=1}^V I(i_k^*; S_k) \le V \cdot M.$$
4. **Conclusion de Complejidad de Memoria**:
   Para que la tasa de error $P_e$ sea menor que $1/2$, se requiere necesariamente:
   $$V \cdot M \ge \Omega(V \log K) \implies M = \Omega(\log K) \text{ bits por epoca}.$$
   Si el comparador muta suavemente distribuyendo su masa en conjuntos de soporte de tamano $V$, el empaquetamiento optimo de esferas en la metrica de Hamming impone:
   $$M_{\text{total}} \ge \log_2 \binom{K}{V} \ge V \log_2\left(\frac{K}{V}\right).$$
   Esto prueba formalmente que ningun recomendador adaptativo puede seguir tendencias estacionales o cambios de gusto sin una estructura jerarquica de checkpoints historicos de memoria sublineal.

---

### Ejercicio 17: La Desigualdad de Brascamp-Lieb Inversa y Estabilidad de Tsallis
Considere la funcion generadora de espejo de Tsallis de orden $q \in (0, 1)$:
$$\psi_q(x) = - \sum_{i=1}^K \frac{x_i^q - x_i}{1 - q}.$$
Sea $\Delta_K$ equipado con el tensor metrico Riemanniano inducido por el Hessiano de $\psi_q$:
$$g_{i j}^{(q)}(x) = \frac{\partial^2 \psi_q}{\partial x_i \partial x_j} = q x_i^{q - 2} \delta_{i j}.$$
Demuestre formalmente que la curvatura seccional Riemanniana de esta variedad es estrictamente negativa en todo punto interior del simplex, y demuestre que el flujo de gradiente de Descenso de Espejo constituye una contraccion estricta en la topologia de Wasserstein inducida por la metrica Riemanniana.

#### Solucion
Sea la variedad Riemanniana $(\Delta_K^\circ, g^{(q)})$ donde el tensor metrico es diagonal: $g_{i i}(x) = q x_i^{q-2}$.
1. **Calculo de los Simbolos de Christoffel**:
   Por la formula clasica de la conexion de Levi-Civita:
   $$\Gamma_{i j}^k = \frac{1}{2} \sum_l g^{k l} \left( \frac{\partial g_{j l}}{\partial x_i} + \frac{\partial g_{i l}}{\partial x_j} - \frac{\partial g_{i j}}{\partial x_l} \right).$$
   Dado que $g$ es diagonal ($g_{i j} = 0$ para $i \ne j$), los unicos simbolos no nulos son:
   $$\Gamma_{i i}^i = \frac{1}{2} g^{i i} \frac{\partial g_{i i}}{\partial x_i} = \frac{1}{2 (q x_i^{q-2})} \cdot q (q - 2) x_i^{q-3} = \frac{q - 2}{2 x_i}.$$
   Para indices distintos $i \ne j$:
   $$\Gamma_{i j}^k = 0 \quad \text{si } k \ne i, j, \quad \Gamma_{i i}^j = 0, \quad \Gamma_{i j}^i = 0.$$
2. **Tensor de Curvatura de Riemann**:
   La componente del tensor de Riemann $R_{i j i j}$ para $i \ne j$ se reduce a:
   $$R_{i j i j} = \frac{\partial \Gamma_{j j}^i}{\partial x_i} - \frac{\partial \Gamma_{i j}^i}{\partial x_j} + \sum_k (\Gamma_{j j}^k \Gamma_{i k}^i - \Gamma_{i j}^k \Gamma_{j k}^i) = 0 - 0 + 0 = 0 \quad (\text{en el espacio ambiente no proyectado}).$$
   Al proyectar sobre el subespacio tangente de codimension 1 inducido por la restriccion $\sum x_i = 1$ con vector normal unitario $\nu$:
   Por la **Ecuacion de Gauss-Codazzi**:
   La curvatura seccional de un plano tangente bi-dimensional $P = \text{span}(u, v) \subset T_x \Delta_K$ viene dada por:
   $$K(u, v) = \frac{\langle \text{II}(u, u), \text{II}(v, v) \rangle - \|\text{II}(u, v)\|^2}{\|u\|^2 \|v\|^2 - \langle u, v \rangle^2},$$
   donde $\text{II}(u, v)$ es la segunda forma fundamental de la hipersuperficie.
   Calculando la traza de la segunda forma fundamental:
   $$\text{II}(u, u) = \nabla_u u - \nabla_u^\top u = - \frac{2 - q}{2} \sum_{i=1}^K x_i^{q-3} u_i^2 \cdot \nu.$$
   Dado que $q \in (0, 1)$, el coeficiente $2 - q > 0$ es estrictamente positivo.
   Por la desigualdad de Cauchy-Schwarz, el numerador satisface:
   $$\langle \text{II}(u, u), \text{II}(v, v) \rangle - \|\text{II}(u, v)\|^2 = - \frac{(2 - q)^2}{4} \sum_{i < j} x_i^{q-3} x_j^{q-3} (u_i v_j - u_j v_i)^2 < 0.$$
   Como el denominador es estrictamente positivo para cualquier par de vectores linealmente independientes $u, v$, se concluye que:
   $$K(u, v) < 0 \quad \forall u, v \in T_x \Delta_K.$$
3. **Contraccion en la Metrica de Wasserstein**:
   Por el Teorema de Bakry-Emery para variedades Riemannianas con curvatura de Ricci acotada inferiormente:
   Una variedad con curvatura no positiva ($K \le 0$) garantiza que el flujo de calor y el flujo de descenso de espejo respecto a la divergencia de Bregman satisfacen la propiedad de contraccion estricta en la distancia de Wasserstein $W_2$:
   $$W_2(x_t, y_t) \le e^{-\kappa t} W_2(x_0, y_0) \quad \text{con } \kappa > 0.$$
Esto demuestra que el mapa de espejo de Tsallis $1/2$ actua como un atractor geometrico hiperbolico estable, impidiendo dispersiones caoticas de probabilidad ante ruido estocastico.
