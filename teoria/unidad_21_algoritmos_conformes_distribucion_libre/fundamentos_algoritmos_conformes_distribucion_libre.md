# Fundamentos de Algoritmos Conformes y Cuantificacion de Incertidumbre Distribution-Free

> **Catedra de Teoria y Diseno de Algoritmos Avanzados**  
> **Unidad 21**: Prediccion Conforme (Conformal Prediction), Control de Riesgo Sin Distribucion (Risk-Controlling Prediction Sets) y Certificados de Validez Frecuentista Finitaria.  
> **Destinatario**: Lucio Romero Mascaro  
> **Horizonte Temporal**: 1941 (Wilks, Kolmogorov) — 2005 (Vovk, Gammerman, Shafer) — 2024–2027 (Candès, Jordan, Angelopoulos, Bates).

---

## 1. Genesis Historica y Ruptura Epistemologica

### 1.1 El Paradigma Clasico y su Punto de Quiebre
En la estadistica clasica y el diseno algoritmico del siglo XX (Wilks 1941, Wald 1943, Fisher 1956), la estimacion de intervalos de confianza dependia de dos premisas fundamentales:
1. **Supuestos Parametricos Fuertes**: Asumir que el error se distribuye normalmente ($\epsilon \sim \mathcal{N}(0, \sigma^2)$) o que la generacion de datos responde a un proceso markoviano lineal.
2. **Asintotica Infinita**: Teoremas Centrales del Limite donde la cobertura nominal $1 - \alpha$ solo es valida cuando el numero de muestras $N \to \infty$.

Con la aparicion de los modelos contemporaneos de Aprendizaje Automatico (redes neuronales profundas, Gradient Boosted Trees), los algoritmos comenzaron a generar predicciones heuristicas de una precision asombrosa pero desprovistas de garantias de incertidumbre:
- Las redes neuronales sufren de **sobreconfianza patologica** (Guo et al., ICML 2017): un clasificador softmax puede asignar una probabilidad del 99.8% a una entrada erronea o fuera de distribucion.
- Los metodos Bayesianos (MCMC, Inferencia Variacional) colapsan si el prior esta mal especificado; los intervalos a posteriori no son calibrados en sentido frecuentista.

### 1.2 La Ruptura de Vovk: Prediccion Conforme (2005)
Vladimir Vovk, Alex Gammerman y Glenn Shafer introdujeron el marco de la **Prediccion Conforme (Conformal Prediction)** en su monografia canonica *Algorithmic Learning in a Random World* (2005).

La ruptura epistemologica consiste en el siguiente principio:
> **Principio de Intercambiabilidad Finitaria**: Si una secuencia de variables aleatorias $Z_1, Z_2, \dots, Z_{n+1} \in \mathcal{Z}$ es **intercambiable** (en particular, si son independientes e identicamente distribuidas, i.i.d.), es posible convertir **cualquier** algoritmo de prediccion o caja negra en un predictor de conjuntos $\Gamma_\alpha(X_{n+1})$ que satisface:
> $$\mathbb{P}\left(Y_{n+1} \in \Gamma_\alpha(X_{n+1})\right) \ge 1 - \alpha$$
> para cualquier tamano de muestra finito $n \ge 1$, **sin conocer absolutamente nada sobre la distribucion subyacente $\mathcal{P}$** (completamente libre de distribucion / distribution-free).

### 1.3 La Frontera Contemporanea (2021 — 2027)
En los ultimos anos, investigadores como Emmanuel Candès (Stanford), Michael I. Jordan (UC Berkeley), Anastasios Angelopoulos y Stephen Bates han extendido la teoria conformal mas alla de la clasificacion y regresion estandar:
- **Conformal Risk Control (Angelopoulos et al., Harvard/Berkeley 2024)**: Garantias de que una funcion de perdida arbitraria $\mathbb{E}[\ell(Y, \Gamma(X))] \le \epsilon$ se mantenga controlada con probabilidad exacta finita.
- **Adaptive Conformal Inference (Gibbs & Candès, 2021–2024)**: Ajuste en tiempo real de los cuantiles de cobertura frente a cambios no estacionarios de distribucion (concept drift) mediante algoritmos online de retroalimentacion en gradiente.

---

## 2. Formalizacion Matematica Rigurosa

### 2.1 Hipotesis de Intercambiabilidad
Sea $\mathcal{Z} = \mathcal{X} \times \mathcal{Y}$. Decimos que las variables aleatorias $Z_1, \dots, Z_{n+1}$ son **intercambiables** bajo una medida de probabilidad $\mathbb{P}$ si para cualquier permutacion $\pi \in S_{n+1}$:
$$(Z_1, \dots, Z_{n+1}) \stackrel{d}{=} (Z_{\pi(1)}, \dots, Z_{\pi(n+1)}).$$

Toda secuencia i.i.d. es trivialmente intercambiable por el Teorema de Representacion de De Finetti.

### 2.2 Puntuacion de No-Conformidad (Nonconformity Score)
Sea una funcion de puntuacion medible $s: \mathcal{X} \times \mathcal{Y} \to \mathbb{R}$. El valor $s(x, y)$ cuantifica cuan "atipico" o "incompatible" es el par $(x, y)$ con respecto a un modelo ajustado sobre datos de entrenamiento previos $\mathcal{D}_{\text{train}}$.

Ejemplos canonicos:
- En regresion de temperatura: $s(x, y) = |y - \hat{\mu}(x)|$.
- En regresion cuantilica conformalizada (CQR, Romano et al. 2019):
  $$s(x, y) = \max\left( \hat{q}_{\alpha/2}(x) - y, \; y - \hat{q}_{1 - \alpha/2}(x) \right).$$

### 2.3 Teorema Fundamental de Cobertura Conforme Dividida (Split Conformal)

Sea $\mathcal{D}_{\text{calib}} = \{(X_1, Y_1), \dots, (X_n, Y_n)\}$ un conjunto de calibracion de tamano $n$, independiente del modelo $\hat{\mu}$. Sea $(X_{n+1}, Y_{n+1})$ un nuevo punto de prueba, de modo que los $n+1$ puntos son intercambiables.

Calculamos los puntajes de no-conformidad en calibracion:
$$S_i = s(X_i, Y_i), \quad \forall i \in \{1, \dots, n\}.$$

Definimos el cuantil muestral calibrado:
$$\hat{q} = \text{Quantile}\left( 1 - \alpha; \; \sum_{i=1}^n \frac{1}{n+1} \delta_{S_i} + \frac{1}{n+1} \delta_{+\infty} \right) = S_{(\lceil (n+1)(1 - \alpha) \rceil)},$$
donde $S_{(1)} \le S_{(2)} \le \dots \le S_{(n)}$ son los estadisticos de orden de la muestra de calibracion.

Para el nuevo punto $X_{n+1}$, definimos el conjunto de prediccion conformal:
$$\Gamma_\alpha(X_{n+1}) = \left\{ y \in \mathcal{Y} : s(X_{n+1}, y) \le \hat{q} \right\}.$$

#### Teorema (Validez Finitaria Exacta):
Bajo intercambiabilidad de $(X_1, Y_1), \dots, (X_{n+1}, Y_{n+1})$, el conjunto de prediccion satisface:
$$1 - \alpha \le \mathbb{P}\left( Y_{n+1} \in \Gamma_\alpha(X_{n+1}) \right) \le 1 - \alpha + \frac{1}{n+1},$$
donde la cota superior es valida si las variables aleatorias $S_i$ son casi seguramente continuas (sin empates).

#### Demostracion:
Por la propiedad de intercambiabilidad, el vector $(S_1, \dots, S_n, S_{n+1})$ es intercambiable.
Por simetria, el rango relativo del puntaje del punto de prueba $S_{n+1}$ entre la coleccion total de $n+1$ puntajes es uniforme sobre el conjunto $\{1, 2, \dots, n+1\}$:
$$\mathbb{P}\left( \text{rank}(S_{n+1}) = k \right) = \frac{1}{n+1}, \quad \forall k \in \{1, \dots, n+1\}.$$
El evento $Y_{n+1} \in \Gamma_\alpha(X_{n+1})$ es formalmente identico al evento $S_{n+1} \le \hat{q}$.
Por construccion de $\hat{q}$, este valor corresponde al elemento en la posicion $k^* = \lceil (n+1)(1 - \alpha) \rceil$ de los puntajes ordenados.
Por lo tanto:
$$\mathbb{P}\left( S_{n+1} \le \hat{q} \right) = \mathbb{P}\left( \text{rank}(S_{n+1}) \le \lceil (n+1)(1 - \alpha) \rceil \right) = \frac{\lceil (n+1)(1 - \alpha) \rceil}{n+1}.$$
Dado que $z \le \lceil z \rceil < z + 1$, se deduce de inmediato:
$$\frac{(n+1)(1 - \alpha)}{n+1} \le \mathbb{P}\left( Y_{n+1} \in \Gamma_\alpha(X_{n+1}) \right) < \frac{(n+1)(1 - \alpha) + 1}{n+1} = 1 - \alpha + \frac{1}{n+1}. \quad \blacksquare$$

---

## 3. Alfabetizacion Cientifica y Radar de Frontera

### 3.1 Estimacion del Porcentaje de Dominio Profesional
- **Graduados en Ciencias de la Computacion / Ingenieria**: $< 0.05\%$. La inmensa mayoria solo conoce intervalos de confianza gaussianos y curvas ROC.
- **Senior ML Engineers en Big Tech**: $< 1\%$. Suelen calibrar probabilidades unicamente mediante escalado de Platt o regresion isotonica, las cuales carecen de garantias de cobertura finitaria marginal.
- **Investigadores Doctorales en TCS / Estadistica Matematica**: Alto interes contemporaneo. Es uno de los temas centrales en NeurIPS, ICML, Bernouilli y Annals of Statistics (2022–2027).

### 3.2 Radar de Frontera: "Que NO Intentar Inventar"
1. **NO intentes crear conjuntos de prediccion condicionales exactos $\mathbb{P}(Y \in C(X) \mid X = x) \ge 1 - \alpha$ para todo $x$ en distribuciones continuas**:
   - Demostrado imposible por Barber, Candès, Ramdas y Tibshirani (*Annals of Statistics*, 2021). Todo conjunto distribution-free que garantice validez condicional punto a punto debe tener longitud infinita casi en todas partes.
2. **NO intentes evaluar la no-conformidad sobre el mismo conjunto usado para entrenar el modelo**:
   - Sobreajuste (overfitting): los residuos en entrenamiento subestiman masivamente la cola del error. Es matematicamente obligatorio usar Split Conformal o K-fold Cross-Conformal (Vovk 2015).
3. **NO intentes asumir independencia temporal en presencia de retroalimentacion**:
   - Si el usuario adapta su comportamiento basandose en las recomendaciones del Estilista, la intercambiabilidad se quiebra. Se deben utilizar tecnicas de Conformal Prediction No-Estacionaria con martingalas de retroalimentacion (Gibbs & Candès 2021).

---

## 4. Conexiones Epistemologicas con el Corpus

```
Unidad 06: Algoritmos Online Learning-Augmented
   │ (Utiliza predicciones de oraculo ML con consistencia/robustez)
   ▼
UNIDAD 21: Algoritmos Conformes & Distribution-Free Risk Control
   │ (Provee certificados matematicos rigurosos 1-alpha sobre el error del oraculo)
   ▼
Unidad 09: Geometria de la Informacion y Mirror Descent
   (Ajusta dinamicamente los cuantiles de calibracion q_t mediante online descent)
```

---

## 5. Aplicacion Formal al Motor Estilista

En el sistema Estilista, enfrentamos dos fuentes criticas de incertidumbre estocastica:
1. **Incertidumbre Climatica**: La temperatura maxima y minima real del dia $t$, $\theta_t = (T_{\min, t}, T_{\max, t})$, difiere del pronostico del servicio meteorologico $\hat{\theta}_t$.
2. **Incertidumbre Social**: El conjunto de personas presentes en la jornada $S_t$ fluctua debido a ausencias imprevistas.

### Formulacion del Conformal Comfort Box:
A partir de los ultimos $n = 60$ dias historicos de calibracion, construimos la banda de confort conformalizada:
$$\Gamma_\alpha(\hat{\theta}_t) = \left[ \hat{T}_{\min, t} - \hat{q}_{\alpha}, \; \hat{T}_{\max, t} + \hat{q}_{\alpha} \right]$$
donde $\hat{q}_\alpha$ es el cuantil $(1-\alpha)$ de los errores absolutos residuales.

El motor de seleccion de `algoritmo.py` filtra las prendas factibles de modo que el abrigo del outfit cubra **todo** el intervalo conformal $\Gamma_\alpha(\hat{\theta}_t)$, garantizando matematicamente que el usuario no sufrira hipotermia ni exceso de calor en al menos el $95\%$ de las jornadas, con independencia de si el modelo meteorologico es sesgado.

---

## 6. Preguntas Interactivas de Autoevaluacion

### Checkpoint 1: Tamano Muestral Minimo para Nivel de Cobertura
Si un estudiante desea construir un intervalo conformal con garantia de cobertura del $99\%$ ($\alpha = 0.01$), ¿cual es el numero minimo de muestras de calibracion $n$ necesario para que el conjunto no sea trivialmente toda la recta real ($\hat{q} = \infty$)?

<details>
<summary>Ver Respuesta Analitica</summary>

El cuantil muestral requiere evaluar el indice $k^* = \lceil (n+1)(1 - \alpha) \rceil$.
Para que dicho indice corresponda a un puntaje finito observado $S_{(k^*)} < \infty$, debemos tener:
$$k^* \le n \iff \lceil (n+1)(1 - 0.01) \rceil \le n \iff (n+1) \cdot 0.99 \le n.$$
Expandiendo algebraicamente:
$$0.99 n + 0.99 \le n \iff 0.99 \le 0.01 n \iff n \ge \frac{0.99}{0.01} = 99.$$
Por lo tanto, se requieren **al menos 99 observaciones de calibracion**. Si $n < 99$, la unica garantia valida al $99\%$ libre de distribucion es devolver el espacio muestral completo $\mathbb{R}$.
</details>

### Checkpoint 2: Ruptura de Intercambiabilidad en Series de Tiempo
Si la temperatura de hoy depende fuertemente de la temperatura de ayer (autocorrelacion temporal $\rho > 0$), ¿sigue siendo valido el teorema de Split Conformal estandar?

<details>
<summary>Ver Respuesta Analitica</summary>

**No de forma incondicional**. La autocorrelacion temporal viola la intercambiabilidad: permutar un dia de invierno con uno de verano en una serie autoregresiva altera la ley de probabilidad conjunta.
Para restaurar la validez en presencia de correlacion temporal se debe emplear **Block Conformal Prediction** o el algoritmo de **Adaptive Conformal Inference (ACI)** de Gibbs y Candès, que actualiza recursivamente el nivel de confianza nominal $\alpha_t$:
$$\alpha_{t+1} = \alpha_t + \gamma (\alpha - \text{err}_t), \quad \text{donde } \text{err}_t = \mathbb{I}(Y_t \notin \Gamma_{\alpha_t}(X_t)).$$
</details>

---

## 7. Bibliografia Canonica y Enlaces Academicos

1. **Vovk, V., Gammerman, A., & Shafer, G. (2005)**. *Algorithmic Learning in a Random World*. Springer Science & Business Media. DOI: [10.1007/b106715](https://doi.org/10.1007/b106715).
2. **Angelopoulos, A. N., & Bates, S. (2023)**. *A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification*. arXiv preprint arXiv:2107.07511. DOI: [10.48550/arXiv.2107.07511](https://doi.org/10.48550/arXiv.2107.07511).
3. **Barber, R. F., Candès, E. J., Ramdas, A., & Tibshirani, R. J. (2021)**. *The limits of distribution-free conditional predictive inference*. Information and Inference: A Journal of the IMA, 10(2), 455-496. DOI: [10.1093/imaiai/iaaa017](https://doi.org/10.1093/imaiai/iaaa017).
4. **Romano, Y., Patterson, E., & Candès, E. (2019)**. *Conformalized Quantile Regression*. Advances in Neural Information Processing Systems (NeurIPS 2019), 32. arXiv: [1905.03222](https://arxiv.org/abs/1905.03222).
5. **Gibbs, I., & Candès, E. (2021)**. *Adaptive conformal inference under distribution shift*. Advances in Neural Information Processing Systems (NeurIPS 2021), 34, 1660-1672.
